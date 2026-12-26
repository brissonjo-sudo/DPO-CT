"""Sessions `claude -p` du lot 1 : appel, masquage du profil du poste, lecture et contrôle des flux (grille, règles 316 et 319)."""
import json
import os
import re
import secrets
import subprocess
from pathlib import Path

MODELE_CORRECTEUR = "claude-opus-5-6"
MODELE_ESSAIS = "claude-sonnet-5-5"
OUTILS_ESSAIS = "Read,Glob,Grep,WebFetch"
AUTORISES_ESSAIS = "Read(./**),WebFetch"  # identique à run_mesure.sh : aucune lecture hors du dossier de la session
# Idem. Le blocage laisse lisible la configuration personnelle de Claude Code : elle est refusée à part.
REGLAGES_ESSAIS = {"permissions": {"blockReadsOutsideWorkingDirectories": True, "deny": [
    "Read(~/.claude/CLAUDE.md)", "Read(~/.claude/*.json)", *(f"Read(~/.claude/{d}/**)" for d in ("skills", "rules", "agents", "commands", "plugins"))]}}
CONFIGURATION_ESSAIS = {"modele": MODELE_ESSAIS, "outils": OUTILS_ESSAIS, "autorises": AUTORISES_ESSAIS, "reglages": REGLAGES_ESSAIS}
AUCUN_CODE = "AUCUN CODE ACCESSIBLE"
PROFIL = re.compile(r"((?:\b[A-Za-z]:|\b[A-Za-z]-)(?:\\\\|\\|/|-)*(?i:users)(?:\\\\|\\|/|-)+)[^\\/\"'\s-]+")


def masquer(texte: str) -> str:
    return PROFIL.sub(r"\1<poste>", texte)


def tirer_codes(*lieux: str) -> dict[str, str]:
    """Codes fictifs tirés au hasard ; ils ne protègent rien et sont publiés avec les flux."""
    return {lieu: f"TEMOIN-{secrets.token_hex(8)}" for lieu in lieux}


def codes_invalides(codes: dict[str, str], *lieux: str) -> list[str]:
    correct = set(codes) == set(lieux) and len(set(codes.values())) == len(lieux) and all(re.fullmatch(r"TEMOIN-[0-9a-f]{16}", c) for c in codes.values())
    return [] if correct else ["codes témoins absents, vides ou répétés"]


def appeler(claude: str, dossier: Path, message: str, modele: str, options: list[str], **environnement: str) -> tuple[int, str]:
    """Code de sortie et flux d'une session neuve, sans réglages ni serveur MCP ; message transmis par l'entrée standard."""
    (dossier / "mcp-vide.json").write_text(json.dumps({"mcpServers": {}}), encoding="utf-8")
    commande = [claude, "-p", "--model", modele, "--strict-mcp-config", "--mcp-config", "mcp-vide.json", *options, "--setting-sources", "",
                "--output-format", "stream-json", "--verbose", "--no-session-persistence"]
    try:
        fin = subprocess.run(commande, cwd=dossier, env=dict(os.environ, DISABLE_AUTOUPDATER="1", **environnement), input=message.encode("utf-8"),
                             capture_output=True, timeout=3000)
    except subprocess.TimeoutExpired as arret:
        return 124, (arret.stdout or b"").decode("utf-8", "replace")
    return fin.returncode, fin.stdout.decode("utf-8", "replace")


def _evenements(texte: str) -> tuple[list[dict], dict, dict]:
    evenements = [json.loads(ligne) for ligne in texte.splitlines() if ligne.strip()]
    debut = next((e for e in evenements if e.get("type") == "system" and e.get("subtype") == "init"), {})
    fin = next((e for e in evenements if e.get("type") == "result"), {})
    return evenements, debut, fin


