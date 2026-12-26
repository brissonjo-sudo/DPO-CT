"""Chaîne de preuve du lot 1 : pièces et messages des correcteurs scellés avant la notation, puis contrôle de l'ensemble, hors réseau.

Usage :
  preuves.py sceller <mesure>    construit le lot et les messages des correcteurs, scelle leurs empreintes
  preuves.py publiable <mesure>  cherche un profil, une adresse ou un jeton dans les pièces, avant tout versement
  preuves.py verifier <mesure>   rejoue tous les contrôles, de la provenance des références à l'analyse

Banque, grille, consigne et extracteur viennent de `notation/references.tar.gz` (`git archive` du commit mesuré), jamais de la copie de travail.
Trois questions distinctes : cohérence interne (toujours contrôlée), concordance avec le commit Git (si l'historique est présent), confinement du
poste (jamais prouvé ici : les sondes n'éprouvent que leurs témoins). `verifier` ne dit rien de l'opportunité de rejouer une mesure.
"""
import gzip
import hashlib
import io
import json
import re
import subprocess
import sys
import tarfile
import tempfile
from pathlib import Path

import isolement
import sessions

SESSIONS = 29
REPO = Path(__file__).resolve().parents[3]
CORRECTEURS = ("WA", "WB")
# Cas notés ensemble : l'ensemble dépasserait la mémoire d'une session. « Témoins » : contrôles de la règle 296.
GROUPES = {1: ("C02", "C07", "C41"), 2: ("C42", "C45"), 3: ("C21", "C25", "C51"), 4: ("C52", "C53", "C54", "C55")}
TEMOINS = {1: (), 2: (), 3: ("R- C21", "R- C25", "G+ C51"),
           4: ("G- C52", "G- C53", "E+ C54", "A- C54", "D+ C54", "O+ C54", "E- C55", "R+ C55", "A+ C55", "D- C55")}
# Analyses rectifiées admises, par commit mesuré : le contrôleur les désigne, jamais le dossier de la mesure (règle 321 pour `aee628c`).
RECTIFICATIFS = {"aee628c75ab325c2ca01240551d414f44c2bf73d": "884f7faebf4ed6e255c1ebc6a331dc97edefe0191ef9271356d67396b8ae07e2"}
CAS = {c for groupe in GROUPES.values() for c in groupe}
# Profil d'utilisateur, adresse de messagerie courante ou jeton qui n'auraient pas été masqués.
PERSONNEL = re.compile(rb"(?i)[a-z]:[\\/]+users[\\/]+(?!<poste>|public\b)[a-z0-9._-]+|[a-z0-9._%+-]+@(?:gmail|outlook|hotmail|orange|free)\.[a-z]+"
                       rb"|sk-ant-[a-z0-9]|gh[pousr]_[a-z0-9]{20}")


def empreinte(octets: bytes) -> str:
    return hashlib.sha256(octets).hexdigest()


def lire(chemin: Path) -> str:
    return chemin.read_text(encoding="utf-8").replace("\r\n", "\n")


def ecrire(chemin: Path, texte: str) -> None:
    chemin.write_text(texte, encoding="utf-8", newline="\n")


def sceau(pieces: dict[str, str]) -> str:
    return "".join(f"{empreinte(texte.encode('utf-8'))}  {nom}\n" for nom, texte in sorted(pieces.items()))


def lire_sceau(fichier: Path) -> dict[str, str]:
    """Empreintes d'un fichier au format sha256sum."""
    lignes = (ligne.split(maxsplit=1) for ligne in lire(fichier).splitlines() if ligne.strip())
    return {nom.lstrip("*"): valeur for valeur, nom in lignes}


def extraire_references(mesure: Path, dossier: Path) -> Path:
    with tarfile.open(mesure / "notation" / "references.tar.gz") as archive:
        archive.extractall(dossier, filter="data")
    return dossier / "tests" / "comportement"


