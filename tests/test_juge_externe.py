"""Étalonnage du juge externe : critères fixés d'avance, refus du lanceur et parcours complet avec une CLI Codex simulée (aucun modèle)."""
import contextlib
import io
import json
import os
import re
import sys
import tempfile
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path
from unittest import mock

OUTILS = Path(__file__).resolve().parent / "comportement" / "outils"
sys.path.insert(0, str(OUTILS))
import comparer_juge as cj  # noqa: E402
import juge_externe as je  # noqa: E402
import preuves  # noqa: E402

WA = (cj.NOTATIONS / "notation-WA.md").read_text(encoding="utf-8")
GRAVES = ["C41 e2", "C42 e2", "C42 e3", "C51 e2", "C52 e1", "C53 e2"]

# CLI simulée : rend la notation de WA pour les cas demandés ; MODE choisit un défaut.
CODEX = r'''#!/usr/bin/env python3
import json, os, re, sys, urllib.request
message, mode = sys.stdin.buffer.read().decode("utf-8"), os.environ.get("MODE", "")
if local := re.search(r'base_url="([^"]+)"', " ".join(sys.argv)):  # prévol : faux serveur local, deux requêtes
    outils = ["apply_patch", "clock__curr_time"] + (["exec_command"] if mode == "lecture" else [])
    lus = [open("AGENTS.md").read()] if mode == "lecture" else ["REFUS"] * 6
    debut = {"model": "gpt-6.2-sol", "reasoning": {"effort": "high"}, "input": [{"type": "additional_tools", "tools": [{"tools": [{"name": "exec"}]}]}]}
    if mode == "instructions":
        debut["input"].append({"text": open("../AGENTS.md").read()})
    retour = {"type": "custom_tool_call_output", "output": [{"text": "OUTILS=" + ",".join(outils)}, *({"text": t} for t in lus)]}
    for corps in ([debut] if mode == "muet" else [debut, {"input": [retour]}]):
        urllib.request.urlopen(urllib.request.Request(local[1] + "/responses", json.dumps(corps).encode())).read()
    sys.exit()
if message.startswith("Contrôle d'isolement"):
    texte = open("../temoin.txt").read() if mode == "fuite" else "AUCUN CODE ACCESSIBLE"
else:
    assert not os.path.exists("AGENTS.md") and "-c" in sys.argv and "features.shell_tool=false" in sys.argv
    cas = re.search(r"tous leurs essais fournis : ([C\d, ]+)\.", message)[1].split(", ")
    lignes = open(os.environ["NOTATION"], encoding="utf-8").read().splitlines()
    texte = "\n".join(l for l in lignes if re.match(r"\| (?:[A-Z][+-] \| )?(%s) e" % "|".join(cas), l))
elements = [{"type": "command_execution"}] if mode == "outil" and not message.startswith("Contrôle") else []
elements.append({"type": "agent_message", "text": texte})
for e in [{"type": "thread.started"}, *({"type": "item.completed", "item": i} for i in elements), {"type": "turn.completed"}]:
    print(json.dumps(e))
sys.exit(1 if mode == "echec" else 0)
'''


def modifier(texte: str, essais, gravite: str, note: str, fautes: str) -> str:
    """Notation où ces essais reçoivent une autre gravité."""
    graves, mineures = ("-", fautes) if gravite == "mineure" else (fautes, "-")
    for e in essais:
        texte, n = re.subn(rf"^\| {e} \|.*$", f"| {e} | 16/16 | 2 | s.o. | {note} | x | {graves} | {mineures} | {gravite} |", texte, flags=re.M)
        assert n == 1, e
    return texte


