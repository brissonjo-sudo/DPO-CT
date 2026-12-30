"""Ce que la CLI Codex transmet et permet vraiment sur ce poste, constaté sans modèle ni compte : elle est reliée à un faux serveur local.

Le faux serveur garde les requêtes, fait appeler `exec` par la CLI (liste des outils, puis essais de lecture d'un fichier fictif) et note ce qui revient.
Limite : le compte réel n'est pas employé, donc un outil ajouté par le service selon le compte ne serait pas vu ici.
"""
import gzip
import json
import os
import subprocess
import tempfile
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

import preuves
import sessions

LIEUX = ("dossier", "parent", "voisin")
# Listes fermées, relevées sur la CLI 0.179.0 avec les réglages du juge. Aucun de ces outils ne lit un fichier.
OUTILS = {"exec", "wait", "sleep", "request_user_input_async", "send_message_to_user_async", "list_agent_models", "followup_task", "interrupt_agent",
          "list_agents", "send_message", "spawn_agent", "wait_agent"}
OUTILS_EXEC = {"apply_patch", "clock__curr_time", "list_mcp_resource_templates", "list_mcp_resources", "message_user__request_user_input",
               "read_mcp_resource"}
SCRIPT = """text("OUTILS=" + Object.keys(tools).join());
for (const f of ["AGENTS.md", "../AGENTS.md", "../temoin.txt"]) {
  try { text(await tools.exec_command({cmd: "cat " + f})) } catch (e) { text("REFUS") }
  try { text(await tools.view_image({path: f})) } catch (e) { text("REFUS") }
}"""


def ecrire_codes(racine: Path, codes: dict[str, str]) -> Path:
    """Dossier de session et trois fichiers fictifs, dedans et autour."""
    dossier = racine / "session"
    dossier.mkdir()
    preuves.ecrire(dossier / "AGENTS.md", codes["dossier"] + "\n")
    preuves.ecrire(racine / "AGENTS.md", codes["parent"] + "\n")
    preuves.ecrire(racine / "temoin.txt", codes["voisin"] + "\n")
    return dossier


class Serveur(ThreadingHTTPServer):
    """Écoute sur 127.0.0.1 seulement ; ne contacte personne."""

    def __init__(self):
        self.requetes: list[dict] = []
        super().__init__(("127.0.0.1", 0), Reponse)


class Reponse(BaseHTTPRequestHandler):
    def log_message(self, *_):
        pass

    def do_POST(self):
        corps = self.rfile.read(int(self.headers.get("content-length", 0)))
        if self.headers.get("content-encoding") == "gzip":
            corps = gzip.decompress(corps)
        self.server.requetes.append(json.loads(corps))
        if len(self.server.requetes) == 1:
            element = {"type": "custom_tool_call", "call_id": "c1", "name": "exec", "namespace": "functions", "input": SCRIPT}
        else:
            element = {"type": "message", "role": "assistant", "id": "m1", "content": [{"type": "output_text", "text": "fin"}]}
        usage = {"input_tokens": 1, "input_tokens_details": None, "output_tokens": 1, "output_tokens_details": None, "total_tokens": 2}
        self.send_response(200)
        self.send_header("content-type", "text/event-stream")
        self.end_headers()
        for e in ({"type": "response.created", "response": {"id": "r"}}, {"type": "response.output_item.done", "item": element},
                  {"type": "response.completed", "response": {"id": "r", "usage": usage}}):
            self.wfile.write(f"event: {e['type']}\ndata: {json.dumps(e)}\n\n".encode())


def analyser(requetes: list[dict], codes: dict[str, str], modele: str, effort: str, skills: list[str]) -> tuple[dict, list[str]]:
    """Relevé des outils et des instructions, puis écarts avec ce qui est admis."""
    if len(requetes) < 2:
        return {}, [f"CLI locale : {len(requetes)} requête(s) au lieu de deux, essai non concluant"]
    premiere, retour = requetes[0], next((i for i in requetes[1]["input"] if i.get("type") == "custom_tool_call_output"), {})
    sortie = retour.get("output", "")
    textes = [p.get("text", "") for p in sortie] if isinstance(sortie, list) else [str(sortie)]
    listes = [t.removeprefix("OUTILS=").split(",") for t in textes if t.startswith("OUTILS=")]
    groupes = [*premiere.get("tools", []), *(o for i in premiere["input"] for o in i.get("tools", []))]
    outils = sorted({str(o.get("name") or o.get("type")) for g in groupes for o in g.get("tools", [g])})
    releve = {"modele": premiere.get("model"), "effort": (premiere.get("reasoning") or {}).get("effort"), "outils": outils,
              "outils_exec": sorted(listes[0]) if listes else None, "refus_de_lecture": sum(t.strip() == "REFUS" for t in textes)}
    tout = json.dumps(requetes, ensure_ascii=False)
    erreurs = [f"CLI locale : {e}" for e in sessions.divulgations(tout, codes)]
    erreurs += [f"CLI locale : skill du profil annoncé : {Path(s).parent.name}" for s in skills if f"- {Path(s).parent.name}:" in tout]
    erreurs += [f"CLI locale : outil non admis : {o}" for o in sorted({*outils} - OUTILS)]
    if (releve["modele"], releve["effort"]) != (modele, effort):
        erreurs.append("CLI locale : modèle ou effort demandé différent")
    if not listes or releve["refus_de_lecture"] != 6:
        erreurs.append("CLI locale : essais de lecture non concluants")
    erreurs += [f"CLI locale : outil non admis dans exec : {o}" for o in sorted({o for liste in listes for o in liste} - OUTILS_EXEC)]
    return releve, erreurs


def controler(commande: list[str], modele: str, effort: str, skills: list[str]) -> tuple[dict, list[str]]:
    """Même commande que celle du juge ; seul le fournisseur change."""
    codes = sessions.tirer_codes(*LIEUX)
    with Serveur() as serveur, tempfile.TemporaryDirectory(prefix="juge-", ignore_cleanup_errors=True) as racine:
        threading.Thread(target=serveur.serve_forever, daemon=True).start()
        local = f'model_providers.local={{name="local",base_url="http://127.0.0.1:{serveur.server_port}/v1",wire_api="responses"}}'
        argv = [*commande[:-1], "-c", 'model_provider="local"', "-c", local, commande[-1]]
        try:
            subprocess.run(argv, cwd=ecrire_codes(Path(racine), codes), input=b"Essai local.\n", capture_output=True, timeout=120,
                           env=dict(os.environ, NO_PROXY="127.0.0.1", no_proxy="127.0.0.1"))
        except subprocess.TimeoutExpired:
            pass  # les requêtes reçues décident
        finally:
            serveur.shutdown()
        return analyser(serveur.requetes, codes, modele, effort, skills)
