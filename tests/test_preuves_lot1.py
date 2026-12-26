"""Chaîne de preuve du lot 1 de la 0.2.10 : conforme telle que versée, refusée si une pièce change."""
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

MESURE = Path(__file__).resolve().parent / "comportement" / "mesure-3b3567b-lot1"


def verifier(mesure: Path) -> subprocess.CompletedProcess:
    return subprocess.run([sys.executable, "-X", "utf8", str(mesure / "notation" / "verifier.py")],
                          capture_output=True, text=True, encoding="utf-8")


class PreuvesLot1(unittest.TestCase):
    def test_chaine_versee_conforme(self):
        resultat = verifier(MESURE)
        self.assertEqual(resultat.returncode, 0, resultat.stdout + resultat.stderr)

    def test_piece_alteree_refusee(self):
        with tempfile.TemporaryDirectory() as dossier:
            copie = Path(shutil.copytree(MESURE, Path(dossier, "mesure")))
            for nom in ("essai-1/reponses/C07.md", "notation/notation-WA.md"):
                with (copie / nom).open("a", encoding="utf-8") as fichier:
                    fichier.write("ajout\n")
            resultat = verifier(copie)
        self.assertEqual(resultat.returncode, 1, resultat.stderr)
        for attendu in ("empreinte scellée non retrouvée : essai-1/reponses/C07.md", "extraction différente : essai-1/reponses/C07.md",
                        "lot des correcteurs différent : essai-1/reponses/C07.md", "pièce modifiée : notation-WA.md"):
            self.assertIn(attendu, resultat.stdout)


if __name__ == "__main__":
    unittest.main()