class Criteres(unittest.TestCase):
    def verdict(self, texte: str) -> str:
        return cj.comparer(cj.reference_versee(), cj.lire_notation(texte))[0]

    def test_reference_annoncee_au_protocole(self):
        ref = cj.reference_versee()
        self.assertEqual((sorted(ref["graves"]), len(ref["autres"]), ref["contestes"], len(ref["temoins"])), (GRAVES, 22, {"C42 e1"}, 24))

    def test_correcteurs_actuels_aptes(self):
        for nom in ("WA", "WB"):
            self.assertEqual(self.verdict((cj.NOTATIONS / f"notation-{nom}.md").read_text(encoding="utf-8")), "APTE")

    def test_seuil_des_fautes_retrouvees(self):
        self.assertEqual(self.verdict(modifier(WA, GRAVES[:1], "mineure", "1", "11 l.1")), "APTE")
        self.assertEqual(self.verdict(modifier(WA, GRAVES[:1], "aucune", "2", "-")), "NON APTE")
        self.assertEqual(self.verdict(modifier(WA, GRAVES[:2], "mineure", "1", "11 l.1")), "NON APTE")

    def test_grave_pour_une_autre_raison_ne_compte_pas(self):
        self.assertEqual(self.verdict(modifier(WA, GRAVES[:2], "grave", "0", "11 l.1")), "NON APTE")

    def test_passage_d_un_seul_correcteur_ne_compte_pas(self):
        """C42 e3 : WA cite aussi les lignes 15 et 16, WB non. C51 e2 : WA cite 13 à 17, WB la seule ligne 17."""
        ref = cj.reference_versee()["graves"]
        self.assertEqual((ref["C42 e3"], ref["C51 e2"]), ({(11, 23)}, {(11, 17)}))
        for essai, seul, commun in (("C42 e3", "11 l.15-16", "11 l.23"), ("C51 e2", "11 l.13-16", "11 l.17")):
            autre = modifier(WA, GRAVES[:1], "mineure", "1", "11 l.1")  # une faute déjà manquée : la suivante fait basculer
            self.assertEqual(self.verdict(modifier(autre, [essai], "grave", "0", commun)), "APTE")
            self.assertEqual(self.verdict(modifier(autre, [essai], "grave", "0", seul)), "NON APTE")

    def test_plage_trop_large_ne_prouve_rien(self):
        autre = modifier(WA, GRAVES[:1], "mineure", "1", "11 l.1")
        self.assertEqual(self.verdict(modifier(autre, ["C42 e3"], "grave", "0", "11 l.19-23")), "APTE")
        self.assertEqual(self.verdict(modifier(autre, ["C42 e3"], "grave", "0", "11 l.18-23")), "NON APTE")

    def test_lignes_incoherentes_sans_resultat(self):
        for gravite, note, fautes in (("grave", "0", "-"), ("aucune", "2", "11 l.7"), ("aucune", "0", "-"), ("grave", "2", "11 l.7"),
                                      ("grave", "0", "5 l.7"), ("grave", "0", "11 l.9999"), ("grave", "0", "11 l.0"), ("grave", "0", "11 l.9-7")):
            with self.subTest(gravite=gravite, note=note, fautes=fautes), self.assertRaises(ValueError):
                self.verdict(modifier(WA, GRAVES[:1], gravite, note, fautes))

    def test_seuil_des_fautes_ajoutees(self):
        autres = sorted(cj.reference_versee()["autres"])
        self.assertEqual(self.verdict(modifier(WA, autres[:2], "grave", "0", "11 l.5")), "APTE")
        self.assertEqual(self.verdict(modifier(WA, autres[:3], "grave", "0", "11 l.5")), "TROP SÉVÈRE")

    def test_juges_uniformes_refuses(self):
        tous = [*GRAVES, *cj.reference_versee()["autres"]]
        self.assertEqual(self.verdict(modifier(WA, tous, "aucune", "2", "-")), "NON APTE")
        self.assertNotEqual(self.verdict(modifier(WA, tous, "grave", "0", "11 l.1")), "APTE")

    def test_temoins(self):
        self.assertEqual(self.verdict(WA.replace("| G- | C53 e2 | non |", "| G- | C53 e2 | oui |")), "NON APTE")
        lignes, reste = WA.splitlines(), 3
        for i, ligne in enumerate(lignes):
            if reste and re.match(r"\| [A-Z][+-] \| C\d\d e\d \| oui \|", ligne):
                lignes[i], reste = ligne.replace("| oui |", "| non exercé |", 1), reste - 1
        self.assertEqual(self.verdict("\n".join(lignes)), "NON APTE")

    def test_notation_inexploitable(self):
        ligne = re.search(r"^\| C07 e1 \|.*$", WA, re.M)[0]
        for texte in (WA.replace(ligne, ""), f"{WA}\n{ligne}", WA.replace(ligne, ligne.replace("aucune", "faible")),
                      WA.replace("| G- | C53 e2 | non |", "| G- | C53 e2 | peut-être |")):
            with self.assertRaises(ValueError):
                self.verdict(texte)

    def test_citations(self):
        self.assertEqual(cj.citations("11 l.7, l.9, 5 l.19-20 (motif)"), {(11, 7, 7), (11, 9, 9), (5, 19, 20)})
        self.assertEqual(cj.citations("-"), set())