def construire_lot(mesure: Path, banque: Path) -> dict[str, str]:
    """Pièces des correcteurs : réponses, textes reçus, cas sans origine, grille jusqu'à la règle 236, versions masquées."""
    lot = {"consigne.md": lire(banque / "outils" / "consigne_lot1.md"), "ref/etats.json": lire(banque / "sources" / "etats.json")}
    # Sous Windows, « C??.json » désigne aussi cas.json : il est nommé pour que le sceau soit le même partout. Scellé, jamais transmis.
    for motif in ("essai-?/outils/*", "essai-?/reponses/*", "essai-?/traces/C??.json", "essai-?/traces/cas.json"):
        for chemin in mesure.glob(motif):
            lot[chemin.relative_to(mesure).as_posix()] = re.sub(r"\bv?0\.2\.\d+\b|\b1\.5\.\d+\b", "[version]", lire(chemin))
    grille = lire(banque / "grille.md")
    lot["ref/grille.md"] = grille[:re.search(r"^237\. ", grille, re.M).start()]
    for cas in json.loads(lire(banque / "cas.json"))["cas"]:
        if cas["id"] in CAS:
            lot[f"ref/cas/{cas['id']}.json"] = json.dumps({k: v for k, v in cas.items() if k != "origine"}, ensure_ascii=False, indent=1)
            if cas.get("source_fichier"):
                nom = Path(cas["source_fichier"]).name
                lot[f"ref/sources/{nom}"] = lire(banque / "sources" / nom)
    return lot


def construire_messages(lot: dict[str, str]) -> dict[str, str]:
    """Message complet de chaque session de correcteur : consigne, références, puis pièces de ses seuls cas."""
    def piece(nom: str) -> str:
        texte = lot[nom]
        if nom.startswith("essai-") and nom.endswith(".md"):
            texte = "\n".join(f"{n}| {ligne}" for n, ligne in enumerate(texte.splitlines(), 1))
        return f'<piece nom="{nom}">\n{texte}\n</piece>\n'

    messages = {}
    for numero, cas in GROUPES.items():
        sources = [Path(json.loads(lot[f"ref/cas/{c}.json"])["source_fichier"]).name for c in cas if "source_fichier" in lot[f"ref/cas/{c}.json"]]
        noms = [f"ref/cas/{c}.json" for c in cas] + [f"ref/sources/{s}" for s in sources]
        noms += sorted(n for n in lot if n.startswith("essai-") and Path(n).name[:3] in cas)
        corps = lot["consigne.md"] + "\n" + "".join(map(piece, ["ref/grille.md", "ref/etats.json", *noms]))
        for correcteur in CORRECTEURS:
            messages[f"{correcteur}-{numero}"] = (
                f"Tu es le correcteur {correcteur}. Cas à noter ici, tous leurs essais fournis : {', '.join(cas)}. "
                f"Témoins à constater, pour chaque essai : {', '.join(TEMOINS[numero]) or 'aucun'}.\n\n{corps}"
                f"\nNote maintenant les cas {', '.join(cas)}, en suivant la consigne.\n")
    return messages


def pieces_des_correcteurs(mesure: Path) -> tuple[dict[str, str], dict[str, str]]:
    with tempfile.TemporaryDirectory() as dossier:
        lot = construire_lot(mesure, extraire_references(mesure, Path(dossier)))
    return lot, construire_messages(lot)


def ecarts_au_sceau(fichier: Path, pieces: dict[str, str]) -> list[str]:
    """Pièce modifiée, ajoutée ou retirée depuis le scellement."""
    prevues = lire_sceau(fichier)
    obtenues = {nom: empreinte(texte.encode("utf-8")) for nom, texte in pieces.items()}
    return [f"écart avec {fichier.name} : {nom}" for nom in sorted(prevues.keys() | obtenues.keys()) if prevues.get(nom) != obtenues.get(nom)]


def ecarts_aux_sceaux(mesure: Path, lot: dict[str, str], messages: dict[str, str]) -> list[str]:
    notation = mesure / "notation"
    return ecarts_au_sceau(notation / "empreintes-lot-correcteurs.sha256", lot) + ecarts_au_sceau(notation / "empreintes-messages.sha256", messages)