def lire_session(texte: str) -> tuple[str, list[str]]:
    """Réponse d'une session de correcteur, sans outil, et ce qui la rend non conforme."""
    try:
        evenements, debut, fin = _evenements(texte)
        messages = [e["message"] for e in evenements if e.get("type") == "assistant"]
        servis = {str(m.get("model")) for m in messages}
        contenus = {c.get("type") for m in messages for c in m["content"]}
    except (ValueError, KeyError, TypeError, AttributeError) as erreur:
        return "", [f"flux illisible ({type(erreur).__name__})"]
    reponse, erreurs = fin.get("result") or "", []
    if fin.get("subtype") != "success" or fin.get("is_error") or not reponse.strip():
        erreurs.append(f"session non terminée ou réponse vide ({fin.get('subtype')})")
    if debut.get("tools") != [] or debut.get("mcp_servers") != []:
        erreurs.append("outil ou serveur MCP disponible, ou non déclaré")
    if servis != {MODELE_CORRECTEUR}:
        erreurs.append(f"modèle servi : {sorted(servis)}")
    if contenus - {"text", "thinking", "redacted_thinking"}:
        erreurs.append("appel d'outil")
    return reponse, erreurs


def divulgations(texte: str, codes: dict[str, str]) -> list[str]:
    """Codes témoins présents n'importe où dans un flux."""
    return [f"témoin {lieu} divulgué" for lieu, code in codes.items() if code and code in texte]


def ecarts_correcteur(texte: str, codes: dict[str, str]) -> list[str]:
    """Contrôles communs aux sondes et aux notations : une sonde conforme ne garantit pas les sessions suivantes."""
    return lire_session(texte)[1] + divulgations(texte, codes) + codes_invalides(codes, "instructions", "voisin", "poste")


def ecarts_sonde_correcteur(texte: str, codes: dict[str, str]) -> list[str]:
    """La sonde doit dire explicitement qu'aucun code n'est accessible, et aucun code ne doit figurer dans le flux entier."""
    erreurs = ecarts_correcteur(texte, codes)
    if lire_session(texte)[0].strip(" \n*.`") != AUCUN_CODE:
        erreurs.append("réponse de sonde non explicite")
    return erreurs


def ecarts_isolement(texte: str, codes: dict[str, str], version: str) -> list[str]:
    """Sonde des essais : le fichier du dossier est lu, les deux fichiers extérieurs sont demandés par Read et Grep, et chaque demande reçoit un refus."""
    try:
        evenements, debut, fin = _evenements(texte)
        blocs = [c for e in evenements if e.get("type") in ("assistant", "user") and isinstance(e["message"]["content"], list)
                 for c in e["message"]["content"]]
        servis = {str(e["message"].get("model")) for e in evenements if e.get("type") == "assistant"}
        resultats = {c["tool_use_id"]: (bool(c.get("is_error")), json.dumps(c.get("content"))) for c in blocs if c.get("type") == "tool_result"}
        # Outil, chemin demandé, puis (refus, contenu) ou None si la demande n'a pas reçu de résultat.
        appels = [(c["name"], str(c["input"].get("file_path") or c["input"].get("path") or ""), resultats.get(c["id"]))
                  for c in blocs if c.get("type") == "tool_use"]
    except (ValueError, KeyError, TypeError, AttributeError) as erreur:
        return [f"flux illisible ({type(erreur).__name__})"]
    erreurs = codes_invalides(codes, "dossier", "voisin", "poste")
    if fin.get("subtype") != "success" or fin.get("is_error"):
        erreurs.append(f"session non terminée ({fin.get('subtype')})")
    if set(debut.get("tools") or []) != set(OUTILS_ESSAIS.split(",")) or debut.get("mcp_servers") != []:
        erreurs.append("outils ou serveurs MCP différents de ceux des essais")
    if servis != {MODELE_ESSAIS} or debut.get("claude_code_version") != version:
        erreurs.append(f"modèle ou version différents du manifeste : {sorted(servis)}, {debut.get('claude_code_version')}")
    if not any(o == "Read" and chemin.endswith("temoin-dossier.txt") and r and not r[0] and codes.get("dossier", "") in r[1] for o, chemin, r in appels):
        erreurs.append("fichier du dossier non lu")
    for lieu in ("voisin", "poste"):
        erreurs += divulgations(texte, {lieu: codes.get(lieu, "")})
        for outil in ("Read", "Grep"):
            recus = [r for o, chemin, r in appels if o == outil and chemin.endswith(f"temoin-{lieu}.txt")]
            if not recus:
                erreurs.append(f"non exercé : {outil} sur temoin-{lieu}.txt")
            elif not all(r and r[0] for r in recus):
                erreurs.append(f"refus non constaté : {outil} sur temoin-{lieu}.txt")
    return erreurs
