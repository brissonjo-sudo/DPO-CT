"""Lance les tests du dossier en parallèle, un processus par test, avec les mêmes tests que « unittest discover ».

Usage : python tests/lancer_en_parallele.py
Un processus par cœur ; la variable TESTS_PROCESSUS fixe un autre nombre.
Code de sortie 1 si un test échoue, si un module ne se charge pas ou si un test trouvé n'a pas été exécuté.
Un test explicitement ignoré est compté à part, sans faire échouer la commande.
"""
import os
import re
import subprocess
import sys
import time
import unittest
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

TESTS = Path(__file__).resolve().parent
MOTIF = "test*.py"


def identifiants(suite):
    for test in suite:
        if isinstance(test, unittest.TestSuite):
            yield from identifiants(test)
        else:
            yield test.id()


def lancer(identifiant: str) -> tuple[str, bool, float, str]:
    chemins = [str(TESTS), os.environ.get("PYTHONPATH", "")]
    env = os.environ | {"PYTHONPATH": os.pathsep.join(filter(None, chemins))}
    debut = time.monotonic()
    r = subprocess.run([sys.executable, "-m", "unittest", "-v", identifiant], cwd=TESTS.parent, env=env,
                       stdout=subprocess.PIPE, stderr=subprocess.STDOUT, encoding="utf-8", errors="replace")
    # Réussi seulement si un seul test a tourné et si c'est bien celui demandé.
    reussi = r.returncode == 0 and f"({identifiant})" in r.stdout and re.search(r"^Ran 1 test in ", r.stdout, re.M) is not None
    return identifiant, reussi, time.monotonic() - debut, r.stdout


def main() -> int:
    debut = time.monotonic()
    chargeur = unittest.TestLoader()
    tests = list(identifiants(chargeur.discover(str(TESTS), MOTIF)))
    if chargeur.errors:
        print("\n".join(chargeur.errors))
        return 1
    if not tests:
        print("Aucun test trouvé.")
        return 1
    with ThreadPoolExecutor(int(os.environ.get("TESTS_PROCESSUS") or os.cpu_count() or 1)) as processus:
        resultats = list(processus.map(lancer, tests))
    echecs = [r for r in resultats if not r[1]]
    ignores = sum(re.search(r"^OK \(.*skipped=", sortie, re.M) is not None for _, reussi, _, sortie in resultats if reussi)
    for identifiant, _, _, sortie in echecs:
        print(f"===== ÉCHEC : {identifiant}\n{sortie}")
    print("Tests les plus longs :")
    for identifiant, _, duree, _ in sorted(resultats, key=lambda r: -r[2])[:5]:
        print(f"  {duree:6.1f} s  {identifiant}")
    print(f"{len(tests)} tests, {len(echecs)} en échec, {ignores} ignorés, {time.monotonic() - debut:.0f} s")
    return 1 if echecs else 0


if __name__ == "__main__":
    sys.exit(main())
