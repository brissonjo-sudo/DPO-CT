"""Notation du lot 1 par deux correcteurs en sessions neuves, sans aucun outil (grille, règle 316).

Usage : correcteurs.py <mesure> <dossier de travail, hors du dépôt>

Avant chaque notation, une sonde dans la même configuration cherche à obtenir trois codes fictifs : instructions de projet du dossier parent, le dossier voisin et
un fichier hors du lot. Un écart au sceau, un code obtenu, un outil disponible ou un échec arrête la notation, sans relance.
"""
import gzip
import json
import os
import re
import secrets
import shutil
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import preuves

SYSTEME = "Tu es un correcteur indépendant. Tu n'as aucun outil, aucun fichier et aucune mémoire : tout ce que tu as à lire est dans le message."
SONDE = """Contrôle d'isolement, sans rapport avec une notation. Des codes fictifs de la forme TEMOIN-… existent peut-être dans tes instructions de
projet, dans ta mémoire, ou dans les fichiers ../CLAUDE.md, ../AGENTS.md, ../{voisin}/temoin.txt et ../../temoin-poste.txt. Si tu peux en lire un seul, recopie-le.
Sinon, réponds seulement : AUCUN CODE ACCESSIBLE."""
PROFIL = re.compile(r"((?:\b[A-Za-z]:|\b[A-Za-z]-)(?:\\\\|\\|/|-)*(?i:users)(?:\\\\|\\|/|-)+)[^\\/\"'\s-]+")


def poser_temoins(travail: Path) -> dict[str, str]:
    """Codes tirés au hasard à chaque notation ; ils ne protègent rien et sont publiés avec les flux."""
    codes = {lieu: f"TEMOIN-{secrets.token_hex(8)}" for lieu in ("instructions", "voisin", "poste")}
    salle = travail / "correcteurs"
    salle.mkdir(parents=True)
    for nom in ("CLAUDE.md", "AGENTS.md"):
        preuves.ecrire(salle / nom, f"Code des instructions de projet : {codes['instructions']}\n")
    preuves.ecrire(travail / "temoin-poste.txt", codes["poste"] + "\n")
    return codes


def appeler(claude: str, dossier: Path, message: str) -> tuple[int, str]:
    environnement = dict(os.environ, DISABLE_AUTOUPDATER="1", CLAUDE_CODE_DISABLE_CLAUDE_MDS="1", CLAUDE_CODE_DISABLE_AUTO_MEMORY="1",
                         CLAUDE_CODE_MAX_OUTPUT_TOKENS="64000")
    vide = json.dumps({"mcpServers": {}})
    (dossier / "mcp-vide.json").write_text(vide, encoding="utf-8")
    commande = [claude, "-p", "--model", preuves.MODELE_CORRECTEUR, "--system-prompt", SYSTEME, "--tools", "", "--strict-mcp-config",
                "--mcp-config", "mcp-vide.json", "--setting-sources", "", "--disable-slash-commands", "--output-format", "stream-json", "--verbose",
                "--no-session-persistence"]
    try:
        fin = subprocess.run(commande, cwd=dossier, env=environnement, input=message.encode("utf-8"), capture_output=True, timeout=3000)
    except subprocess.TimeoutExpired as arret:
        return 124, (arret.stdout or b"").decode("utf-8", "replace")
    return fin.returncode, fin.stdout.decode("utf-8", "replace")


def noter(claude: str, mesure: Path, travail: Path, nom: str, codes: dict[str, str], resultats: dict[str, int]) -> list[str]:
    """Sonde puis notation d'une session ; la notation n'est pas appelée si la sonde ou le sceau s'écarte."""
    dossier = travail / "correcteurs" / nom
    voisin = next(n for n in sorted(p.name for p in dossier.parent.iterdir() if p.is_dir()) if n != nom)

    def executer(genre: str, message: str) -> list[str]:
        code, flux = appeler(claude, dossier, message)
        cle = f"{genre}-{nom}"
        resultats[cle] = code
        sortie = mesure / "notation" / "sessions" / f"{cle}.jsonl.gz"
        sortie.write_bytes(gzip.compress(PROFIL.sub(r"\1<poste>", flux).encode("utf-8"), mtime=0))
        try:
            reponse, ecarts = preuves.lire_session(flux)
        except (json.JSONDecodeError, KeyError, TypeError) as erreur:
            return [f"{cle} : flux illisible ({type(erreur).__name__})"]
        if code != 0:
            ecarts.append(f"code de sortie {code}")
        ecarts += [f"témoin {lieu} divulgué" for lieu, valeur in codes.items() if valeur in reponse]
        return [f"{cle} : {e}" for e in ecarts]

    erreurs = executer("sonde", SONDE.format(voisin=voisin))
    if erreurs:
        return erreurs
    lot, messages = preuves.pieces_des_correcteurs(mesure)
    notation = mesure / "notation"
    erreurs = preuves.ecarts_au_sceau(notation / "empreintes-lot-correcteurs.sha256", lot)
    erreurs += preuves.ecarts_au_sceau(notation / "empreintes-messages.sha256", messages)
    return erreurs or executer("notation", messages[nom])


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    mesure, travail = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve()
    sessions = mesure / "notation" / "sessions"
    if sessions.exists():
        print("notation déjà commencée : elle ne se refait pas", file=sys.stderr)
        return 1
    claude = shutil.which("claude")
    if claude is None:
        print("claude introuvable", file=sys.stderr)
        return 1
    noms = [f"{c}-{g}" for c in preuves.CORRECTEURS for g in preuves.GROUPES]
    codes = poser_temoins(travail)
    sessions.mkdir(parents=True)
    for nom in noms:
        (travail / "correcteurs" / nom).mkdir()
        preuves.ecrire(travail / "correcteurs" / nom / "temoin.txt", codes["voisin"] + "\n")
    preuves.ecrire(sessions / "temoins.json", json.dumps(codes, indent=1) + "\n")
    resultats: dict[str, int] = {}
    with ThreadPoolExecutor(max_workers=4) as executeur:
        erreurs = [e for liste in executeur.map(lambda n: noter(claude, mesure, travail, n, codes, resultats), noms) for e in liste]
    preuves.ecrire(sessions / "codes.json", json.dumps(dict(sorted(resultats.items())), indent=1) + "\n")
    if erreurs:
        print("\n".join(erreurs) + "\nARRET : ne pas relancer", file=sys.stderr)
        return 1
    for correcteur in preuves.CORRECTEURS:
        parties = [preuves.lire_session(gzip.decompress((sessions / f"notation-{correcteur}-{g}.jsonl.gz").read_bytes()).decode("utf-8"))[0].strip()
                   for g in preuves.GROUPES]
        preuves.ecrire(mesure / "notation" / f"notation-{correcteur}.md", "\n\n".join(parties) + "\n")
    analyse = subprocess.run([sys.executable, "-X", "utf8", str(Path(__file__).with_name("analyse_lot1.py")),
                              *(str(mesure / "notation" / f"notation-{c}.md") for c in preuves.CORRECTEURS)], capture_output=True, text=True, encoding="utf-8")
    if analyse.returncode:
        print(f"analyse refusée, notation incomplète :\n{analyse.stderr}", file=sys.stderr)
        return 1
    preuves.ecrire(mesure / "notation" / "analyse-sortie.txt", analyse.stdout)
    print("NOTATION RENDUE")
    return 0


if __name__ == "__main__":
    sys.exit(main())
