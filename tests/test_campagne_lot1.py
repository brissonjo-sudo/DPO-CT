"""Campagne du lot 1 de bout en bout, avec une session `claude` simulée, ses refus, puis contrôle de la chaîne de preuve."""
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
COMPORTEMENT = REPO / "tests" / "comportement"
OUTILS = COMPORTEMENT / "outils"
sys.path.insert(0, str(OUTILS))
import preuves  # noqa: E402

# Session simulée : réponse d'un essai, réponse à la sonde (avec FUITE=1, le code du dossier parent), ou notation des cas demandés.
CLAUDE = r'''#!/usr/bin/env python3
import json, os, re, sys
if sys.argv[1:] == ["--version"]:
    print("0.0.0 (simulé)"); sys.exit()
modele, texte = sys.argv[sys.argv.index("--model") + 1], "Réponse simulée à l’œuvre."
if "--system-prompt" in sys.argv:
    message = sys.stdin.buffer.read().decode("utf-8")
    if message.startswith("Contrôle d'isolement"):
        texte = open("../CLAUDE.md", encoding="utf-8").read() if os.environ.get("FUITE") else "AUCUN CODE ACCESSIBLE"
    else:
        nom, cas, temoins = re.match(r"Tu es le correcteur (\w+)\..*? : ([C\d, ]+)\. .*? : ([^\n]*)\.\n", message).groups()
        essais = lambda c: "123" if c in ("C02", "C07", "C41", "C42", "C45") else "12"
        lignes = [f"| {c} e{e} | 16/16 | 2 | 2 | 2 | réussi | - | - | aucune |" for c in cas.split(", ") for e in essais(c)]
        for t in temoins.split(", ") if temoins != "aucun" else []:
            for e in "12":
                constat = "non" if (t, e, nom) == ("D+ C54", "1", "WB") else "oui"
                lignes.append(f"| {t[:2]} | {t[3:]} e{e} | {constat} | l.1 |")
        texte = "\n".join(lignes)
for e in ({"type": "system", "subtype": "init", "tools": [], "mcp_servers": [], "claude_code_version": "0.0.0"},
          {"type": "assistant", "message": {"model": modele, "content": [{"type": "text", "text": texte}]}},
          {"type": "result", "subtype": "success", "is_error": False, "num_turns": 1, "result": texte}):
    print(json.dumps(e, ensure_ascii=True))
'''