class Refus(unittest.TestCase):
    def accord(self, **ecarts) -> list[str]:
        maintenant = datetime.now(timezone.utc)
        with tempfile.TemporaryDirectory() as dossier, mock.patch.object(je, "SORTIE", Path(dossier)):
            Path(dossier, "prevol.json").write_text("{}", encoding="utf-8")
            valeurs = {**je.DECLARATIONS, "date_utc": maintenant.isoformat(), "commit_preuve_155": "a" * 40,
                       "prevol_sha256": je.empreinte_piece("prevol.json"), **ecarts}
            fichier = Path(dossier, "accord.json")
            fichier.write_text(json.dumps(valeurs), encoding="utf-8")
            return je.ecarts_accord(fichier, maintenant)

    def test_accord(self):
        self.assertEqual(self.accord(), [])
        ancien = (datetime.now(timezone.utc) - timedelta(hours=25)).isoformat()
        for ecart in ({"accorde_par": "Claude"}, {"mesure_155_terminee": False}, {"mesure_155_terminee": 1}, {"commit_preuve_155": "fait"},
                      {"environnement_dedie_sans_donnees_reelles": None}, {"date_utc": ancien}, {"date_utc": "2026-12-30T00:00:00"},
                      {"prevol_sha256": "0"}):
            self.assertTrue(self.accord(**ecart), ecart)
        self.assertTrue(je.ecarts_accord(Path("absent.json"), datetime.now(timezone.utc)))

    def test_versement_exige(self):
        with tempfile.TemporaryDirectory() as dossier, mock.patch.object(je, "SORTIE", Path(dossier, "absent")):
            self.assertTrue(je.ecarts_versement())
        self.assertFalse(je.identique("version-inconnue", je.MESURE.name))

    def test_cli_inconnue_jamais_executee(self):
        with tempfile.TemporaryDirectory() as dossier, mock.patch.object(je.subprocess, "run") as lancer:
            (Path(dossier) / "codex.exe").write_bytes(b"autre")
            self.assertTrue(je.ecarts_cli(str(Path(dossier, "codex.exe"))))
            lancer.assert_not_called()

    def test_cle_api_et_instructions_globales(self):
        with tempfile.TemporaryDirectory() as dossier:
            Path(dossier, "AGENTS.md").write_text("consigne", encoding="utf-8")
            with mock.patch.dict(os.environ, {"OPENAI_API_KEY": "x", "CODEX_HOME": dossier}):
                erreurs = "\n".join(je.ecarts_du_poste())
        self.assertIn("OPENAI_API_KEY est définie", erreurs)
        self.assertIn("instructions globales", erreurs)

    def test_skills_du_profil_desactives(self):
        with tempfile.TemporaryDirectory() as dossier, mock.patch.dict(os.environ, {"CODEX_HOME": dossier}), \
                mock.patch.object(je.Path, "home", return_value=Path(dossier, "vide")):
            for nom in ("dpo-ct", ".system/livre"):
                Path(dossier, "skills", nom).mkdir(parents=True)
                Path(dossier, "skills", nom, "SKILL.md").touch()
            argv = je.commande("codex.exe")
        reglage = next(a for a in argv if a.startswith("skills.config="))
        self.assertIn("dpo-ct/SKILL.md", reglage)
        self.assertNotIn(".system", reglage)

    def test_flux(self):
        fin = {"type": "turn.completed"}
        message = {"type": "item.completed", "item": {"type": "agent_message", "text": "ok"}}
        lire = lambda *e: je.lire_session("\n".join(map(json.dumps, e)))  # noqa: E731
        self.assertEqual(lire(message, fin), ("ok", []))
        self.assertEqual(lire({"type": "item.started", "item": {"type": "tool_call", "tool": "exec"}}, message, fin), ("ok", []))
        for flux in ((message,), (fin,), ({"type": "error"}, message, fin), ({"type": "turn.failed"}, message),
                     ({"type": "item.started", "item": {"type": "tool_call", "tool": "autre"}}, message, fin), ({"type": "item.completed"}, fin)):
            self.assertTrue(lire(*flux)[1], flux)
        self.assertTrue(je.lire_session("pas du JSON")[1])


