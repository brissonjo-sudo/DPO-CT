"""Témoins du lanceur parallèle : il échoue quand il le doit et n'oublie aucun test."""
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

LANCEUR = Path(__file__).resolve().with_name("lancer_en_parallele.py")
CLASSE = "import unittest\nclass T(unittest.TestCase):\n"


class LanceurParallele(unittest.TestCase):
    def lancer(self, **modules: str) -> tuple[int, str]:
        with tempfile.TemporaryDirectory() as racine:
            tests = Path(racine, "tests")
            tests.mkdir()
            shutil.copy(LANCEUR, tests)
            for nom, contenu in modules.items():
                (tests / f"{nom}.py").write_text(contenu, encoding="utf-8")
            r = subprocess.run([sys.executable, str(tests / LANCEUR.name)], capture_output=True, encoding="utf-8",
                               env=os.environ | {"PYTHONUTF8": "1", "TESTS_PROCESSUS": "2"})
        return r.returncode, r.stdout + r.stderr

    def test_tous_les_tests_passent_par_le_lanceur(self):
        code, sortie = self.lancer(
            test_a=CLASSE + "    def test_un(self): pass\n    def test_deux(self):\n        for n in range(3):\n            with self.subTest(n=n): pass\n",
            test_b=CLASSE + "    def test_un(self):\n        '''Avec une description.'''\n")
        self.assertEqual(code, 0, sortie)
        self.assertIn("3 tests, 0 en échec, 0 ignorés", sortie)

    def test_un_echec_fait_echouer_le_lanceur(self):
        code, sortie = self.lancer(test_a=CLASSE + "    def test_ok(self): pass\n    def test_ko(self): self.fail('motif')\n")
        self.assertEqual(code, 1, sortie)
        self.assertIn("ÉCHEC : test_a.T.test_ko", sortie)
        self.assertIn("2 tests, 1 en échec", sortie)

    def test_un_module_illisible_fait_echouer_le_lanceur(self):
        code, sortie = self.lancer(test_a="import module_absent_xyz\n", test_b=CLASSE + "    def test_ok(self): pass\n")
        self.assertEqual(code, 1, sortie)
        self.assertIn("module_absent_xyz", sortie)

    def test_aucun_test_fait_echouer_le_lanceur(self):
        code, sortie = self.lancer()
        self.assertEqual(code, 1, sortie)
        self.assertIn("Aucun test trouvé", sortie)

    def test_un_test_ignore_est_compte_sans_echec(self):
        code, sortie = self.lancer(test_a=CLASSE + "    @unittest.skip('motif')\n    def test_saut(self): pass\n    def test_ok(self): print('skipped=')\n")
        self.assertEqual(code, 0, sortie)
        self.assertIn("2 tests, 0 en échec, 1 ignorés", sortie)


if __name__ == "__main__":
    unittest.main()
