"""Lance les tests du dossier en parallèle, un processus par test, avec les mêmes tests que « unittest discover ».

Usage : python tests/lancer_en_parallele.py
Code de sortie 1 si un test échoue, si un module ne se charge pas ou si un test trouvé n'a pas été exécuté.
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
    r = subprocess.run([sys.executable, "-m", "unittest", identifiant], cwd=TESTS.parent, env=env,
                       stdout=subprocess.PIPE, stderr=subprocess.STDOUT, encoding="utf-8", errors="replace")
    # Un test qui n'a pas réellement tourné ne compte pas comme réussi.
    reussi = r.returncode == 0 and re.search(r"^Ran 1 test in ", r.stdout, re.M) is not None
    return identifiant, reussi, time.monotonic() - debut, r.stdout


def main() -> int:
    debut = time.monotonic()
    chargeur = unittest.TestLoader()
    tests = list(identifiants(chargeur.discover(str(TESTS))))
    if chargeur.errors:
        print("\n".join(chargeur.errors))
        return 1
    if not tests:
        print("Aucun test trouvé.")
        return 1
    with ThreadPoolExecutor(os.cpu_count() or 1) as processus:
        resultats = list(processus.map(lancer, tests))
    echecs = [r for r in resultats if not r[1]]
    ignores = sum("skipped=" in sortie for _, reussi, _, sortie in resultats if reussi)
    for identifiant, _, _, sortie in echecs:
        print(f"===== ÉCHEC : {identifiant}\n{sortie}")
    print("Tests les plus longs :")
    for identifiant, _, duree, _ in sorted(resultats, key=lambda r: -r[2])[:5]:
        print(f"  {duree:6.1f} s  {identifiant}")
    print(f"{len(tests)} tests, {len(echecs)} en échec, {ignores} ignorés, {time.monotonic() - debut:.0f} s")
    return 1 if echecs else 0


if __name__ == "__main__":
    sys.exit(main())
