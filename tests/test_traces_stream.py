"""Tests de l'extracteur de traces : masquage des chemins de session dans les fichiers versés."""

from __future__ import annotations

import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
SCRIPT = REPO / "tests" / "comportement" / "outils" / "traces_stream.py"


class MasquageCheminsSession(unittest.TestCase):
    def test_chemins_de_session_masques(self) -> None:
        chemin = "/root/.claude/projects/-x-runs-C01/abc/tool-results/webfetch-1.pdf"
        flux = [
            {"type": "system", "subtype": "init", "tools": ["WebFetch"], "mcp_servers": []},
            {"type": "assistant", "message": {"content": [
                {"type": "tool_use", "id": "t1", "name": "WebFetch", "input": {"url": "https://exemple.invalid"}}]}},
            {"type": "user", "message": {"content": [
                {"type": "tool_result", "tool_use_id": "t1", "content": f"Texte. [Binary content also saved to {chemin}]"}]}},
            {"type": "result", "subtype": "success", "is_error": False, "num_turns": 1,
             "result": "Réponse ; fichier /tmp/claude-0/s/1/scratchpad/x.txt cité."},
        ]
        with tempfile.TemporaryDirectory() as d:
            traces = Path(d) / "traces"
            traces.mkdir()
            (traces / "C01-stream.jsonl").write_text("\n".join(json.dumps(e) for e in flux) + "\n")
            # Encodage du poste imposé en ASCII : l'extraction reste en UTF-8 (cp1252 constaté sous Windows).
            subprocess.run([sys.executable, "-I", "-X", "utf8=0", str(SCRIPT), d], check=True, capture_output=True,
                           env=dict(os.environ, LC_ALL="C", PYTHONCOERCECLOCALE="0"))
            outils = (Path(d) / "outils" / "C01-outils.md").read_text(encoding="utf-8")
            reponse = (Path(d) / "reponses" / "C01.md").read_text(encoding="utf-8")
        self.assertNotIn("/root/.claude", outils)
        self.assertIn("<chemin de session>", outils)
        self.assertNotIn("/tmp/claude", reponse)
        self.assertIn("<chemin de session>", reponse)


if __name__ == "__main__":
    unittest.main()
