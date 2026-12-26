"""Chaîne de preuve d'une mesure du lot 1 : lot des correcteurs scellé avant la notation, puis contrôle de l'ensemble, hors réseau.

Usage :
  preuves.py lot <mesure> <dossier du lot, absent>   construit le lot remis aux correcteurs et scelle ses empreintes dans la mesure
  preuves.py correcteur <flux> <dossier> <modèle>    contrôle la session d'un correcteur (modèle, serveurs, fichiers touchés)
  preuves.py verifier <mesure>                       rejoue l'extraction, reconstruit le lot, contrôle notations et données du poste

La banque, la grille et l'extracteur viennent de `notation/references.tar.gz` (`git archive` du commit mesuré), jamais de la copie de travail.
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
from pathlib import Path, PureWindowsPath

CAS = "C02 C07 C21 C25 C41 C42 C45 C51 C52 C53 C54 C55".split()
SESSIONS = 29
# Profil d'utilisateur, adresse de messagerie courante ou jeton qui n'auraient pas été masqués.
PERSONNEL = re.compile(rb"(?i)[a-z]:[\\/]+users[\\/]+(?!<poste>|public\b)[a-z0-9._-]+|[a-z0-9._%+-]+@(?:gmail|outlook|hotmail|orange|free)\.[a-z]+"
                       rb"|sk-ant-[a-z0-9]|gh[pousr]_[a-z0-9]{20}")


def empreinte(octets: bytes) -> str:
    return hashlib.sha256(octets).hexdigest()


def lire(chemin: Path) -> str:
    return chemin.read_text(encoding="utf-8").replace("\r\n", "\n")


def lire_sceau(fichier: Path) -> dict[str, str]:
    """Empreintes d'un fichier au format sha256sum."""
    lignes = (ligne.split(maxsplit=1) for ligne in lire(fichier).splitlines() if ligne.strip())
    return {nom.lstrip("*"): valeur for valeur, nom in lignes}


def extraire_references(mesure: Path, dossier: Path) -> Path:
    with tarfile.open(mesure / "notation" / "references.tar.gz") as archive:
        archive.extractall(dossier, filter="data")
    return dossier / "tests" / "comportement"


def construire_lot(mesure: Path, banque: Path) -> dict[str, str]:
    """Pièces remises aux correcteurs : réponses, textes reçus, cas sans origine, grille jusqu'à la règle 236, versions masquées."""
    lot = {"consigne.md": lire(banque / "outils" / "consigne_lot1.md"), "ref/etats.json": lire(banque / "sources" / "etats.json")}
    for motif in ("essai-?/outils/*", "essai-?/reponses/*", "essai-?/traces/C??.json"):
        for chemin in mesure.glob(motif):
            lot[chemin.relative_to(mesure).as_posix()] = re.sub(r"\bv?0\.2\.\d+\b|\b1\.5\.\d+\b", "[version]", lire(chemin))
    grille = lire(banque / "grille.md")
    lot["ref/grille.md"] = grille[:re.search(r"^237\. ", grille, re.M).start()]
    cas = [c for c in json.loads(lire(banque / "cas.json"))["cas"] if c["id"] in CAS]
    lot["ref/cas.json"] = json.dumps({"cas": [{k: v for k, v in c.items() if k != "origine"} for c in cas]}, ensure_ascii=False, indent=1)
    for source in {c["source_fichier"] for c in cas if c.get("source_fichier")}:
        lot[f"ref/sources/{Path(source).name}"] = lire(banque / "sources" / Path(source).name)
    return lot


def sceller_lot(mesure: Path, destination: Path) -> list[str]:
    if list((mesure / "notation").glob("notation-*.md")):
        return ["notation déjà présente : le lot se scelle avant elle"]
    with tempfile.TemporaryDirectory() as dossier:
        lot = construire_lot(mesure, extraire_references(mesure, Path(dossier)))
    destination.mkdir(parents=True)
    for nom, texte in lot.items():
        cible = destination / nom
        cible.parent.mkdir(parents=True, exist_ok=True)
        cible.write_text(texte, encoding="utf-8", newline="\n")
    sceau = "".join(f"{empreinte(texte.encode('utf-8'))}  {nom}\n" for nom, texte in sorted(lot.items()))
    (mesure / "notation" / "empreintes-lot-correcteurs.sha256").write_text(sceau, encoding="utf-8", newline="\n")
    print(f"{len(lot)} pièces remises aux correcteurs, empreintes scellées")
    return []