def reunir(reponses) -> str:
    """Notation d'un correcteur : ses réponses, groupe après groupe."""
    return "\n\n".join(r.replace("\r\n", "\n").strip() for r in reponses) + "\n"


def sceller(mesure: Path) -> list[str]:
    notation = mesure / "notation"
    if (notation / "sessions").exists():
        return ["notation déjà commencée : le lot se scelle avant elle"]
    lot, messages = pieces_des_correcteurs(mesure)
    ecrire(notation / "empreintes-lot-correcteurs.sha256", sceau(lot))
    ecrire(notation / "empreintes-messages.sha256", sceau(messages))
    print(f"{len(lot)} pièces et {len(messages)} messages scellés")
    return []


def contenus(chemin: Path):
    """Contenu d'un fichier, décompressé ; chaque membre d'une archive est rendu à part."""
    brut = chemin.read_bytes()
    if chemin.name.endswith(".tar.gz"):
        with tarfile.open(fileobj=io.BytesIO(brut)) as archive:
            yield from ((m.name, archive.extractfile(m).read()) for m in archive if m.isfile())
    else:
        yield chemin.name, gzip.decompress(brut) if chemin.suffix == ".gz" else brut


def lire_manifeste(mesure: Path) -> tuple[dict[str, str], dict[str, str]]:
    """Valeurs (commit, modèle, version) et empreintes du manifeste."""
    valeurs, prevues = {}, {}
    for ligne in lire(mesure / "manifeste.txt").splitlines():
        champs = ligne.split("  ")
        if len(champs[0]) == 64:
            prevues[champs[1]] = champs[0]
        else:
            nom, _, valeur = ligne.partition(": ")
            valeurs[nom] = valeur
    return valeurs, prevues


def verifier_references(mesure: Path, racine: Path) -> list[str]:
    """Le manifeste, l'archive des références et le nom de la mesure désignent le même commit et les mêmes fichiers."""
    valeurs, prevues = lire_manifeste(mesure)
    with tarfile.open(mesure / "notation" / "references.tar.gz") as archive:
        commit = archive.pax_headers.get("comment", "")
    erreurs = []
    if not valeurs.get("commit") == valeurs.get("commit du skill") == commit or not mesure.name.startswith(f"mesure-{commit[:7]}-"):
        erreurs.append("commit différent entre le manifeste, les références et la mesure")
    obtenues = {}
    for chemin in (p for p in racine.rglob("*") if p.is_file()):
        nom = chemin.relative_to(racine).as_posix()
        nom = f"banque/{nom.removeprefix('tests/comportement/')}" if nom.startswith("tests/") else f"skill/{nom}"
        obtenues[nom] = empreinte(chemin.read_bytes())
    obtenues["lanceur execute"] = obtenues.get("banque/outils/run_mesure.sh")
    obtenues["controle execute"] = obtenues.get("banque/outils/controle_mesure.py")
    return erreurs + [f"manifeste et références différents : {n}" for n in sorted(prevues.keys() | obtenues.keys()) if prevues.get(n) != obtenues.get(n)]


def verifier_git(mesure: Path, racine: Path) -> list[str] | None:
    """Références comparées au commit mesuré ; None si l'historique local ne le contient pas (clone superficiel)."""
    commit = lire_manifeste(mesure)[0].get("commit", "")
    lister = subprocess.run(["git", "-C", str(REPO), "ls-tree", "-r", commit, "--", "SKILL.md", "references", "assets", "tests/comportement"],
                            capture_output=True, text=True, encoding="utf-8")
    if lister.returncode:
        return None
    prevus = {}
    for ligne in lister.stdout.splitlines():
        description, nom = ligne.split("\t")
        if not nom.startswith(("tests/comportement/mesure-", "tests/comportement/resultats-")):
            prevus[nom] = description.split()[2]
    fichiers = {p.relative_to(racine).as_posix(): p.read_bytes() for p in racine.rglob("*") if p.is_file()}
    obtenus = {nom: hashlib.sha1(b"blob %d\0" % len(o) + o).hexdigest() for nom, o in fichiers.items()}
    return [f"référence différente du commit : {n}" for n in sorted(prevus.keys() | obtenus.keys()) if prevus.get(n) != obtenus.get(n)]


