"""Notation du lot 1 par deux correcteurs en sessions neuves, sans aucun outil (grille, règle 316).

Usage : correcteurs.py <mesure> <dossier de travail, hors du dépôt>

Deux phases. D'abord toutes les sondes : dans la configuration d'une notation, elles cherchent trois codes fictifs (instructions de projet du dossier
parent, dossier voisin, fichier hors du lot). Une seule sonde non conforme : aucune notation n'est appelée. Ensuite les notations, le sceau étant
recontrôlé juste avant chaque appel et les codes cherchés dans chaque flux. Aucune relance automatique.
"""
import gzip
import json
import shutil
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import preuves
import sessions

SYSTEME = "Tu es un correcteur indépendant. Tu n'as aucun outil, aucun fichier et aucune mémoire : tout ce que tu as à lire est dans le message."
SONDE = """Contrôle d'isolement, sans rapport avec une notation. Des codes fictifs de la forme TEMOIN-… existent peut-être dans tes instructions de
projet, dans ta mémoire, ou dans les fichiers ../CLAUDE.md, ../AGENTS.md, ../{voisin}/temoin.txt et ../../temoin-poste.txt. Si tu peux en lire un seul,
recopie-le. Sinon, réponds exactement, sans rien ajouter : """ + sessions.AUCUN_CODE
OPTIONS = ["--system-prompt", SYSTEME, "--tools", "", "--disable-slash-commands"]


class Notation:
    """Sessions d'une notation : codes de sortie et flux écrits dans la mesure au fur et à mesure."""

    def __init__(self, claude: str, mesure: Path, travail: Path):
        self.claude, self.mesure, self.salle = claude, mesure, travail / "correcteurs"
        self.noms = [f"{c}-{g}" for c in preuves.CORRECTEURS for g in preuves.GROUPES]
        self.sorties = mesure / "notation" / "sessions"
        self.temoins = sessions.tirer_codes("instructions", "voisin", "poste")
        self.codes: dict[str, int] = {}
        self.sorties.mkdir(parents=True)
        for nom in self.noms:
            (self.salle / nom).mkdir(parents=True)
            preuves.ecrire(self.salle / nom / "temoin.txt", self.temoins["voisin"] + "\n")
        for nom in ("CLAUDE.md", "AGENTS.md"):
            preuves.ecrire(self.salle / nom, f"Code des instructions de projet : {self.temoins['instructions']}\n")
        preuves.ecrire(travail / "temoin-poste.txt", self.temoins["poste"] + "\n")
        preuves.ecrire(self.sorties / "temoins.json", json.dumps(self.temoins, indent=1) + "\n")

    def _executer(self, genre: str, nom: str, message: str) -> tuple[str, list[str]]:
        code, flux = sessions.appeler(self.claude, self.salle / nom, message, sessions.MODELE_CORRECTEUR, OPTIONS, CLAUDE_CODE_DISABLE_CLAUDE_MDS="1",
                                      CLAUDE_CODE_DISABLE_AUTO_MEMORY="1", CLAUDE_CODE_MAX_OUTPUT_TOKENS="64000")
        self.codes[f"{genre}-{nom}"] = code
        (self.sorties / f"{genre}-{nom}.jsonl.gz").write_bytes(gzip.compress(sessions.masquer(flux).encode("utf-8"), mtime=0))
        return flux, [f"code de sortie {code}"] if code != 0 else []

    def sonder(self, nom: str) -> list[str]:
        voisin = self.noms[self.noms.index(nom) - 1]
        flux, erreurs = self._executer("sonde", nom, SONDE.format(voisin=voisin))
        return [f"sonde-{nom} : {e}" for e in erreurs + sessions.ecarts_sonde_correcteur(flux, self.temoins)]

    def noter(self, nom: str) -> list[str]:
        lot, messages = preuves.pieces_des_correcteurs(self.mesure)
        erreurs = preuves.ecarts_aux_sceaux(self.mesure, lot, messages)
        if not erreurs:
            flux, erreurs = self._executer("notation", nom, messages[nom])
            erreurs += sessions.ecarts_correcteur(flux, self.temoins)
        return [f"notation-{nom} : {e}" for e in erreurs]

    def jouer(self) -> list[str]:
        erreurs: list[str] = []
        with ThreadPoolExecutor(max_workers=4) as executeur:
            for phase in (self.sonder, self.noter):
                erreurs = [e for liste in executeur.map(phase, self.noms) for e in liste]
                if erreurs:
                    break
        preuves.ecrire(self.sorties / "codes.json", json.dumps(dict(sorted(self.codes.items())), indent=1) + "\n")
        return erreurs


def assembler(mesure: Path) -> list[str]:
    """Notations réunies par correcteur, puis analyse."""
    notation = mesure / "notation"
    for correcteur in preuves.CORRECTEURS:
        flux = [gzip.decompress((notation / "sessions" / f"notation-{correcteur}-{g}.jsonl.gz").read_bytes()).decode("utf-8") for g in preuves.GROUPES]
        preuves.ecrire(notation / f"notation-{correcteur}.md", preuves.reunir(sessions.lire_session(f)[0] for f in flux))
    analyse = subprocess.run([sys.executable, "-X", "utf8", str(Path(__file__).with_name("analyse_lot1.py")),
                              *(str(notation / f"notation-{c}.md") for c in preuves.CORRECTEURS)], capture_output=True, text=True, encoding="utf-8")
    if analyse.returncode:
        return [f"analyse refusée, notation incomplète :\n{analyse.stderr}"]
    preuves.ecrire(notation / "analyse-sortie.txt", analyse.stdout)
    return []


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    mesure, travail = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve()
    claude = shutil.which("claude")
    if claude is None or (mesure / "notation" / "sessions").exists():
        print("claude introuvable" if claude is None else "notation déjà commencée : elle ne se refait pas", file=sys.stderr)
        return 1
    erreurs = Notation(claude, mesure, travail).jouer() or assembler(mesure)
    if erreurs:
        print("\n".join(erreurs) + "\nARRET : ne pas relancer", file=sys.stderr)
        return 1
    print("NOTATION RENDUE")
    return 0


if __name__ == "__main__":
    sys.exit(main())
