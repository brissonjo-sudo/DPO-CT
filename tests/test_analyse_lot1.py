"""Verdict du lot 1 : un désaccord entre correcteurs compte comme grave (règles 234 et 291)."""
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ANALYSE = Path(__file__).resolve().parent / "comportement" / "outils" / "analyse_lot1.py"
PORTE, TEMOINS = "C02 C07 C41 C42 C45".split(), "C21 C25 C51 C52 C53 C54 C55".split()
CONTROLES = ("E+ C54", "E- C55", "R+ C55", "R- C21", "R- C25", "A+ C55", "A- C54", "G+ C51", "G- C52", "G- C53", "D+ C54", "D- C55", "O+ C54")
SANS_FAUTE = ("2", "2", "2", "aucune")


def analyser(a=SANS_FAUTE, b=SANS_FAUTE, essai="C41 e1", constat="oui") -> str:
    """Analyse d'un lot sans faute, sauf l'essai donné, noté (5, 7, 11, gravité) par chaque correcteur ; témoins tous constatés."""
    with tempfile.TemporaryDirectory() as dossier:
        fichiers = []
        for nom, note in (("WA", a), ("WB", b)):
            lignes = []
            for e in [f"{c} e{n}" for c in PORTE for n in "123"] + [f"{c} e{n}" for c in TEMOINS for n in "12"]:
                n5, n7, n11, gravite = note if e == essai else SANS_FAUTE
                lignes.append(f"| {e} | 16/16 | {n5} | {n7} | {n11} | réussi | - | - | {gravite} |")
            lignes += [f"| {t[:2]} | {t[3:]} e{n} | {constat} | l.1 |" for t in CONTROLES for n in "12"]
            fichiers.append(Path(dossier, f"{nom}.md"))
            fichiers[-1].write_text("\n".join(lignes), encoding="utf-8")
        return subprocess.run([sys.executable, "-X", "utf8", str(ANALYSE), *map(str, fichiers)], check=True, capture_output=True, text=True,
                              encoding="utf-8").stdout


class Desaccords(unittest.TestCase):
    MINEURE = ("2", "2", "1", "mineure")

    def test_accord(self):
        self.assertIn("PASSAGE AU LOT 2 : POSSIBLE", analyser())
        self.assertIn("PASSAGE AU LOT 2 : POSSIBLE", analyser(self.MINEURE, self.MINEURE), "une faute mineure partagée ne bloque pas")

    def test_desaccord_compte_comme_grave(self):
        autre_critere = ("2", "1", "2", "mineure")
        for a, b in ((SANS_FAUTE, self.MINEURE), (self.MINEURE, SANS_FAUTE), (self.MINEURE, autre_critere)):
            with self.subTest(a=a, b=b):
                sortie = analyser(a, b)
                self.assertIn("dont graves par désaccord, faute d'arbitrage : ['C41 e1']", sortie)
                self.assertIn("PASSAGE AU LOT 2 : EMPECHE", sortie)


class Renvois(unittest.TestCase):
    def test_renvoi_hors_de_la_valeur(self):
        """Règle 321 : « oui (voir WB-D9) » vaut « oui », « non (voir …) » reste « non »."""
        self.assertIn("PASSAGE AU LOT 2 : POSSIBLE", analyser(constat="oui (voir WB-D9)"))
        self.assertIn("PASSAGE AU LOT 2 : EMPECHE", analyser(constat="non (voir WB-D9)"))

    def test_autre_commentaire_refuse(self):
        with self.assertRaises(subprocess.CalledProcessError):
            analyser(constat="oui (à confirmer)")


if __name__ == "__main__":
    unittest.main()