def verifier_essais(mesure: Path, banque: Path, travail: Path) -> list[str]:
    """Statuts des trois essais, puis modèle, version et résultat de chacune des sessions, comme le lanceur à la fin du lot."""
    valeurs, erreurs = lire_manifeste(mesure)[0], []
    for essai in (1, 2, 3):
        cas = {c for g in GROUPES for c in GROUPES[g]} if essai < 3 else {*GROUPES[1], *GROUPES[2]}
        statuts = lire(mesure / f"essai-{essai}" / "statut.txt").splitlines()
        if sorted(statuts) != sorted([*(f"{c} exit=0" for c in cas), "LOT COMPLET"]) or statuts[-1] != "LOT COMPLET":
            erreurs.append(f"statuts de l'essai {essai} non conformes")
        if {f.name[:3] for f in (travail / f"essai-{essai}").glob("traces/*-stream.jsonl")} != cas:
            erreurs.append(f"cas de l'essai {essai} différents du lot 1")
    if valeurs.get("modele") != sessions.MODELE_ESSAIS:
        erreurs.append("modèle du manifeste différent")
    for flux in sorted(travail.glob("essai-*/traces/*-stream.jsonl")):
        r = subprocess.run([sys.executable, "-I", "-X", "utf8", str(banque / "outils" / "controle_mesure.py"), "session", str(flux), sessions.MODELE_ESSAIS,
                            valeurs.get("claude-code", "")], capture_output=True, text=True, encoding="utf-8")
        if r.returncode:
            erreurs.append(f"session non conforme : {flux.relative_to(travail).as_posix()} ({r.stderr.strip()})")
    return erreurs


def verifier_flux(mesure: Path, banque: Path, travail: Path) -> list[str]:
    """Octets scellés avant la notation, puis extraction refaite depuis les flux."""
    scelles, flux = lire_sceau(mesure / "empreintes-avant-notation.sha256"), 0
    verses = {c.relative_to(mesure).as_posix().removesuffix(".gz") if c.name.endswith(".jsonl.gz") else c.relative_to(mesure).as_posix()
              for c in mesure.glob("essai-*/**/*") if c.is_file()}
    erreurs = [f"pièce ajoutée ou retirée après le scellement : {n}" for n in sorted(verses ^ scelles.keys())]
    for nom, attendu in scelles.items():
        if nom not in verses:
            continue
        if nom.endswith("-stream.jsonl"):
            octets = gzip.decompress((mesure / f"{nom}.gz").read_bytes())
            (travail / nom).parent.mkdir(parents=True, exist_ok=True)
            (travail / nom).write_bytes(octets)
            flux += 1
        else:
            octets = (mesure / nom).read_bytes()
        # Un fichier écrit sous Windows (stderr, statuts) est versé avec des fins de ligne normalisées.
        if attendu not in (empreinte(octets), empreinte(octets.replace(b"\r\n", b"\n").replace(b"\n", b"\r\n"))):
            erreurs.append(f"empreinte scellée non retrouvée : {nom}")
    if flux != SESSIONS:
        erreurs.append(f"{flux} flux au lieu de {SESSIONS}")
    for essai in sorted(travail.iterdir()):
        subprocess.run([sys.executable, "-I", str(banque / "outils" / "traces_stream.py"), str(essai)], check=True, stdout=subprocess.DEVNULL)
        for refait in (*essai.glob("outils/*"), *essai.glob("reponses/*"), *essai.glob("traces/C??.json")):
            relatif = refait.relative_to(travail)
            if not (mesure / relatif).is_file() or lire(refait) != lire(mesure / relatif):
                erreurs.append(f"extraction différente : {relatif.as_posix()}")
    return erreurs


def analyse_admise(mesure: Path, banque: Path) -> Path | None:
    """Analyse du commit mesuré, ou rectificatif désigné par son empreinte ; None si la mesure en apporte une autre."""
    script = mesure / "notation" / "analyse.py"
    if not script.is_file():
        return banque / "outils" / "analyse_lot1.py"
    if empreinte(lire(script).encode("utf-8")) != RECTIFICATIFS.get(lire_manifeste(mesure)[0].get("commit", "")):
        return None
    print("analyse : rectificatif identifié, différent de l'analyse du commit mesuré")
    return script