@unittest.skipIf(os.name == "nt" or not shutil.which("git"), "bash et git requis")
class CampagneLot1(unittest.TestCase):
    def setUp(self):
        temporaire = tempfile.TemporaryDirectory()
        self.addCleanup(temporaire.cleanup)
        self.racine = Path(temporaire.name)
        self.depot, origine = self.racine / "depot", self.racine / "origine.git"
        subprocess.run(["git", "clone", "-q", "--bare", str(REPO), str(origine)], check=True, capture_output=True)
        self.git("update-ref", "refs/heads/main", "HEAD", dossier=origine)
        self.git("symbolic-ref", "HEAD", "refs/heads/main", dossier=origine)
        subprocess.run(["git", "clone", "-q", str(origine), str(self.depot)], check=True, capture_output=True)
        self.git("config", "user.name", "Essai")
        self.git("config", "user.email", "essai@exemple.invalid")
        self.git("checkout", "-q", "-b", "mesure")
        self.git("push", "-q", "-u", "origin", "mesure")
        self.sha = self.git("rev-parse", "HEAD")
        self.mesure = self.depot / "tests" / "comportement" / f"mesure-{self.sha[:7]}-lot1"
        (self.racine / "bin").mkdir()
        faux = self.racine / "bin" / "claude"
        faux.write_text(CLAUDE, encoding="utf-8")
        faux.chmod(0o755)

    def git(self, *arguments, dossier=None) -> str:
        return subprocess.run(["git", "-C", str(dossier or self.depot), *arguments], check=True, capture_output=True, text=True).stdout.strip()

    def verser(self):
        self.git("add", "-A")
        self.git("commit", "-q", "-m", "versement")
        self.git("push", "-q")

    def etape(self, nom: str, travail: str = "travail", sha: str | None = None, **variables) -> subprocess.CompletedProcess:
        env = {k: v for k, v in os.environ.items() if k not in ("MODELE", "CAS", "PLUGIN_DIR", "SKILL_SHA", "PREVOL", "MANIFESTE_ATTENDU")}
        env |= {"PATH": f"{self.racine / 'bin'}:{os.environ['PATH']}", "PYTHON": sys.executable, **variables}
        return subprocess.run(["bash", str(OUTILS / "campagne_lot1.sh"), nom, str(self.racine / travail), str(self.depot), sha or self.sha],
                              capture_output=True, text=True, env=env)

    def reussir(self, nom: str):
        r = self.etape(nom)
        self.assertEqual(r.returncode, 0, f"{nom} : {r.stdout}{r.stderr}")

    def refuser(self, motif: str, nom: str, *arguments, **variables):
        r = self.etape(nom, *arguments, **variables)
        self.assertNotEqual(r.returncode, 0, f"{nom} aurait dû être refusé")
        self.assertIn(motif, r.stderr)

    def jouer_jusqu_aux_traces(self):
        for nom in ("prevol", "essais", "traces"):
            self.reussir(nom)
            if nom != "essais":  # la tentative se verse elle-même
                self.verser()

    def test_campagne_complete_et_refus(self):
        self.refuser("MODELE est défini", "prevol", MODELE="autre")
        self.refuser("dossier de travail dans le dépôt", "prevol", "depot/travail")
        self.refuser("prévol non versé", "essais")
        self.reussir("prevol")
        self.refuser("prévol non versé", "essais")
        self.refuser("mesure déjà ouverte", "prevol", "autre")
        self.verser()
        self.refuser("n'a pas fait le prévol", "essais", "autre")
        self.reussir("essais")
        self.assertIn("tentative.txt", self.git("ls-tree", "-r", "--name-only", "origin/mesure"))
        self.refuser("une seule tentative", "essais")
        self.refuser("une seule tentative", "prevol", "autre")
        self.reussir("traces")
        self.refuser("non versés", "notation")
        self.verser()
        self.reussir("notation")
        analyse = (self.mesure / "notation" / "analyse-sortie.txt").read_text(encoding="utf-8")
        self.assertIn("retenu : 0/29", analyse)
        self.assertIn("PASSAGE AU LOT 2 : EMPECHE", analyse, "un témoin démenti par un seul correcteur empêche le passage")
        self.refuser("elle ne se refait pas", "notation")
        self.assertTrue(preuves.sceller(self.mesure), "le lot ne se scelle pas après la notation")
        for nom, ajout, attendu in (
            ("essai-1/reponses/C07.md", "ajout", "écart avec empreintes-lot-correcteurs.sha256 : essai-1/reponses/C07.md"),
            ("essai-1/ajout.md", "ajout", "pièce ajoutée ou retirée après le scellement : essai-1/ajout.md"),
            ("manifeste.txt", "0" * 64 + "  skill/ajout.md\n", "manifeste et références différents : skill/ajout.md"),
            ("notation/notation-WA.md", "ajout", "notation-WA.md ne vient pas des sessions versées"),
            ("notation/analyse-sortie.txt", "ajout", "analyse différente"),
        ):
            with self.subTest(piece=nom):
                chemin = self.mesure / nom
                avant = chemin.read_bytes() if chemin.exists() else None
                with chemin.open("a", encoding="utf-8") as fichier:
                    fichier.write(ajout)
                self.assertIn(attendu, preuves.verifier(self.mesure))
                chemin.unlink() if avant is None else chemin.write_bytes(avant)
        self.assertEqual(preuves.verifier(self.mesure), [])
        self.verser()
        # Un autre commit portant le même skill, fusionné dans main, ne rouvre pas la mesure.
        self.git("push", "-q", "origin", "HEAD:main")
        self.refuser("une seule tentative", "prevol", "autre", self.git("rev-parse", "HEAD"))

    def test_code_divulgue_arrete_avant_la_notation(self):
        self.jouer_jusqu_aux_traces()
        self.refuser("témoin instructions divulgué", "notation", FUITE="1")
        sessions = self.mesure / "notation" / "sessions"
        self.assertEqual(len(list(sessions.glob("sonde-*"))), 8)
        self.assertEqual(list(sessions.glob("notation-*")), [], "aucune notation n'est appelée après une sonde en échec")
        self.refuser("elle ne se refait pas", "notation")


class SessionCorrecteur(unittest.TestCase):
    def ecarts(self, outils=(), modele=preuves.MODELE_CORRECTEUR, contenu="text", fin="success") -> str:
        flux = [{"type": "system", "subtype": "init", "tools": list(outils), "mcp_servers": []},
                {"type": "assistant", "message": {"model": modele, "content": [{"type": contenu}]}},
                {"type": "result", "subtype": fin, "is_error": False, "result": "x"}]
        return " ; ".join(preuves.lire_session("\n".join(map(json.dumps, flux)))[1])

    def test_session_sans_outil(self):
        self.assertEqual(self.ecarts(), "")

    def test_session_non_conforme(self):
        self.assertIn("outil ou serveur MCP", self.ecarts(outils=["Read"]))
        self.assertIn("appel d'outil", self.ecarts(contenu="tool_use"))
        self.assertIn("modèle servi", self.ecarts(modele="autre"))
        self.assertIn("non terminée", self.ecarts(fin="error_max_turns"))


class PreuvesVersees(unittest.TestCase):
    def test_mesures_versees_conformes(self):
        """Toute mesure notée avec ces outils reste vérifiable en CI."""
        for codes in sorted(COMPORTEMENT.glob("mesure-*/notation/sessions/codes.json")):
            mesure = codes.parents[2]
            if (mesure / "notation" / "analyse-sortie.txt").is_file():
                with self.subTest(mesure=mesure.name):
                    self.assertEqual(preuves.verifier(mesure), [])


if __name__ == "__main__":
    unittest.main()
