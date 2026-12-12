"""Tests du lanceur de mesure : contrôle du lot avec une session `claude` simulée."""

from __future__ import annotations

import os
import shutil
import stat
import subprocess
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
SCRIPT = REPO / "tests" / "comportement" / "outils" / "run_mesure.sh"

CLAUDE_STUB = """#!/usr/bin/env bash
if [ "${1:-}" = "--version" ]; then echo "0.0.0 (simulé)"; exit 0; fi
echo '{"type":"system","subtype":"init","tools":[],"mcp_servers":[]}'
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

    def run_lot(self, out: Path) -> subprocess.CompletedProcess[str]:
        env = dict(os.environ, PATH=f"{self.bin}{os.pathsep}{os.environ['PATH']}", CAS="C01 C13")
        return subprocess.run(
            ["bash", str(SCRIPT), self.sha, str(out), str(REPO)],
            capture_output=True, text=True, env=env, timeout=300,
        )

    def test_lot_complet(self) -> None:
        out = self.tmp / "essai"
        result = self.run_lot(out)
        self.assertEqual(result.returncode, 0, result.stderr)
        statut = (out / "statut.txt").read_text(encoding="utf-8")
        self.assertIn("LOT COMPLET", statut)
        self.assertTrue((out / "runs.tar.gz").is_file())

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


if __name__ == "__main__":
    unittest.main()
