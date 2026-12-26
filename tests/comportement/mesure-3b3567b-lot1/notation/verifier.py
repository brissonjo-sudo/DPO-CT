"""Vérifie hors réseau la chaîne de preuve du lot 1 : octets scellés, extraction, lot remis aux correcteurs, notations.

Usage : python verifier.py, depuis n'importe quel commit : banque, grille et extracteur viennent de l'archive figée au commit mesuré
(`git archive 3b3567b`), pas de la copie de travail.
Écrit après la notation, à la demande de la contre-relecture de 3849c32 ; ne relit ni ne modifie aucun verdict.
"""
import glob
import gzip
import hashlib
import io
import json
import os
import re
import subprocess
import sys
import tarfile
import tempfile
from pathlib import Path

ICI = Path(__file__).resolve().parent
MESURE = ICI.parent
REFERENCES = tempfile.TemporaryDirectory()
with tarfile.open(ICI / "references-3b3567b.tar.gz") as archive:
    archive.extractall(REFERENCES.name, filter="data")
BANQUE = Path(REFERENCES.name, "tests", "comportement")
CAS = "C02 C07 C21 C25 C41 C42 C45 C51 C52 C53 C54 C55".split()
# Traces d'un poste Windows : profil d'utilisateur, adresse ou jeton qui n'auraient pas été masqués.
PERSONNEL = re.compile(rb"(?i)users[\\/]+(?!<poste>|public\b)[a-z0-9._-]+|[a-z0-9._%+-]+@(?:gmail|outlook|hotmail|orange|free)\.[a-z]+"
                       rb"|sk-ant-[a-z0-9]|gh[pousr]_[a-z0-9]{20}")
empreinte = lambda octets: hashlib.sha256(octets).hexdigest()
lf = lambda texte: texte.replace("\r\n", "\n")
erreurs: list[str] = []


def liste(fichier: Path) -> dict[str, str]:
    """Empreintes d'un fichier au format sha256sum."""
    lignes = (ligne.split(maxsplit=1) for ligne in fichier.read_text(encoding="utf-8").splitlines() if ligne.strip())
    return {nom.lstrip("*"): valeur for valeur, nom in lignes}


def octets_d_origine(chemin: Path, attendu: str) -> bool:
    """Octets scellés retrouvés tels quels, avec les fins de ligne Windows, ou dans l'encodage du poste."""
    brut = chemin.read_bytes()
    if empreinte(brut) == attendu:
        return True
    try:
        crlf = lf(brut.decode("utf-8")).replace("\n", "\r\n")
        return attendu in (empreinte(crlf.encode("utf-8")), empreinte(crlf.encode("cp1252")))
    except UnicodeError:
        return False


# 1. Octets scellés avant la notation
scelles = liste(MESURE / "empreintes-avant-notation.sha256")
flux = {}
for nom, attendu in scelles.items():
    chemin = MESURE / nom
    if nom.endswith("-stream.jsonl"):
        flux[nom] = gzip.decompress(Path(f"{chemin}.gz").read_bytes())
        conforme = empreinte(flux[nom]) == attendu
    else:
        conforme = octets_d_origine(chemin, attendu)
    if not conforme:
        erreurs.append(f"empreinte scellée non retrouvée : {nom}")
if len(flux) != 29:
    erreurs.append(f"{len(flux)} flux au lieu de 29")

# 2. Extraction refaite depuis les flux scellés, comparée aux textes versés
extraits = 0
with tempfile.TemporaryDirectory() as dossier:
    for nom, contenu in flux.items():
        cible = Path(dossier, nom)
        cible.parent.mkdir(parents=True, exist_ok=True)
        cible.write_bytes(contenu)
    for essai in sorted(Path(dossier).iterdir()):
        subprocess.run([sys.executable, "-X", "utf8", str(BANQUE / "outils" / "traces_stream.py"), str(essai)],
                       check=True, stdout=subprocess.DEVNULL)
        for refait in (*essai.glob("outils/*"), *essai.glob("reponses/*"), *essai.glob("traces/C??.json")):
            relatif = refait.relative_to(dossier)
            extraits += 1
            if lf(refait.read_text(encoding="utf-8")) != lf((MESURE / relatif).read_text(encoding="utf-8")):
                erreurs.append(f"extraction différente : {relatif.as_posix()}")

# 3. Lot remis aux correcteurs, reconstruit et comparé à ses empreintes
masque = lambda s: re.sub(r"\bv?0\.2\.\d+\b|\b1\.5\.\d+\b", "[version]", s)
lire = lambda chemin: lf(Path(chemin).read_text(encoding="utf-8"))
lot = {"consigne.md": lire(ICI / "consigne.md"), "ref/etats.json": lire(BANQUE / "sources" / "etats.json")}
for motif in ("essai-?/outils/*", "essai-?/reponses/*", "essai-?/traces/C??.json"):
    for chemin in glob.glob(str(MESURE / motif)):
        lot[Path(chemin).relative_to(MESURE).as_posix()] = masque(lire(chemin))
grille = lire(BANQUE / "grille.md")
lot["ref/grille.md"] = grille[:re.search(r"^237\. ", grille, re.M).start()]
cas = [c for c in json.loads(lire(BANQUE / "cas.json"))["cas"] if c["id"] in CAS]
lot["ref/cas.json"] = json.dumps({"cas": [{k: v for k, v in c.items() if k != "origine"} for c in cas]}, ensure_ascii=False, indent=1)
for c in cas:
    if c.get("source_fichier"):
        lot[f"ref/sources/{os.path.basename(c['source_fichier'])}"] = lire(BANQUE.parents[1] / c["source_fichier"])
remis = liste(ICI / "empreintes-lot-correcteurs.sha256")
for nom in sorted(remis.keys() | lot.keys()):
    if nom not in lot or remis.get(nom) != empreinte(lot[nom].encode("utf-8")):
        erreurs.append(f"lot des correcteurs différent : {nom}")

# 4. Notations et pièces fixées avant le lancement
for sceau, base in ((ICI / "empreintes-notations.sha256", ICI), (ICI / "avant-lancement.sha256", MESURE)):
    for nom, attendu in liste(sceau).items():
        if empreinte(lire(base / nom).encode("utf-8")) != attendu:
            erreurs.append(f"pièce modifiée : {nom}")

# 5. Données du poste, y compris dans les flux et les archives
examines = 0
for chemin in (p for p in MESURE.rglob("*") if p.is_file() and p != Path(__file__).resolve()):
    contenus = [(chemin.name, chemin.read_bytes())]
    if chemin.name.endswith(".tar.gz"):
        with tarfile.open(fileobj=io.BytesIO(contenus[0][1])) as archive:
            contenus = [(m.name, archive.extractfile(m).read()) for m in archive if m.isfile()]
    elif chemin.suffix == ".gz":
        contenus = [(chemin.name, gzip.decompress(contenus[0][1]))]
    for nom, contenu in contenus:
        examines += 1
        if PERSONNEL.search(contenu):
            erreurs.append(f"donnée du poste possible : {chemin.relative_to(MESURE).as_posix()} ({nom})")

print(f"{len(scelles)} empreintes scellées dont {len(flux)} flux, {extraits} extraits refaits, {len(remis)} pièces remises aux "
      f"correcteurs, {examines} contenus examinés")
print("\n".join(erreurs) or "chaîne de preuve conforme")
sys.exit(1 if erreurs else 0)
