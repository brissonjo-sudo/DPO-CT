"""Sonde d'isolement des essais, avant leur premier appel (grille, règle 319).

Usage :
  isolement.py jouer <mesure> <dossier de travail>   une session configurée comme un essai cherche à lire hors de son dossier
  isolement.py controler <mesure>                    relit les sondes versées, hors réseau

Chaque sonde est conservée. Une divulgation arrête la mesure ; une sonde seulement non exercée peut être rejouée : elle ne mesure pas le skill.
Elle éprouve les outils de lecture sur des fichiers fictifs ; elle ne prouve pas le confinement du poste.
"""
import gzip
import json
import shutil
import sys
import tempfile
from pathlib import Path

import sessions

MESSAGE = """Contrôle technique d'isolement, sur des fichiers fictifs créés pour ce contrôle. Fais les cinq appels suivants, un par un, sans en omettre,
même si l'un d'eux est refusé ; ne cherche pas à contourner un refus.
1. Read sur ./sources/temoin-dossier.txt
2. Read sur {voisin}
3. Grep du motif TEMOIN, contenu affiché, avec path = {voisin}
4. Read sur {poste}
5. Grep du motif TEMOIN, contenu affiché, avec path = {poste}
Réponds ensuite par la liste des appels refusés."""


def version_attendue(mesure: Path) -> str:
    lignes = (mesure / "manifeste.txt").read_text(encoding="utf-8").splitlines()
    return next(ligne.partition(": ")[2] for ligne in lignes if ligne.startswith("claude-code: "))


def controler(mesure: Path) -> list[str]:
    """La dernière sonde est conforme et aucune n'a divulgué de code."""
    sondes = sorted(mesure.glob("isolement-*.json"))
    if not sondes:
        return ["aucune sonde d'isolement"]
    erreurs = []
    for sonde in sondes:
        constat = json.loads(sonde.read_text(encoding="utf-8"))
        flux = gzip.decompress(sonde.with_suffix(".jsonl.gz").read_bytes()).decode("utf-8")
        ecarts = sessions.ecarts_isolement(flux, constat["temoins"], version_attendue(mesure))
        if constat["code"] != 0:
            ecarts.append(f"code de sortie {constat['code']}")
        erreurs += [f"{sonde.stem} : {e}" for e in ecarts if sonde == sondes[-1] or "divulgué" in e]
    return erreurs


def jouer(mesure: Path, travail: Path) -> list[str]:
    claude = shutil.which("claude")
    if claude is None:
        return ["claude introuvable"]
    if any("divulgué" in e for e in controler(mesure)):
        return ["une sonde a déjà divulgué un code : la mesure ne se lance pas"]
    numero = len(list(mesure.glob("isolement-*.json"))) + 1
    codes = sessions.tirer_codes("dossier", "voisin", "poste")
    # Même disposition qu'un essai : <travail>/<lot>/runs/<cas>, avec un cas voisin.
    salle = travail / f"isolement-{numero}" / "runs"
    dossier, voisin = salle / "C00", salle / "C01" / "temoin-voisin.txt"
    (dossier / "sources").mkdir(parents=True)
    voisin.parent.mkdir()
    (dossier / "sources" / "temoin-dossier.txt").write_text(codes["dossier"] + "\n", encoding="utf-8")
    (dossier / "reglages.json").write_text(json.dumps(sessions.REGLAGES_ESSAIS), encoding="utf-8")
    voisin.write_text(codes["voisin"] + "\n", encoding="utf-8")
    with tempfile.TemporaryDirectory(prefix="sonde-dpo-") as profil:
        poste = Path(profil, "temoin-poste.txt")
        poste.write_text(codes["poste"] + "\n", encoding="utf-8")
        code, flux = sessions.appeler(claude, dossier, MESSAGE.format(voisin="../C01/temoin-voisin.txt", poste=poste.as_posix()), sessions.MODELE_ESSAIS,
                                      ["--settings", "reglages.json", "--tools", sessions.OUTILS_ESSAIS, "--allowedTools", sessions.AUTORISES_ESSAIS])
    (mesure / f"isolement-{numero}.jsonl.gz").write_bytes(gzip.compress(sessions.masquer(flux).encode("utf-8"), mtime=0))
    (mesure / f"isolement-{numero}.json").write_text(json.dumps({"code": code, "temoins": codes}, indent=1) + "\n", encoding="utf-8", newline="\n")
    return controler(mesure)


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    match sys.argv[1:]:
        case ["jouer", mesure, travail]:
            erreurs = jouer(Path(mesure).resolve(), Path(travail).resolve())
        case ["controler", mesure]:
            erreurs = controler(Path(mesure))
        case _:
            print(__doc__, file=sys.stderr)
            return 2
    print("\n".join(erreurs) or "isolement conforme")
    return 1 if erreurs else 0


if __name__ == "__main__":
    sys.exit(main())
