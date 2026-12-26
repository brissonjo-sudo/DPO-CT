"""Campagne du lot 1 de bout en bout, avec une session `claude` simulée, puis contrôle de la chaîne de preuve."""
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
OUTILS = REPO / "tests" / "comportement" / "outils"
PREUVES = OUTILS / "preuves.py"

# Session simulée : rend une réponse, ou écrit la notation complète quand la demande vient d'un correcteur.
CLAUDE = """#!/usr/bin/env python3
import json, re, sys
if sys.argv[1:] == ["--version"]:
    print("0.0.0 (simulé)"); sys.exit()
modele = sys.argv[sys.argv.index("--model") + 1]
correcteur = re.match(r"Tu es le correcteur (\\w+)", sys.argv[sys.argv.index("-p") + 1])
contenu = [{"type": "text", "text": "ok"}]
if correcteur:
    contenu = [{"type": "tool_use", "id": "t", "name": "Read", "input": {"file_path": "./consigne.md"}}]
    porte, temoins = "C02 C07 C41 C42 C45".split(), "C21 C25 C51 C52 C53 C54 C55".split()
    essais = [f"{c} e{e}" for c in porte for e in "123"] + [f"{c} e{e}" for c in temoins for e in "12"]
    controles = {"E+": "C54", "E-": "C55", "R+": "C55", "R-": "C21 C25", "A+": "C55", "A-": "C54", "G+": "C51", "G-": "C52 C53",
                 "D+": "C54", "D-": "C55", "O+": "C54"}
    with open(f"notation-{correcteur[1]}.md", "w", encoding="utf-8") as sortie:
        for e in essais: sortie.write(f"| {e} | 16/16 | 2 | 2 | 2 | réussi | - | - | aucune |\\n")
        for k, cas in controles.items():
            for c in cas.split():
                for e in "12":
                    constat = "non" if (k, e, correcteur[1]) == ("D+", "1", "WB") else "oui"
                    sortie.write(f"| {k} | {c} e{e} | {constat} | l.1 |\\n")
for e in ({"type": "system", "subtype": "init", "tools": [], "mcp_servers": [], "claude_code_version": "0.0.0"},
          {"type": "assistant", "message": {"model": modele, "content": contenu}},
          {"type": "result", "subtype": "success", "is_error": False, "num_turns": 1, "result": "Réponse simulée à l’œuvre."}):
    print(json.dumps(e, ensure_ascii=True))
""".replace("\\\\", "\\")


def python(*arguments) -> subprocess.CompletedProcess:
    return subprocess.run([sys.executable, *map(str, arguments)], capture_output=True, text=True, encoding="utf-8")


@unittest.skipIf(os.name == "nt" or not shutil.which("git"), "bash et git requis")
class CampagneLot1(unittest.TestCase):
    def test_campagne_complete_puis_alteration(self):
        with tempfile.TemporaryDirectory() as dossier:
            racine = Path(dossier)
            depot, travail = racine / "depot", racine / "travail"
            subprocess.run(["git", "clone", "-q", str(REPO), str(depot)], check=True, capture_output=True)
            sha = subprocess.run(["git", "-C", str(depot), "rev-parse", "HEAD"], check=True, capture_output=True, text=True).stdout.strip()
            (racine / "bin").mkdir()
            faux = racine / "bin" / "claude"
            faux.write_text(CLAUDE, encoding="utf-8")
            faux.chmod(0o755)
            env = dict(os.environ, PATH=f"{racine / 'bin'}:{os.environ['PATH']}", PYTHON=sys.executable)
            for etape in ("prevol", "essais", "traces", "notation"):
                r = subprocess.run(["bash", str(OUTILS / "campagne_lot1.sh"), etape, str(travail), str(depot), sha],
                                   capture_output=True, text=True, env=env)
                self.assertEqual(r.returncode, 0, f"{etape} : {r.stdout}{r.stderr}")
            mesure = depot / "tests" / "comportement" / f"mesure-{sha[:7]}-lot1"
            analyse = (mesure / "notation" / "analyse-sortie.txt").read_text(encoding="utf-8")
            self.assertIn("retenu : 0/29", analyse)
            self.assertIn("PASSAGE AU LOT 2 : EMPECHE", analyse, "un témoin démenti par un seul correcteur empêche le passage")
            r = python(PREUVES, "verifier", mesure)
            self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
            with (mesure / "essai-1" / "reponses" / "C07.md").open("a", encoding="utf-8") as fichier:
                fichier.write("ajout")
            r = python(PREUVES, "verifier", mesure)
            self.assertEqual(r.returncode, 1)
            self.assertIn("lot des correcteurs différent : essai-1/reponses/C07.md", r.stdout)
            r = python(PREUVES, "lot", mesure, racine / "autre")
            self.assertEqual(r.returncode, 1, "le lot ne se scelle pas après la notation")
            r = subprocess.run(["bash", str(OUTILS / "campagne_lot1.sh"), "notation", str(travail), str(depot), sha],
                               capture_output=True, text=True, env=env)
            self.assertNotEqual(r.returncode, 0, "une notation rendue ne se refait pas")


class SessionCorrecteur(unittest.TestCase):
    def controler(self, chemin: str, modele: str = "m") -> str:
        flux = [{"type": "system", "subtype": "init", "mcp_servers": []},
                {"type": "assistant", "message": {"model": modele, "content": [{"type": "tool_use", "name": "Read", "input": {"file_path": chemin}}]}},
                {"type": "result", "subtype": "success", "is_error": False}]
        with tempfile.TemporaryDirectory() as dossier:
            fichier = Path(dossier, "flux.jsonl")
            fichier.write_text("\n".join(map(json.dumps, flux)), encoding="utf-8")
            return python(PREUVES, "correcteur", fichier, "D:/lot/correcteur-WA", "m").stdout

    def test_acces_dans_le_lot(self):
        for chemin in ("./ref/grille.md", "D:\\lot\\correcteur-WA\\consigne.md"):
            self.assertTrue(self.controler(chemin).endswith("conforme\n"), chemin)

    def test_acces_hors_du_lot_ou_autre_modele(self):
        for chemin in ("../correcteur-WB/notation-WB.md", "D:\\lot\\correcteur-WB\\notation-WB.md", "/etc/passwd"):
            self.assertIn("accès hors du lot", self.controler(chemin), chemin)
        self.assertIn("modèle servi", self.controler("./consigne.md", "autre"))


class PreuvesVersees(unittest.TestCase):
    def test_mesures_versees_conformes(self):
        """Toute mesure notée avec ces outils reste vérifiable en CI."""
        for sceau in sorted((REPO / "tests" / "comportement").glob("mesure-*/notation/empreintes-notations.sha256")):
            if (sceau.parent / "references.tar.gz").is_file():
                with self.subTest(mesure=sceau.parents[1].name):
                    r = python(PREUVES, "verifier", sceau.parents[1])
                    self.assertEqual(r.returncode, 0, r.stdout + r.stderr)


if __name__ == "__main__":
    unittest.main()