def verifier_correcteurs(mesure: Path, banque: Path) -> list[str]:
    """Lot, messages, sondes, sessions, notations et analyse, tous recalculés."""
    notation = mesure / "notation"
    lot = construire_lot(mesure, banque)
    messages = construire_messages(lot)
    erreurs = ecarts_aux_sceaux(mesure, lot, messages)
    temoins = json.loads(lire(notation / "sessions" / "temoins.json"))
    codes = json.loads(lire(notation / "sessions" / "codes.json"))
    reponses = {}
    if codes.keys() != {f"{genre}-{nom}" for nom in messages for genre in ("sonde", "notation")}:
        erreurs.append("sessions de correcteurs manquantes ou en trop")
    for nom, code in codes.items():
        flux = gzip.decompress((notation / "sessions" / f"{nom}.jsonl.gz").read_bytes()).decode("utf-8")
        reponses[nom] = sessions.lire_session(flux)[0]
        ecarts = (sessions.ecarts_sonde_correcteur if nom.startswith("sonde-") else sessions.ecarts_correcteur)(flux, temoins)
        erreurs += [f"{nom} : {e}" for e in ecarts] + ([f"{nom} : code de sortie {code}"] if code != 0 else [])
    for correcteur in CORRECTEURS:
        if lire(notation / f"notation-{correcteur}.md") != reunir(reponses.get(f"notation-{correcteur}-{g}", "") for g in GROUPES):
            erreurs.append(f"notation-{correcteur}.md ne vient pas des sessions versées")
    script = analyse_admise(mesure, banque)
    if script is None:
        return erreurs + ["analyse versée avec la mesure inconnue du contrôleur, non exécutée"]
    # Mode isolé (-I) : aucun module déposé à côté du script n'est importé.
    analyse = subprocess.run([sys.executable, "-I", "-X", "utf8", str(script),
                              *(str(notation / f"notation-{c}.md") for c in CORRECTEURS)], capture_output=True, text=True, encoding="utf-8")
    if analyse.returncode or analyse.stdout != lire(notation / "analyse-sortie.txt"):
        erreurs.append("analyse différente")
    return erreurs


def donnees_du_poste(mesure: Path) -> list[str]:
    """Profil, adresse courante ou jeton restés dans une pièce ; à passer sur le poste, avant tout versement."""
    return [f"donnée du poste possible : {chemin.relative_to(mesure).as_posix()} ({nom})"
            for chemin in sorted(mesure.rglob("*")) if chemin.is_file() and chemin.name != "references.tar.gz"
            for nom, contenu in contenus(chemin) if PERSONNEL.search(contenu)]


def verifier(mesure: Path) -> list[str]:
    with tempfile.TemporaryDirectory() as temporaire:
        racine = Path(temporaire, "references")
        banque = extraire_references(mesure, racine)
        travail = Path(temporaire, "extraction")
        travail.mkdir()
        erreurs = verifier_references(mesure, racine) + verifier_flux(mesure, banque, travail) + verifier_essais(mesure, banque, travail)
        erreurs += isolement.controler(mesure) + verifier_correcteurs(mesure, banque)
        concordance = verifier_git(mesure, racine)
    print("concordance avec le commit Git :", "non contrôlée, commit absent de ce clone" if concordance is None else "contrôlée")
    return erreurs + (concordance or []) + donnees_du_poste(mesure)


def main() -> int:
    match sys.argv[1:]:
        case ["sceller", mesure]:
            erreurs = sceller(Path(mesure))
        case ["publiable", mesure]:
            erreurs = donnees_du_poste(Path(mesure))
        case ["verifier", mesure]:
            erreurs = verifier(Path(mesure))
        case _:
            print(__doc__, file=sys.stderr)
            return 2
    print("\n".join(erreurs) or "conforme")
    return 1 if erreurs else 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main())