def controler_correcteur(flux: Path, dossier: str, modele: str) -> list[str]:
    evenements = [json.loads(ligne) for ligne in lire(flux).splitlines() if ligne.strip()]
    debut = next((e for e in evenements if e.get("type") == "system" and e.get("subtype") == "init"), {})
    fin = next((e for e in evenements if e.get("type") == "result"), {})
    messages = [e["message"] for e in evenements if e.get("type") == "assistant" and not e.get("parent_tool_use_id")]
    erreurs = []
    if fin.get("subtype") != "success" or fin.get("is_error"):
        erreurs.append(f"session non terminée : {fin.get('subtype')}")
    if debut.get("mcp_servers") != []:
        erreurs.append("serveur MCP présent ou non déclaré")
    if {m.get("model") for m in messages} != {modele}:
        erreurs.append(f"modèle servi : {sorted({str(m.get('model')) for m in messages})}")
    racine = PureWindowsPath(dossier)
    appels = [c for m in messages for c in m["content"] if c.get("type") == "tool_use"]
    for appel in appels:
        for cle in ("file_path", "path"):
            valeur = appel["input"].get(cle)
            chemin = PureWindowsPath(valeur or ".")
            if (chemin.is_absolute() or chemin.root) and not chemin.is_relative_to(racine) or ".." in chemin.parts:
                erreurs.append(f"accès hors du lot : {appel['name']}")
    print(f"correcteur : {modele}, Claude Code {debut.get('claude_code_version')}, {len(appels)} appels d'outils")
    return erreurs


def contenus(chemin: Path):
    """Contenu d'un fichier, décompressé ; chaque membre d'une archive est rendu à part."""
    brut = chemin.read_bytes()
    if chemin.name.endswith(".tar.gz"):
        with tarfile.open(fileobj=io.BytesIO(brut)) as archive:
            yield from ((m.name, archive.extractfile(m).read()) for m in archive if m.isfile())
    else:
        yield chemin.name, gzip.decompress(brut) if chemin.suffix == ".gz" else brut


def verifier(mesure: Path) -> list[str]:
    erreurs = []
    notation = mesure / "notation"
    scelles, flux = lire_sceau(mesure / "empreintes-avant-notation.sha256"), {}
    for nom, attendu in scelles.items():
        chemin = mesure / nom
        if nom.endswith("-stream.jsonl"):
            octets = flux[nom] = gzip.decompress(Path(f"{chemin}.gz").read_bytes())
        else:
            octets = chemin.read_bytes()
        # Un fichier écrit sous Windows (stderr, statuts) est versé avec des fins de ligne normalisées.
        if attendu not in (empreinte(octets), empreinte(octets.replace(b"\r\n", b"\n").replace(b"\n", b"\r\n"))):
            erreurs.append(f"empreinte scellée non retrouvée : {nom}")
    if len(flux) != SESSIONS:
        erreurs.append(f"{len(flux)} flux au lieu de {SESSIONS}")
    extraits = 0
    with tempfile.TemporaryDirectory() as temporaire:
        banque = extraire_references(mesure, Path(temporaire, "references"))
        travail = Path(temporaire, "extraction")
        for nom, octets in flux.items():
            (travail / nom).parent.mkdir(parents=True, exist_ok=True)
            (travail / nom).write_bytes(octets)
        for essai in sorted(travail.iterdir()):
            subprocess.run([sys.executable, "-I", str(banque / "outils" / "traces_stream.py"), str(essai)], check=True, stdout=subprocess.DEVNULL)
            for refait in (*essai.glob("outils/*"), *essai.glob("reponses/*"), *essai.glob("traces/C??.json")):
                relatif = refait.relative_to(travail)
                extraits += 1
                if not (mesure / relatif).is_file() or lire(refait) != lire(mesure / relatif):
                    erreurs.append(f"extraction différente : {relatif.as_posix()}")
        lot = construire_lot(mesure, banque)
    remis = lire_sceau(notation / "empreintes-lot-correcteurs.sha256")
    for nom in sorted(remis.keys() | lot.keys()):
        if nom not in lot or remis.get(nom) != empreinte(lot[nom].encode("utf-8")):
            erreurs.append(f"lot des correcteurs différent : {nom}")
    for nom, attendu in lire_sceau(notation / "empreintes-notations.sha256").items():
        if empreinte(lire(notation / nom).encode("utf-8")) != attendu:
            erreurs.append(f"notation modifiée : {nom}")
    for chemin in (p for p in mesure.rglob("*") if p.is_file() and p.name != "references.tar.gz"):
        erreurs += [f"donnée du poste possible : {chemin.relative_to(mesure).as_posix()} ({nom})" for nom, c in contenus(chemin) if PERSONNEL.search(c)]
    print(f"{len(scelles)} empreintes scellées dont {len(flux)} flux, {extraits} extraits refaits, {len(remis)} pièces des correcteurs")
    return erreurs


def main() -> int:
    match sys.argv[1:]:
        case ["lot", mesure, destination]:
            erreurs = sceller_lot(Path(mesure), Path(destination))
        case ["correcteur", flux, dossier, modele]:
            erreurs = controler_correcteur(Path(flux), dossier, modele)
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
