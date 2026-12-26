"""Prévol et contrôle de fin d'un lot de mesure (grille, règles 301 et 304).

Appelé par `run_mesure.sh` :
  manifeste <sortie> <cas.json> <etats.json> <nom=fichier>...   écrit les empreintes de ce qui est mesuré ;
  comparer <manifeste> <attendu>                                refuse un écart, avant tout appel au modèle ;
  copies <manifeste> <dossier de la session> <cas.json> <cas>  vérifie ce que la session lit, avant et après elle ;
  session <flux.jsonl> <modèle attendu> <version de Claude Code> contrôle une session terminée.
Code de sortie 0 si tout est conforme, 1 sinon, avec la cause sur la sortie d'erreur.
"""

from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path

ETATS = ("intacte", "extrait", "modifiee")


def empreinte(path: Path) -> str:
    """Empreinte sha256 des octets du fichier."""
    return hashlib.sha256(path.read_bytes()).hexdigest()


def ecrire_manifeste(sortie: Path, cas: Path, etats: Path, entrees: list[str]) -> list[str]:
    """Une ligne « empreinte  nom » par fichier, « [état] » après une source ; états contrôlés pour les cas à source."""
    declares = json.loads(etats.read_text(encoding="utf-8"))["sources"] if etats.is_file() else {}
    erreurs = []
    for case in json.loads(cas.read_text(encoding="utf-8"))["cas"]:
        fichier = case.get("source_fichier")
        if fichier and declares.get(Path(fichier).name, {}).get("etat") not in ETATS:
            erreurs.append(f"cas {case['id']} : état de la source {Path(fichier).name} non déclaré dans etats.json")
    lignes = []
    for entree in entrees:
        nom, _, fichier = entree.partition("=")
        chemin = Path(fichier)
        if chemin.is_file():
            etat = declares.get(Path(nom).name, {}).get("etat") if "/sources/" in nom else None
            lignes.append(f"{empreinte(chemin)}  {nom}" + (f"  [{etat}]" if etat else ""))
        elif chemin.is_dir():
            for enfant in sorted(p for p in chemin.rglob("*") if p.is_file()):
                relatif = enfant.relative_to(chemin).as_posix()
                etat = declares.get(enfant.name, {}).get("etat") if "sources/" in relatif else None
                lignes.append(f"{empreinte(enfant)}  {nom}/{relatif}" + (f"  [{etat}]" if etat else ""))
        elif fichier.startswith("valeur:"):
            lignes.append(f"{nom}: {fichier[len('valeur:'):]}")
        else:
            erreurs.append(f"{nom} : fichier absent")
    sortie.write_text("\n".join(lignes) + "\n", encoding="utf-8", newline="\n")
    return erreurs


def comparer(manifeste: Path, attendu: Path) -> list[str]:
    """Lignes propres à l'un des deux manifestes."""
    try:
        prevu = set(attendu.read_text(encoding="utf-8").splitlines())
    except (OSError, UnicodeDecodeError) as erreur:
        return [f"manifeste attendu illisible : {attendu.name} ({type(erreur).__name__})"]
    if not any(ligne.strip() for ligne in prevu):
        return [f"manifeste attendu vide : {attendu.name}"]
    obtenu = set(manifeste.read_text(encoding="utf-8").splitlines())
    return [f"non prévu : {x}" for x in sorted(obtenu - prevu)] + [f"manquant : {x}" for x in sorted(prevu - obtenu)]


def controler_copies(manifeste: Path, session: Path, cas: Path, ident: str) -> list[str]:
    """Skill, source et banque lus par la session, contre les empreintes du manifeste."""
    prevues: dict[str, str] = {}
    for ligne in manifeste.read_text(encoding="utf-8").splitlines():
        champs = ligne.split("  ")
        if len(champs) >= 2 and len(champs[0]) == 64:
            prevues[champs[1]] = champs[0]
    obtenues = {"banque/cas.json": empreinte(cas)}
    attendues = {"banque/cas.json"}
    if not (session / "plugin").is_dir():
        attendues |= {nom for nom in prevues if nom.startswith("skill/")}
        if not any(nom.startswith("skill/") for nom in attendues):
            return ["aucun skill dans le manifeste"]
        obtenues.update(
            (p.relative_to(session).as_posix(), empreinte(p)) for p in (session / "skill").rglob("*") if p.is_file()
        )
    case = next(c for c in json.loads(cas.read_text(encoding="utf-8"))["cas"] if c["id"] == ident)
    if case.get("source_fichier"):
        attendues.add(f"banque/sources/{Path(case['source_fichier']).name}")
    if (session / "sources").is_dir():
        obtenues.update((f"banque/sources/{p.name}", empreinte(p)) for p in (session / "sources").iterdir())
    return [
        f"copie non conforme au manifeste : {nom}"
        for nom in sorted(attendues | set(obtenues))
        if nom not in attendues or obtenues.get(nom) is None or obtenues[nom] != prevues.get(nom)
    ]


def controler_session(flux: Path, modele: str, version: str) -> list[str]:
    """Résultat valide ; modèle servi et version de Claude Code présents et conformes.

    Seuls comptent les messages de la conversation principale : un outil comme WebFetch utilise un autre modèle.
    """
    resultat = False
    servis: set[str] = set()
    versions: set[str] = set()
    illisibles = 0
    for ligne in flux.read_bytes().split(b"\n"):
        if not ligne.strip():
            continue
        try:
            e = json.loads(ligne)
        except ValueError:
            illisibles += 1
            continue
        if not isinstance(e, dict):
            illisibles += 1
            continue
        if e.get("type") == "system" and e.get("subtype") == "init":
            versions.add(str(e.get("claude_code_version") or "absente"))
        elif e.get("type") == "assistant" and not e.get("parent_tool_use_id"):
            servis.add(str((e.get("message") or {}).get("model") or "absent"))
        elif e.get("type") == "result":
            resultat = e.get("subtype") == "success" and not e.get("is_error") and bool((e.get("result") or "").strip())
    erreurs = [] if resultat else ["aucun résultat valide dans le flux"]
    if illisibles:
        erreurs.append(f"flux non interprétable : {illisibles} ligne(s) mal formée(s)")
    if servis != {modele}:
        erreurs.append(f"modèle servi {', '.join(sorted(servis)) or 'absent'} au lieu de {modele}")
    if versions != {version}:
        erreurs.append(f"version de Claude Code {', '.join(sorted(versions)) or 'absente'} au lieu de {version}")
    return erreurs


def main(args: list[str]) -> int:
    """Point d'entrée."""
    if len(args) >= 5 and args[0] == "manifeste":
        erreurs = ecrire_manifeste(Path(args[1]), Path(args[2]), Path(args[3]), args[4:])
    elif len(args) == 3 and args[0] == "comparer":
        erreurs = comparer(Path(args[1]), Path(args[2]))
    elif len(args) == 5 and args[0] == "copies":
        erreurs = controler_copies(Path(args[1]), Path(args[2]), Path(args[3]), args[4])
    elif len(args) == 4 and args[0] == "session":
        erreurs = controler_session(Path(args[1]), args[2], args[3])
    else:
        erreurs = ["arguments invalides"]
    for erreur in erreurs:
        print(erreur, file=sys.stderr)
    return 1 if erreurs else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