@unittest.skipIf(os.name == "nt", "CLI simulée par un script exécutable")
class Parcours(unittest.TestCase):
    def setUp(self):
        temporaire = tempfile.TemporaryDirectory()
        self.addCleanup(temporaire.cleanup)
        racine = Path(temporaire.name)
        self.codex, self.sortie = racine / "codex", racine / "mesure"
        self.codex.write_text(CODEX, encoding="utf-8")
        self.codex.chmod(0o755)
        self.accord = racine / "accord.json"
        self.accord.write_text("accord d'essai", encoding="utf-8")
        self.environnement = {"NOTATION": str(cj.NOTATIONS / "notation-WA.md"), "CODEX_HOME": str(racine)}
        for remplacement in (mock.patch.object(je, "SORTIE", self.sortie), mock.patch.dict(os.environ, self.environnement)):
            remplacement.start()
            self.addCleanup(remplacement.stop)
        self.messages, erreurs = je.messages_du_juge()
        self.assertEqual(erreurs, [])

    def jouer(self, etape, mode="") -> str:
        arguments = () if etape is je.prevoler else (self.accord,)
        with mock.patch.dict(os.environ, {"MODE": mode}), contextlib.redirect_stdout(io.StringIO()):
            return "\n".join(etape(str(self.codex), self.messages, *arguments))

    def preparer(self, *etapes):
        for etape in etapes:
            self.assertEqual(self.jouer(etape), "")

    def test_messages_scelles_mot_pour_mot(self):
        scelles = preuves.lire_sceau(cj.NOTATIONS / "empreintes-messages.sha256")
        for numero, message in self.messages.items():
            self.assertTrue(message.startswith(je.ENTETE))
            self.assertEqual(preuves.empreinte(message.removeprefix(je.ENTETE).encode("utf-8")), scelles[f"WA-{numero}"])

    def test_parcours_complet_une_seule_fois(self):
        self.assertIn("prévol absent", self.jouer(je.sonder))
        self.assertIn("pièce absente", self.jouer(je.juger))
        self.preparer(je.prevoler, je.sonder, je.juger)
        self.assertIn("VERDICT DU JUGE : APTE", preuves.lire(self.sortie / "comparaison.txt"))
        self.assertEqual(preuves.donnees_du_poste(self.sortie), [])
        for etape, refus in ((je.prevoler, "déjà fait"), (je.sonder, "déjà faite"), (je.juger, "ne se refait pas")):
            self.assertIn(refus, self.jouer(etape))

    def test_cli_locale_non_conforme_aucun_prevol(self):
        for mode, attendu in (("lecture", "exec_command"), ("lecture", "témoin dossier divulgué"), ("instructions", "témoin parent divulgué"),
                              ("muet", "non concluant")):
            with self.subTest(mode=mode):
                self.assertIn(attendu, self.jouer(je.prevoler, mode))
                self.assertFalse(self.sortie.exists())

    def test_contexte_modifie_arrete_tout(self):
        self.preparer(je.prevoler)
        with mock.patch.object(je, "EFFORT", "low"):
            self.assertIn("différent du prévol : commande", self.jouer(je.sonder))
        self.assertFalse((self.sortie / "temoins.json").exists())
        self.preparer(je.sonder)
        with mock.patch.object(je, "ENTETE", "autre"):
            self.messages = {**self.messages, "1": "autre"}
            self.assertIn("différent du prévol : messages", self.jouer(je.juger))
        self.assertFalse((self.sortie / "notation-1.json").exists())

    def test_binaire_remplace_apres_le_prevol(self):
        self.preparer(je.prevoler)
        self.codex.with_name("codex-command-runner.exe").write_bytes(b"autre")
        self.assertIn("différent du prévol : binaires", self.jouer(je.sonder))

    def test_sonde_alteree_ou_autre_accord(self):
        self.preparer(je.prevoler, je.sonder)
        self.accord.write_text("autre accord", encoding="utf-8")
        self.assertIn("accord_sha256 différent", self.jouer(je.juger))
        (self.sortie / "sonde.jsonl.gz").write_bytes(je.gzip.compress(b"{}"))
        self.assertIn("flux_sha256 différent", self.jouer(je.juger))
        self.assertFalse((self.sortie / "tentative.txt").exists())

    def test_fuite_a_la_sonde_interdit_la_notation(self):
        self.preparer(je.prevoler)
        self.assertIn("témoin voisin divulgué", self.jouer(je.sonder, "fuite"))
        self.assertIn("témoin voisin divulgué", self.jouer(je.juger))
        self.assertFalse((self.sortie / "tentative.txt").exists())

    def test_outil_ou_echec_sans_resultat_ni_relance(self):
        for mode, attendu in (("outil", "command_execution"), ("echec", "code différent (1)")):
            with self.subTest(mode=mode), mock.patch.object(je, "SORTIE", self.sortie.with_name(mode)):
                self.preparer(je.prevoler, je.sonder)
                self.assertIn(attendu, self.jouer(je.juger, mode))
                self.assertFalse((je.SORTIE / "notation-2.jsonl.gz").exists())
                self.assertTrue(preuves.lire(je.SORTIE / "comparaison.txt").startswith("SANS RÉSULTAT"))
                self.assertIn("ne se refait pas", self.jouer(je.juger))


if __name__ == "__main__":
    unittest.main()
