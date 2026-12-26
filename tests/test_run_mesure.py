"""Tests du lanceur de mesure : contrôle du lot avec une session `claude` simulée."""

from __future__ import annotations

import os
import shutil
import stat
import subprocess
import tempfile
import unittest
import unittest.mock
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
SCRIPT = REPO / "tests" / "comportement" / "outils" / "run_mesure.sh"

CLAUDE_STUB = """#!/usr/bin/env bash
if [ "${1:-}" = "--version" ]; then echo "0.0.0 (simulé)"; exit 0; fi
if [ -n "${CLAUDE_LOG:-}" ]; then echo "appel" >> "$CLAUDE_LOG"; fi
echo '{"type":"system","subtype":"init","tools":[],"mcp_servers":[],"claude_code_version":"0.0.0"}'
echo '{"type":"assistant","message":{"model":"'"${MODELE_SERVI-claude-sonnet-5-5}"'"}}'
echo '{"type":"assistant","parent_tool_use_id":"t1","message":{"model":"modele-d-outil"}}'
echo '{"type":"result","subtype":"success","is_error":false,"num_turns":1,"result":"Réponse simulée."}'
"""

TAR_STUB = """#!/usr/bin/env bash
# Échoue seulement pour la création de l'archive runs.tar.gz.
for arg in "$@"; do
  case "$arg" in -czf) echo "archivage simulé en échec" >&2; exit 1;; esac
done
exec "{real}" "$@"
"""


def executable(path: Path, text: str) -> None:
    path.write_text(text, encoding="utf-8")
    path.chmod(path.stat().st_mode | stat.S_IXUSR | stat.S_IXGRP | stat.S_IXOTH)


