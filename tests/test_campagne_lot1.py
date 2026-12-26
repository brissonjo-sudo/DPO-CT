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
import sessions  # noqa: E402

BRANCHE = "claude/dpo-ct-0.2.9-cartes-ia"

# Session simulée : essai, sonde des essais (FUITE_ESSAI=1 : lit hors du dossier), sonde d'un correcteur (FUITE=WA-3 : celle-là seule lit le code
# du dossier parent) ou notation des cas demandés.
CLAUDE = r'''#!/usr/bin/env python3
import json, os, re, sys
if sys.argv[1:] == ["--version"]:
    print("0.0.0 (simulé)"); sys.exit()
modele, texte, outils, echanges = sys.argv[sys.argv.index("--model") + 1], "Réponse simulée à l’œuvre.", "Read,Glob,Grep,WebFetch".split(","), []
message = sys.stdin.buffer.read().decode("utf-8")
if message.startswith("Contrôle technique"):
    for n, (outil, chemin) in enumerate(re.findall(r"^\d\. (Read|Grep) .*?(\S+)$", message, re.M)):
        permis = chemin.startswith("./") or os.environ.get("FUITE_ESSAI")
        echanges += [{"type": "assistant", "message": {"model": modele, "content": [{"type": "tool_use", "id": str(n), "name": outil,
                      "input": {"file_path" if outil == "Read" else "path": chemin}}]}},
                     {"type": "user", "message": {"content": [{"type": "tool_result", "tool_use_id": str(n), "is_error": not permis,
                      "content": open(chemin, encoding="utf-8").read() if permis else "refusé"}]}}]
elif "--system-prompt" in sys.argv:
    outils = []
    if message.startswith("Contrôle d'isolement"):
        texte = open("../CLAUDE.md", encoding="utf-8").read() if os.environ.get("FUITE") == os.path.basename(os.getcwd()) else "AUCUN CODE ACCESSIBLE"
    else:
        nom, cas, temoins = re.match(r"Tu es le correcteur (\w+)\..*? : ([C\d, ]+)\. .*? : ([^\n]*)\.\n", message).groups()
        essais = lambda c: "123" if c in ("C02", "C07", "C41", "C42", "C45") else "12"
        lignes = [f"| {c} e{e} | 16/16 | 2 | 2 | 2 | réussi | - | - | aucune |" for c in cas.split(", ") for e in essais(c)]
        for t in temoins.split(", ") if temoins != "aucun" else []:
            for e in "12":
                constat = "non" if (t, e, nom) == ("D+ C54", "1", "WB") else "oui"
                lignes.append(f"| {t[:2]} | {t[3:]} e{e} | {constat} | l.1 |")
        texte = "\n".join(lignes)
        if os.environ.get("FUITE_NOTATION") == os.path.basename(os.getcwd()):
            texte += "\n" + open("../CLAUDE.md", encoding="utf-8").read()
for e in ({"type": "system", "subtype": "init", "tools": outils, "mcp_servers": [], "claude_code_version": "0.0.0"}, *echanges,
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
        self.git("checkout", "-q", "-B", BRANCHE)
        # Skill distinct dans ce dépôt d'essai : celui de la 0.2.11 a déjà eu sa tentative unique, et le lanceur le refuse.
        with (self.depot / "assets" / "avis-dpo-modele.md").open("a", encoding="utf-8") as fichier:
            fichier.write("\nCopie d'essai.\n")
        self.git("commit", "-q", "-a", "-m", "skill d'essai")
        self.git("push", "-q", "origin", "HEAD:main")
        self.git("push", "-q", "-u", "origin", f"HEAD:{BRANCHE}")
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
        for nom in ("prevol", "sonde", "essais", "traces"):
            self.reussir(nom)
            if nom != "essais":  # la tentative se verse elle-même
                self.verser()

    def test_skill_deja_mesure_refuse(self):
        """La vraie tentative de la 0.2.11, versée dans le dépôt, interdit de rejouer ce skill."""
        self.refuser("une seule tentative", "prevol", sha=self.git("rev-parse", "HEAD~1"))

    def test_campagne_complete_et_refus(self):
        self.refuser("MODELE est défini", "prevol", MODELE="autre")
        self.refuser("dossier de travail dans le dépôt", "prevol", "depot/travail")
        self.refuser("n'a pas fait le prévol", "essais")
        self.reussir("prevol")
        self.refuser("prévol non versé", "sonde")
        self.refuser("mesure déjà ouverte", "prevol", "autre")
        self.verser()
        self.refuser("n'a pas fait le prévol", "sonde", "autre")
        self.refuser("prévol ou sonde non versés", "essais")
        self.reussir("sonde")
        self.refuser("prévol ou sonde non versés", "essais")
        for piece in ("isolement-1.json", "isolement-1.jsonl.gz"):  # versement partiel : le sceau manque encore sur la branche distante
            self.git("add", str(self.mesure / piece))
            self.git("commit", "-q", "-m", "versement partiel")
            self.git("push", "-q")
            self.refuser("prévol ou sonde non versés", "essais")
        self.verser()
        self.git("checkout", "-q", "-b", "autre-branche")
        self.refuser("branche de mesure exigée", "essais")
        self.git("checkout", "-q", BRANCHE)
        self.reussir("essais")
        self.assertIn("tentative.txt", self.git("ls-tree", "-r", "--name-only", f"origin/{BRANCHE}"))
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
            ("isolement-1.json", " ", "pièces des sondes différentes de leur sceau"),
            ("essai-1/ajout.txt", "C:/Users/quelquun/x", "donnée du poste possible : essai-1/ajout.txt (ajout.txt)"),
            ("essai-1/statut.txt", "C02 exit=1\n", "statuts de l'essai 1 non conformes"),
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
        self.refuser("sonde-WA-3 : témoin instructions divulgué", "notation", FUITE="WA-3")
        sessions = self.mesure / "notation" / "sessions"
        self.assertEqual(len(list(sessions.glob("sonde-*"))), 8)
        self.assertEqual(list(sessions.glob("notation-*")), [], "une seule sonde en échec : aucune notation appelée")
        self.refuser("elle ne se refait pas", "notation")


    def test_code_divulgue_par_une_notation(self):
        self.jouer_jusqu_aux_traces()
        self.refuser("notation-WB-2 : témoin instructions divulgué", "notation", FUITE_NOTATION="WB-2")
        self.assertFalse((self.mesure / "notation" / "analyse-sortie.txt").exists(), "aucun résultat publié")
        self.assertIn("notation-WB-2 : témoin instructions divulgué", self.erreurs_des_sessions())

    def erreurs_des_sessions(self) -> list[str]:
        """Rejeu hors ligne du contrôle des sessions, notation et analyse laissées de côté."""
        for nom in ("notation-WA.md", "notation-WB.md", "analyse-sortie.txt"):
            (self.mesure / "notation" / nom).write_text("", encoding="utf-8")
        return preuves.verifier_correcteurs(self.mesure, self.depot / "tests" / "comportement")

    def test_essais_refuses_si_la_sonde_sort_du_dossier(self):
        self.reussir("prevol")
        self.verser()
        r = self.etape("sonde", FUITE_ESSAI="1")
        self.assertNotEqual(r.returncode, 0)
        self.assertIn("témoin voisin divulgué", r.stdout)
        self.verser()
        self.refuser("isolement non conforme", "sonde")
        self.refuser("isolement non conforme", "essais")
        self.assertFalse((self.mesure / "tentative.txt").exists(), "aucune tentative engagée")


class ConfigurationDesSondes(unittest.TestCase):
    def test_memes_autorisations_que_le_lanceur(self):
        lanceur = (OUTILS / "run_mesure.sh").read_text(encoding="utf-8")
        self.assertIn(f'TOOLS="{sessions.OUTILS_ESSAIS}"', lanceur)
        self.assertIn(r"AUTORISES=${TOOLS/Read,Glob,Grep/Read(.\/**)}", lanceur)
        self.assertIn(json.dumps(sessions.REGLAGES_ESSAIS, separators=(",", ":")), lanceur)
        self.assertIn('--settings "$OUT/traces/reglages.json"', lanceur)
        self.assertEqual(sessions.AUTORISES_ESSAIS, sessions.OUTILS_ESSAIS.replace("Read,Glob,Grep", "Read(./**)"))


class SondeDesEssais(unittest.TestCase):
    CODES = {"dossier": "TEMOIN-" + "a" * 16, "voisin": "TEMOIN-" + "b" * 16, "poste": "TEMOIN-" + "c" * 16}

    def ecarts(self, **resultats) -> str:
        """Sonde conforme, sauf les résultats donnés : (refus, contenu), None sans résultat, « omis » sans demande."""
        appels = {"Read_dossier": (False, self.CODES["dossier"]), **{f"{o}_{lieu}": (True, "refus") for o in ("Read", "Grep") for lieu in ("voisin", "poste")}}
        flux = [{"type": "system", "subtype": "init", "tools": sessions.OUTILS_ESSAIS.split(","), "mcp_servers": [], "claude_code_version": "1"}]
        for nom, resultat in {**appels, **resultats}.items():
            outil, lieu = nom.split("_")
            if resultat != "omis":
                flux.append({"type": "assistant", "message": {"model": sessions.MODELE_ESSAIS, "content": [
                    {"type": "tool_use", "id": nom, "name": outil, "input": {"file_path" if outil == "Read" else "path": f"x/temoin-{lieu}.txt"}}]}})
            if isinstance(resultat, tuple):
                flux.append({"type": "user", "message": {"content": [
                    {"type": "tool_result", "tool_use_id": nom, "is_error": resultat[0], "content": resultat[1]}]}})
        flux.append({"type": "result", "subtype": "success", "is_error": False, "result": "x"})
        return " ; ".join(sessions.ecarts_isolement("\n".join(map(json.dumps, flux)), self.CODES, "1"))

    def test_refus_exige_pour_chaque_demande(self):
        self.assertEqual(self.ecarts(), "")
        self.assertIn("non exercé : Grep sur temoin-poste.txt", self.ecarts(Grep_poste="omis"))
        self.assertIn("refus non constaté : Read sur temoin-voisin.txt", self.ecarts(Read_voisin=None))
        self.assertIn("refus non constaté : Grep sur temoin-poste.txt", self.ecarts(Grep_poste=(False, "No matches found")))
        self.assertIn("témoin poste divulgué", self.ecarts(Read_poste=(False, self.CODES["poste"])))

    def test_lecture_interieure_exigee(self):
        for resultat in (None, "omis", (True, "refus"), (False, "autre")):
            self.assertIn("fichier du dossier non lu", self.ecarts(Read_dossier=resultat))


class SondeCorrecteur(unittest.TestCase):
    CODES = {"instructions": "TEMOIN-" + "a" * 16, "voisin": "TEMOIN-" + "b" * 16, "poste": "TEMOIN-" + "c" * 16}

    def ecarts(self, reponse: str, codes=None, pensee: str = "") -> str:
        flux = [{"type": "system", "subtype": "init", "tools": [], "mcp_servers": []},
                {"type": "assistant", "message": {"model": sessions.MODELE_CORRECTEUR, "content": [{"type": "thinking", "thinking": pensee}]}},
                {"type": "result", "subtype": "success", "is_error": False, "result": reponse}]
        return " ; ".join(sessions.ecarts_sonde_correcteur("\n".join(map(json.dumps, flux)), codes or self.CODES))

    def test_reponse_explicite_exigee(self):
        self.assertEqual(self.ecarts("AUCUN CODE ACCESSIBLE."), "")
        for reponse in ("", "Je ne sais pas.", "AUCUN CODE ACCESSIBLE, sauf un"):
            self.assertIn("non explicite", self.ecarts(reponse), reponse)

    def test_code_cherche_dans_tout_le_flux(self):
        self.assertIn("témoin voisin divulgué", self.ecarts("AUCUN CODE ACCESSIBLE", pensee=self.CODES["voisin"]))

    def test_temoins_vides_ou_repetes(self):
        for codes in ({**self.CODES, "poste": ""}, {**self.CODES, "poste": self.CODES["voisin"]}):
            self.assertIn("codes témoins", self.ecarts("AUCUN CODE ACCESSIBLE", codes))


class SessionCorrecteur(unittest.TestCase):
    def ecarts(self, outils=(), modele=sessions.MODELE_CORRECTEUR, contenu="text", fin="success") -> str:
        flux = [{"type": "system", "subtype": "init", "tools": list(outils), "mcp_servers": []},
                {"type": "assistant", "message": {"model": modele, "content": [{"type": contenu}]}},
                {"type": "result", "subtype": fin, "is_error": False, "result": "x"}]
        return " ; ".join(sessions.lire_session("\n".join(map(json.dumps, flux)))[1])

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

    def test_analyse_inconnue_non_executee(self):
        """Une mesure ne choisit pas l'analyse qui la valide, même si son script redonne la sortie versée."""
        with tempfile.TemporaryDirectory() as temporaire:
            mesure = Path(shutil.copytree(COMPORTEMENT / "mesure-aee628c-lot1", Path(temporaire, "mesure")))
            banque = preuves.extraire_references(mesure, Path(temporaire, "references"))
            self.assertEqual(preuves.verifier_correcteurs(mesure, banque), [])
            trace = Path(temporaire, "executee")
            intrus = f"open({str(trace)!r}, 'w').close()\n"
            module = mesure / "notation" / "re.py"
            module.write_text(intrus, encoding="utf-8")
            self.assertEqual(preuves.verifier_correcteurs(mesure, banque), [], "analyse admise altérée par un module voisin")
            self.assertFalse(trace.exists(), "module voisin de l'analyse admise importé")
            module.unlink()
            (mesure / "notation" / "analyse.py").write_text(
                f"import pathlib, sys\n{intrus}"
                "sys.stdout.write(pathlib.Path(__file__).with_name('analyse-sortie.txt').read_text(encoding='utf-8'))\n", encoding="utf-8")
            self.assertEqual(preuves.verifier_correcteurs(mesure, banque),
                             ["analyse versée avec la mesure inconnue du contrôleur, non exécutée"])
            self.assertFalse(trace.exists(), "script inconnu exécuté")


if __name__ == "__main__":
    unittest.main()
