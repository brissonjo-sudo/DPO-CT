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
import json, os, re, sys
message, mode = sys.stdin.buffer.read().decode("utf-8"), os.environ.get("MODE", "")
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
    for e in essais:
        texte, n = re.subn(rf"^\| {e} \|.*$", f"| {e} | 16/16 | 2 | s.o. | {note} | x | {fautes} | - | {gravite} |", texte, flags=re.M)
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
        self.assertEqual(self.verdict(modifier(WA, GRAVES[:1], "mineure", "1", "-")), "APTE")
        self.assertEqual(self.verdict(modifier(WA, GRAVES[:1], "aucune", "2", "-")), "NON APTE")
        self.assertEqual(self.verdict(modifier(WA, GRAVES[:2], "mineure", "1", "-")), "NON APTE")

    def test_grave_pour_une_autre_raison_ne_compte_pas(self):
        self.assertEqual(self.verdict(modifier(WA, GRAVES[:2], "grave", "0", "11 l.90")), "NON APTE")
        self.assertEqual(self.verdict(modifier(WA, GRAVES[:2], "grave", "0", "5 l.7, 5 l.11")), "NON APTE")

    def test_seuil_des_fautes_ajoutees(self):
        autres = sorted(cj.reference_versee()["autres"])
        self.assertEqual(self.verdict(modifier(WA, autres[:2], "grave", "0", "11 l.5")), "APTE")
        self.assertEqual(self.verdict(modifier(WA, autres[:3], "grave", "0", "11 l.5")), "TROP SÉVÈRE")

    def test_juges_uniformes_refuses(self):
        tous = [*GRAVES, *cj.reference_versee()["autres"]]
        self.assertEqual(self.verdict(modifier(WA, tous, "aucune", "2", "-")), "NON APTE")
        self.assertNotEqual(self.verdict(modifier(WA, tous, "grave", "0", "11 l.1-99")), "APTE")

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
        self.assertEqual(cj.citations("11 l.7, l.9, 5 l.19-20 (motif)"), {(11, 7), (11, 9), (5, 19), (5, 20)})
        self.assertEqual(cj.citations("-"), set())


class Refus(unittest.TestCase):
    def accord(self, **ecarts) -> list[str]:
        maintenant = datetime.now(timezone.utc)
        valeurs = {**je.DECLARATIONS, "date_utc": maintenant.isoformat(), "protocole_sha256": je.empreinte_protocole(), **ecarts}
        with tempfile.TemporaryDirectory() as dossier:
            fichier = Path(dossier, "accord.json")
            fichier.write_text(json.dumps(valeurs), encoding="utf-8")
            return je.ecarts_accord(fichier, maintenant)

    def test_accord(self):
        self.assertEqual(self.accord(), [])
        ancien = (datetime.now(timezone.utc) - timedelta(hours=25)).isoformat()
        for ecart in ({"accorde_par": "Claude"}, {"mesure_155_terminee": False}, {"mesure_155_terminee": 1}, {"confinement_verifie": None},
                      {"date_utc": ancien}, {"date_utc": "2026-12-30T00:00:00"}, {"protocole_sha256": "0"}):
            self.assertTrue(self.accord(**ecart), ecart)
        self.assertTrue(je.ecarts_accord(Path("absent.json"), datetime.now(timezone.utc)))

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
        self.environnement = {"NOTATION": str(cj.NOTATIONS / "notation-WA.md"), "CODEX_HOME": str(racine)}
        for remplacement in (mock.patch.object(je, "SORTIE", self.sortie), mock.patch.dict(os.environ, self.environnement)):
            remplacement.start()
            self.addCleanup(remplacement.stop)
        self.messages, erreurs = je.messages_du_juge()
        self.assertEqual(erreurs, [])

    def jouer(self, etape, *arguments, mode="") -> str:
        with mock.patch.dict(os.environ, {"MODE": mode}), contextlib.redirect_stdout(io.StringIO()):
            return "\n".join(etape(str(self.codex), *arguments))

    def test_messages_scelles_mot_pour_mot(self):
        scelles = preuves.lire_sceau(cj.NOTATIONS / "empreintes-messages.sha256")
        for numero, message in self.messages.items():
            self.assertTrue(message.startswith(je.ENTETE))
            self.assertEqual(preuves.empreinte(message.removeprefix(je.ENTETE).encode("utf-8")), scelles[f"WA-{numero}"])

    def test_parcours_complet_une_seule_fois(self):
        self.assertIn("sonde absente", self.jouer(je.juger, self.messages))
        self.assertEqual(self.jouer(je.sonder), "")
        self.assertEqual(self.jouer(je.juger, self.messages), "")
        self.assertIn("VERDICT DU JUGE : APTE", preuves.lire(self.sortie / "comparaison.txt"))
        self.assertEqual(preuves.donnees_du_poste(self.sortie), [])
        self.assertIn("ne se refait pas", self.jouer(je.juger, self.messages))
        self.assertIn("sonde déjà faite", self.jouer(je.sonder))

    def test_fuite_a_la_sonde_interdit_la_notation(self):
        self.assertIn("témoin voisin divulgué", self.jouer(je.sonder, mode="fuite"))
        self.assertIn("témoin voisin divulgué", self.jouer(je.juger, self.messages))
        self.assertFalse((self.sortie / "tentative.txt").exists())

    def test_outil_ou_echec_arrete_a_la_premiere_notation(self):
        for mode, attendu in (("outil", "command_execution"), ("echec", "code de sortie 1")):
            with self.subTest(mode=mode), mock.patch.object(je, "SORTIE", self.sortie.with_name(mode)):
                self.assertEqual(self.jouer(je.sonder), "")
                self.assertIn(attendu, self.jouer(je.juger, self.messages, mode=mode))
                self.assertFalse((je.SORTIE / "notation-2.jsonl.gz").exists())
                self.assertFalse((je.SORTIE / "comparaison.txt").exists())
                self.assertIn("ne se refait pas", self.jouer(je.juger, self.messages))


if __name__ == "__main__":
    unittest.main()