@unittest.skipIf(
    os.name == "nt" or not shutil.which("bash") or not shutil.which("git") or not shutil.which("tar"),
    "bash, git et tar requis",
)
class RunMesureTests(unittest.TestCase):
    """Chaque test lance un lot de deux cas avec une session simulée."""

    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.tmp = Path(self._tmp.name)
        self.bin = self.tmp / "bin"
        self.bin.mkdir()
        executable(self.bin / "claude", CLAUDE_STUB)
        self.sha = subprocess.run(
            ["git", "-C", str(REPO), "rev-parse", "HEAD"], capture_output=True, text=True, check=True
        ).stdout.strip()

    def tearDown(self) -> None:
        self._tmp.cleanup()

    def lancer(self, arguments: list[str], env: dict[str, str], prevol: bool = True) -> subprocess.CompletedProcess[str]:
        """Séquence réelle : prévol, puis exécution avec le manifeste obtenu. Un prévol refusé est rendu tel quel."""
        def executer(args: list[str], environnement: dict[str, str]) -> subprocess.CompletedProcess[str]:
            return subprocess.run(["bash", str(SCRIPT), *args], capture_output=True, text=True, env=environnement, timeout=300)

        if prevol and "PREVOL" not in env and "MANIFESTE_ATTENDU" not in env:
            dossier = Path(tempfile.mkdtemp(dir=self.tmp)) / "prevol"
            essai = executer([arguments[0], str(dossier), *arguments[2:]], dict(env, PREVOL="1"))
            if essai.returncode != 0:
                return essai
            env = dict(env, MANIFESTE_ATTENDU=str(dossier / "traces" / "manifeste.txt"))
        return executer(arguments, env)

    def run_lot(self, out: Path) -> subprocess.CompletedProcess[str]:
        env = dict(os.environ, PATH=f"{self.bin}{os.pathsep}{os.environ['PATH']}", CAS="C01 C13")
        return self.lancer([self.sha, str(out), str(REPO)], env)

    def test_lot_complet(self) -> None:
        out = self.tmp / "essai"
        result = self.run_lot(out)
        self.assertEqual(result.returncode, 0, result.stderr)
        statut = (out / "statut.txt").read_text(encoding="utf-8")
        self.assertIn("LOT COMPLET", statut)
        self.assertTrue((out / "runs.tar.gz").is_file())

    def test_modele_servi_absent_ou_different_refuse(self) -> None:
        for servi in ("claude-autre-1", ""):
            with self.subTest(servi=servi), unittest.mock.patch.dict(os.environ, {"MODELE_SERVI": servi}):
                out = self.tmp / f"essai-{servi or 'absent'}"
                result = self.run_lot(out)
                self.assertEqual(result.returncode, 1)
                self.assertIn("modèle servi", result.stderr)
                self.assertNotIn("LOT COMPLET", (out / "statut.txt").read_text(encoding="utf-8"))

    def test_prevol_puis_ecart_refuse_avant_appel(self) -> None:
        """PREVOL n'appelle pas le modèle ; un manifeste attendu différent refuse le lot avant tout appel."""
        journal = self.tmp / "appels.log"
        with unittest.mock.patch.dict(os.environ, {"CLAUDE_LOG": str(journal), "PREVOL": "1"}):
            self.assertEqual(self.run_lot(self.tmp / "prevol").returncode, 0)
        self.assertFalse(journal.exists())
        attendu = self.tmp / "prevol" / "traces" / "manifeste.txt"
        texte = attendu.read_text(encoding="utf-8")
        for nom in ("skill/SKILL.md", "banque/cas.json", "banque/grille.md", "lanceur execute", "[modifiee]", "claude-code: 0.0.0"):
            self.assertIn(nom, texte)
        with unittest.mock.patch.dict(os.environ, {"MANIFESTE_ATTENDU": str(attendu)}):
            self.assertEqual(self.run_lot(self.tmp / "conforme").returncode, 0)
        attendu.write_text(texte.replace("  skill/SKILL.md", "0  skill/SKILL.md"), encoding="utf-8")
        journal.unlink(missing_ok=True)
        with unittest.mock.patch.dict(os.environ, {"CLAUDE_LOG": str(journal), "MANIFESTE_ATTENDU": str(attendu)}):
            result = self.run_lot(self.tmp / "ecart")
        self.assertEqual(result.returncode, 1)
        self.assertIn("écart avec le manifeste", result.stderr)
        self.assertFalse(journal.exists())

    def environnement(self, **ajouts: str) -> dict[str, str]:
        return dict(os.environ, PATH=f"{self.bin}{os.pathsep}{os.environ['PATH']}", CAS="C01", **ajouts)

    def test_manifeste_absent_vide_ou_illisible_refuse_avant_appel(self) -> None:
        journal = self.tmp / "appels.log"
        vide = self.tmp / "vide.txt"
        vide.write_text("\n", encoding="utf-8")
        binaire = self.tmp / "binaire.txt"
        binaire.write_bytes(b"\xff\xfe\x00")
        for nom, attendu, message in (
            ("sans", None, "MANIFESTE_ATTENDU absent"),
            ("inexistant", self.tmp / "rien.txt", "illisible"),
            ("dossier", self.tmp, "illisible"),
            ("binaire", binaire, "illisible"),
            ("vide", vide, "vide"),
        ):
            with self.subTest(nom):
                ajouts = {"CLAUDE_LOG": str(journal)} | ({"MANIFESTE_ATTENDU": str(attendu)} if attendu else {})
                result = self.lancer([self.sha, str(self.tmp / f"essai-{nom}"), str(REPO)], self.environnement(**ajouts), prevol=False)
                self.assertEqual(result.returncode, 1)
                self.assertIn(message, result.stderr)
                self.assertFalse(journal.exists())

    def test_reference_mouvante_refusee(self) -> None:
        for ref, env in (("HEAD", {}), (self.sha[:12], {}), (self.sha, {"SKILL_SHA": "HEAD"})):
            with self.subTest(ref=ref, env=env):
                out = Path(tempfile.mkdtemp(dir=self.tmp)) / "essai"
                result = self.lancer([ref, str(out), str(REPO)], self.environnement(**env))
                self.assertEqual(result.returncode, 1)
                self.assertIn("empreinte complète exigée", result.stderr)

    def test_copie_modifiee_pendant_la_session_refuse(self) -> None:
        executable(self.bin / "claude", CLAUDE_STUB + 'echo "ajout" >> skill/SKILL.md\n')
        out = self.tmp / "essai"
        result = self.lancer([self.sha, str(out), str(REPO)], self.environnement())
        self.assertEqual(result.returncode, 1)
        self.assertIn("copie modifiée pendant la session", result.stderr)
        self.assertIn("skill/SKILL.md", result.stderr)

    def test_copie_differente_refusee_avant_appel(self) -> None:
        """L'archive du prévol est bonne, la copie remise à la session ne l'est pas : aucun appel."""
        reel = shutil.which("tar")
        executable(
            self.bin / "tar",
            f'#!/usr/bin/env bash\n"{reel}" "$@" || exit 1\n'
            'case "${!#}" in */runs/*/skill) echo "autre" >> "${!#}/SKILL.md";; esac\n',
        )
        journal = self.tmp / "appels.log"
        result = self.lancer([self.sha, str(self.tmp / "essai"), str(REPO)], self.environnement(CLAUDE_LOG=str(journal)))
        self.assertEqual(result.returncode, 1)
        self.assertIn("copie différente du manifeste", result.stderr)
        self.assertFalse(journal.exists())

    def test_flux_mal_forme_refuse(self) -> None:
        executable(self.bin / "claude", CLAUDE_STUB + "echo '{\"type\":\"assistant\", tronqué'\n")
        out = self.tmp / "essai"
        result = self.lancer([self.sha, str(out), str(REPO)], self.environnement())
        self.assertEqual(result.returncode, 1)
        self.assertIn("flux non interprétable", result.stderr)

    def test_dossier_deja_rempli_refuse(self) -> None:
        out = self.tmp / "essai"
        out.mkdir()
        (out / "statut.txt").write_text("C01 exit=0\nC13 exit=0\n", encoding="utf-8")
        result = self.run_lot(out)
        self.assertEqual(result.returncode, 2)
        self.assertIn("non vide", result.stderr)
        self.assertFalse((out / "traces").exists())

    def test_archivage_en_echec_refuse(self) -> None:
        executable(self.bin / "tar", TAR_STUB.replace("{real}", shutil.which("tar") or "tar"))
        out = self.tmp / "essai"
        result = self.run_lot(out)
        self.assertEqual(result.returncode, 1)
        statut = (out / "statut.txt").read_text(encoding="utf-8")
        self.assertIn("LOT REFUSÉ", statut)
        self.assertNotIn("LOT COMPLET", statut)

    def depot_figee(self, contenu: str | None, etat: str = "intacte") -> tuple[Path, str]:
        """Dépôt temporaire dont la banque n'a qu'un cas `figee` ; contenu None : source absente du commit."""
        depot = self.tmp / "depot"
        depot.mkdir()
        for name in ("SKILL.md", "references", "assets"):
            if (REPO / name).is_dir():
                shutil.copytree(REPO / name, depot / name)
            else:
                shutil.copy2(REPO / name, depot / name)
        banque = depot / "tests" / "comportement"
        (banque / "sources").mkdir(parents=True)
        fichier = "tests/comportement/sources/C99-trace.txt"
        (banque / "cas.json").write_text(
            '{"cas": [{"id": "C99", "sources": "figee", "source_fichier": "%s", "prompt": "Cas fictif."}]}\n' % fichier,
            encoding="utf-8",
        )
        if contenu is not None:
            (depot / fichier).write_text(contenu, encoding="utf-8")
        (banque / "sources" / "etats.json").write_text(
            '{"sources": {"C99-trace.txt": {"etat": "%s"}}}\n' % etat, encoding="utf-8"
        )
        git = ["git", "-C", str(depot), "-c", "user.name=test", "-c", "user.email=test@example.invalid"]
        subprocess.run(git[:3] + ["init", "-q"], check=True)
        subprocess.run(git + ["add", "-A"], check=True)
        subprocess.run(git + ["commit", "-q", "-m", "banque"], check=True)
        sha = subprocess.run(git[:3] + ["rev-parse", "HEAD"], capture_output=True, text=True, check=True).stdout.strip()
        return depot, sha

    def test_site_de_la_restitution_figee(self) -> None:
        """source_site nomme le site d'où vient la restitution ; www.cnil.fr sans ce champ."""
        depot, sha = self.depot_figee("trace fictive\n")
        cas = depot / "tests" / "comportement" / "cas.json"
        texte = cas.read_text(encoding="utf-8")
        cas.write_text(texte.replace('"prompt"', '"source_site": "www.legifrance.gouv.fr", "prompt"'), encoding="utf-8")
        git = ["git", "-C", str(depot), "-c", "user.name=test", "-c", "user.email=test@example.invalid"]
        subprocess.run(git + ["commit", "-q", "-am", "site"], check=True)
        avec = subprocess.run(git[:3] + ["rev-parse", "HEAD"], capture_output=True, text=True, check=True).stdout.strip()
        env = dict(os.environ, PATH=f"{self.bin}{os.pathsep}{os.environ['PATH']}", CAS="C99")
        for commit, site in ((sha, "www.cnil.fr"), (avec, "www.legifrance.gouv.fr")):
            out = self.tmp / f"site-{commit[:7]}"
            result = self.lancer([commit, str(out), str(depot)], env)
            self.assertEqual(result.returncode, 0, result.stderr)
            prompt = (out / "traces" / "C99-prompt.txt").read_text(encoding="utf-8")
            self.assertIn(f"résultats WebFetch ({site}) d'une session", prompt)
            self.assertIn("tels que l'outil les a rendus", prompt)

    def test_source_modifiee_non_presentee_comme_intacte(self) -> None:
        depot, sha = self.depot_figee("trace fictive\n", etat="modifiee")
        out = self.tmp / "essai"
        result, _ = self.lancer_depot(depot, sha, out)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertNotIn("tels que l'outil", (out / "traces" / "C99-prompt.txt").read_text(encoding="utf-8"))
        self.assertIn("C99-trace.txt  [modifiee]", (out / "traces" / "manifeste.txt").read_text(encoding="utf-8"))

    def test_source_sans_etat_refusee_avant_appel(self) -> None:
        depot, sha = self.depot_figee("trace fictive\n", etat="")
        out = self.tmp / "essai"
        result, journal = self.lancer_depot(depot, sha, out)
        self.assert_aucun_lancement(result, journal, out)
        self.assertIn("non déclaré", result.stderr)

    def test_skill_d_un_autre_commit(self) -> None:
        """SKILL_SHA : le skill vient de son commit, la banque du SHA mesuré."""
        depot, ancien = self.depot_figee("trace fictive\n")
        git = ["git", "-C", str(depot), "-c", "user.name=test", "-c", "user.email=test@example.invalid"]
        ancien_skill = (depot / "SKILL.md").read_text(encoding="utf-8")
        (depot / "SKILL.md").write_text(ancien_skill + "\nversion suivante\n", encoding="utf-8")
        subprocess.run(git + ["commit", "-q", "-am", "suite"], check=True)
        sha = subprocess.run(git[:3] + ["rev-parse", "HEAD"], capture_output=True, text=True, check=True).stdout.strip()
        base = dict(os.environ, PATH=f"{self.bin}{os.pathsep}{os.environ['PATH']}", CAS="C99")
        attendus = {ancien: ancien_skill, "": ancien_skill + "\nversion suivante\n"}
        for skill_sha, contenu in attendus.items():
            out = self.tmp / f"essai-{skill_sha[:7] or 'defaut'}"
            result = self.lancer([sha, str(out), str(depot)], dict(base, SKILL_SHA=skill_sha))
            self.assertEqual(result.returncode, 0, result.stderr)
            copie = out / "runs" / "C99" / "skill" / "SKILL.md"
            self.assertEqual(copie.read_text(encoding="utf-8"), contenu)
            self.assertIn(f"sha du skill: {skill_sha or sha}", (out / "plateforme.txt").read_text(encoding="utf-8"))

    def test_skill_absent_refuse_avant_appel(self) -> None:
        journal = self.tmp / "appels.log"
        out = self.tmp / "essai"
        env = dict(
            os.environ, PATH=f"{self.bin}{os.pathsep}{os.environ['PATH']}",
            CAS="C01", CLAUDE_LOG=str(journal), SKILL_SHA="0" * 40,
        )
        result = self.lancer([self.sha, str(out), str(REPO)], env)
        self.assertEqual(result.returncode, 1)
        self.assertIn("absent au SHA", result.stderr)
        self.assertFalse(journal.exists())

    def plugin_factice(self) -> Path:
        plugin = self.tmp / "plugin-installe"
        (plugin / ".claude-plugin").mkdir(parents=True)
        (plugin / ".claude-plugin" / "plugin.json").write_text('{"name": "essai", "version": "9.9.9"}', encoding="utf-8")
        (plugin / "skills" / "dpo-ct" / "references").mkdir(parents=True)
        (plugin / "skills" / "dpo-ct" / "SKILL.md").write_text("surcharge fictive\n", encoding="utf-8")
        (plugin / "skills" / "dpo-ct" / "references" / "a.md").write_text("carte\n", encoding="utf-8")
        (plugin / ".mcp.json").write_text("{}", encoding="utf-8")
        return plugin

    def lancer_plugin(self, plugin: Path, out: Path, **env: str) -> subprocess.CompletedProcess[str]:
        base = dict(os.environ, PATH=f"{self.bin}{os.pathsep}{os.environ['PATH']}", CAS="C01", PLUGIN_DIR=str(plugin))
        return self.lancer([self.sha, str(out), str(REPO)], dict(base, **env))

    def test_plugin_installe(self) -> None:
        """PLUGIN_DIR : plugin copié et chargé nativement, connecteurs non copiés, empreintes écrites."""
        out = self.tmp / "essai"
        result = self.lancer_plugin(self.plugin_factice(), out)
        self.assertEqual(result.returncode, 0, result.stderr)
        copie = out / "runs" / "C01"
        self.assertEqual((copie / "plugin/skills/dpo-ct/SKILL.md").read_text(encoding="utf-8"), "surcharge fictive\n")
        self.assertFalse((copie / "plugin" / ".mcp.json").exists())
        self.assertFalse((copie / "skill").exists())
        self.assertIn("skills/dpo-ct/SKILL.md", (out / "traces" / "plugin.sha256").read_text(encoding="utf-8"))
        self.assertIn("--plugin-dir ./plugin", (out / "traces" / "C01-commande.txt").read_text(encoding="utf-8"))
        prompt = (out / "traces" / "C01-prompt.txt").read_text(encoding="utf-8")
        self.assertIn("collectivite-territoriale:dpo-ct", prompt)
        self.assertNotIn("Aucun autre skill", prompt)
        plateforme = (out / "plateforme.txt").read_text(encoding="utf-8")
        self.assertIn("plugin: essai 9.9.9", plateforme)
        self.assertNotIn(str(self.tmp), plateforme)
        self.assertNotIn("sha du skill", plateforme)

    def test_fichier_ajoute_au_plugin_pendant_la_session_refuse(self) -> None:
        plugin = self.plugin_factice()
        for nom in ("plugin/skills/dpo-ct/non-prevue.md", "plugin/.mcp.json"):
            with self.subTest(nom):
                executable(self.bin / "claude", CLAUDE_STUB + f'echo "ajout" > {nom}\n')
                out = Path(tempfile.mkdtemp(dir=self.tmp)) / "essai"
                result = self.lancer_plugin(plugin, out)
                self.assertEqual(result.returncode, 1)
                self.assertIn("copie modifiée pendant la session", result.stderr)
                self.assertNotIn("LOT COMPLET", (out / "statut.txt").read_text(encoding="utf-8"))

    def test_plugin_incomplet_refuse_avant_appel(self) -> None:
        plugin = self.plugin_factice()
        (plugin / "skills" / "dpo-ct" / "SKILL.md").unlink()
        journal = self.tmp / "appels.log"
        result = self.lancer_plugin(plugin, self.tmp / "essai", CLAUDE_LOG=str(journal))
        self.assertEqual(result.returncode, 1)
        self.assertIn("absent de PLUGIN_DIR", result.stderr)
        self.assertFalse(journal.exists())

    def test_plugin_et_skill_sha_s_excluent(self) -> None:
        result = self.lancer_plugin(self.plugin_factice(), self.tmp / "essai", SKILL_SHA=self.sha)
        self.assertEqual(result.returncode, 1)
        self.assertIn("s'excluent", result.stderr)

    def lancer_depot(self, depot: Path, sha: str, out: Path) -> tuple[subprocess.CompletedProcess[str], Path]:
        journal = self.tmp / "appels.log"
        env = dict(os.environ, PATH=f"{self.bin}{os.pathsep}{os.environ['PATH']}", CAS="C99", CLAUDE_LOG=str(journal))
        result = self.lancer([sha, str(out), str(depot)], env)
        return result, journal

    def assert_aucun_lancement(self, result: subprocess.CompletedProcess[str], journal: Path, out: Path) -> None:
        self.assertEqual(result.returncode, 1, result.stderr)
        self.assertFalse(journal.exists() and journal.read_text(encoding="utf-8").strip(), "modèle appelé")
        statut = out / "statut.txt"
        self.assertFalse(statut.exists() and "LOT COMPLET" in statut.read_text(encoding="utf-8"))

    def test_source_absente_au_sha(self) -> None:
        depot, sha = self.depot_figee(None)
        out = self.tmp / "essai"
        result, journal = self.lancer_depot(depot, sha, out)
        self.assert_aucun_lancement(result, journal, out)
        self.assertIn("absente au SHA", result.stderr)

    def test_source_vide(self) -> None:
        depot, sha = self.depot_figee("")
        out = self.tmp / "essai"
        result, journal = self.lancer_depot(depot, sha, out)
        self.assert_aucun_lancement(result, journal, out)
        self.assertIn("vide au SHA", result.stderr)


if __name__ == "__main__":
    unittest.main()
