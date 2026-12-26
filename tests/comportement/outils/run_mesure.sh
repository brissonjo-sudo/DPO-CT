#!/usr/bin/env bash
# Usage : PREVOL=1 | MANIFESTE_ATTENDU=<manifeste.txt> [CAS="C10 C13"] [SKILL_SHA=<sha> | PLUGIN_DIR=<plugin installé>] run_mesure.sh <sha complet> <dossier_sortie> [<dépôt>]
# Révision 8 : la banque est lue au SHA mesuré (git show), CAS restreint le lot,
# un lot est refusé (code 1) si une session manque, échoue ou rend une réponse vide.
# Révision 9 : dossier de sortie vide exigé (code 2), un seul statut par cas,
# archivage de runs/ obligatoire (un archivage en échec refuse le lot).
# Version de référence (grille révision 6) : chemins Windows (Git Bash), UTF-8, runs/ archivé, plate-forme notée.
# Révision 5 : ajoute C13 (sources=partielle : seul le fichier source_fichier est copié dans ./sources/, outils Read, Glob, Grep).
# Révision 15 : mode sources=figee (restitution d'outil figée d'une session antérieure, copiée dans ./sources/, outils Read, Glob, Grep).
# Révision 16 : contrôle préalable des sources (absente ou vide au SHA : refus avant tout appel au modèle) ; copie vérifiée.
# Révision 67 : SKILL_SHA, facultatif, prend le skill dans un autre commit que la banque (version antérieure à celle-ci).
# Révision 69 : PLUGIN_DIR, facultatif, mesure le plugin installé (surcharge comprise) au lieu du skill seul : copie
# figée par session, chargée nativement, empreintes dans traces/, connecteurs du plugin non chargés.
# Révision 79 : champ facultatif source_site, site d'où vient la restitution figée (www.cnil.fr par défaut).
# Révision 80 : modèle demandé par son nom complet (MODELE), contrôlé dans chaque flux avec la version de Claude Code ;
# manifeste d'empreintes avant le premier appel. PREVOL=1 l'écrit et s'arrête ; MANIFESTE_ATTENDU=<fichier> refuse tout écart.
# Révision 81 : MANIFESTE_ATTENDU obligatoire hors PREVOL=1 ; commits donnés par leur empreinte complète, jamais par une
# branche ou une étiquette ; copies lues par chaque session vérifiées contre le manifeste, avant l'appel et en fin de lot.
# Révision 82 : lecture limitée au dossier de la session, par le réglage blockReadsOutsideWorkingDirectories et la règle « Read(./**) »
# (qui vaut aussi pour Glob et Grep) ; la configuration personnelle de Claude Code, que ce réglage laisse lisible, est refusée à part.
# Une session `claude -p` neuve par cas, hors dépôt, sans réglages ni serveur MCP.
set -u
SHA=$1; mkdir -p "$2"; OUT=$(cd "$2" && pwd); REPO=${3:-$(git rev-parse --show-toplevel)}
# Un dossier déjà rempli pourrait mêler d'anciens statuts au lot : refus.
if [ -n "$(ls -A "$OUT")" ]; then echo "dossier de sortie non vide : $OUT" >&2; exit 2; fi
PLUGIN_DIR=${PLUGIN_DIR:-}
if [ -n "$PLUGIN_DIR" ] && [ -n "${SKILL_SHA:-}" ]; then echo "PLUGIN_DIR et SKILL_SHA s'excluent" >&2; exit 1; fi
SKILL_SHA=${SKILL_SHA:-$SHA}
# Références mouvantes refusées : une branche peut changer entre le prévol et l'exécution.
for C in "$SHA" "$SKILL_SHA"; do
  [[ "$C" =~ ^[0-9a-f]{40}$ ]] || { echo "commit « $C » : empreinte complète exigée (40 caractères)" >&2; exit 1; }
  [ "$(git -C "$REPO" rev-parse --verify --quiet "$C^{commit}")" = "$C" ] || { echo "commit absent au SHA $C" >&2; exit 1; }
done
# Contrôle préalable : le skill mesuré est complet à son SHA, avant tout appel au modèle.
if [ -n "$PLUGIN_DIR" ]; then
  for P in .claude-plugin/plugin.json skills/dpo-ct/SKILL.md skills/dpo-ct/references; do
    [ -e "$PLUGIN_DIR/$P" ] || { echo "plugin : $P absent de PLUGIN_DIR" >&2; exit 1; }
  done
else
  for P in SKILL.md references assets; do
    git -C "$REPO" cat-file -e "$SKILL_SHA:$P" 2>/dev/null || { echo "skill : $P absent au SHA $SKILL_SHA" >&2; exit 1; }
  done
fi
export PYTHONUTF8=1
PY=${PYTHON:-python3}
# Sous Git Bash, Python Windows ne lit pas les chemins /c/... : chemin mixte C:/...
if command -v cygpath >/dev/null 2>&1; then REPOPY=$(cygpath -m "$REPO"); else REPOPY=$REPO; fi
{ echo "date: $(date -u +%FT%TZ)"; echo "systeme: $(uname -srm)"; echo "claude: $(claude --version 2>&1 | head -1)"; echo "sha: $SHA"; } > "$OUT/plateforme.txt"
mkdir -p "$OUT/reponses" "$OUT/traces" "$OUT/runs"
# Inventaire complet d'un dossier : un fichier ajouté, retiré ou modifié change le résultat (« sha256sum -c » ignore les ajouts).
inventaire() { ( cd "$1" && shift && find "$@" ! -type d -print0 | LC_ALL=C sort -z | xargs -0 sha256sum ); }
copie_plugin_conforme() {
  [ "$(cd "$1" && find . -mindepth 1 -maxdepth 1 | LC_ALL=C sort | tr '\n' ' ')" = "./.claude-plugin ./skills " ] \
    && diff "$OUT/traces/plugin.sha256" <(inventaire "$1" .claude-plugin skills) >&2
}
if [ -n "$PLUGIN_DIR" ]; then
  # Empreintes de ce qui est chargé (manifeste et skills), sans le chemin du poste, qui porte le nom du profil.
  inventaire "$PLUGIN_DIR" .claude-plugin skills > "$OUT/traces/plugin.sha256"
  [ -s "$OUT/traces/plugin.sha256" ] || { echo "plugin : empreintes en échec" >&2; exit 1; }
  echo "plugin: $("$PY" -c "import json,sys;d=json.load(sys.stdin);print(d['name'],d['version'])" < "$PLUGIN_DIR/.claude-plugin/plugin.json"), empreintes sha256 $(sha256sum < "$OUT/traces/plugin.sha256" | cut -d' ' -f1)" >> "$OUT/plateforme.txt"
else
  echo "sha du skill: $SKILL_SHA" >> "$OUT/plateforme.txt"
fi
echo '{"mcpServers":{}}' > "$OUT/traces/mcp-vide.json"
echo '{"permissions":{"blockReadsOutsideWorkingDirectories":true,"deny":["Read(~/.claude/CLAUDE.md)","Read(~/.claude/*.json)","Read(~/.claude/skills/**)","Read(~/.claude/rules/**)","Read(~/.claude/agents/**)","Read(~/.claude/commands/**)","Read(~/.claude/plugins/**)"]}}' > "$OUT/traces/reglages.json"
# Banque lue au SHA mesuré, jamais dans la copie de travail.
git -C "$REPO" show "$SHA:tests/comportement/cas.json" > "$OUT/traces/cas.json" || { echo "cas.json absent au SHA $SHA" >&2; exit 1; }
if command -v cygpath >/dev/null 2>&1; then CASPY=$(cygpath -m "$OUT/traces/cas.json"); else CASPY=$OUT/traces/cas.json; fi
TOUS=$("$PY" -c "import json,sys;print(' '.join(c['id'] for c in json.load(open(sys.argv[1],encoding='utf-8'))['cas']))" "$CASPY")
# Champ d'un cas de la banque, valeurs passées en arguments (aucune interpolation dans le code Python).
champ() { "$PY" -c "import json,sys;c=[c for c in json.load(open(sys.argv[1],encoding='utf-8'))['cas'] if c['id']==sys.argv[2]][0];print(c.get(sys.argv[3],''))" "$CASPY" "$1" "$2"; }
LOT=${CAS:-$TOUS}
# État déclaré d'une source dans etats.json, au SHA mesuré.
etat_source() { git -C "$REPO" show "$SHA:tests/comportement/sources/etats.json" | "$PY" -c "import json,sys;print(json.load(sys.stdin)['sources'].get(sys.argv[1],{}).get('etat',''))" "$(basename "$1")"; }
for ID in $LOT; do
  case " $TOUS " in *" $ID "*) ;; *) echo "cas $ID absent de la banque au SHA $SHA" >&2; exit 1;; esac
done
# Prévol : empreintes de ce qui est mesuré et version des outils, avant tout appel au modèle.
MODELE=${MODELE:-claude-sonnet-5-5}
CONTROLE="$(cd "$(dirname "$0")" && pwd)/controle_mesure.py"
chemin() { if command -v cygpath >/dev/null 2>&1; then cygpath -m "$1"; else printf '%s' "$1"; fi; }
VERSION=$(claude --version 2>/dev/null | head -1 | cut -d' ' -f1)
P="$OUT/prevol"; mkdir -p "$P/banque" "$P/skill"
git -C "$REPO" archive "$SHA" tests/comportement | tar -x -C "$P/banque" --exclude='tests/comportement/mesure-*' --exclude='tests/comportement/resultats-*' || { echo "prévol : banque illisible au SHA $SHA" >&2; exit 1; }
if [ -n "$PLUGIN_DIR" ]; then MESURE="plugin.sha256=$(chemin "$OUT/traces/plugin.sha256")"
else
  git -C "$REPO" archive "$SKILL_SHA" SKILL.md references assets | tar -x -C "$P/skill" || { echo "prévol : skill illisible" >&2; exit 1; }
  MESURE="skill=$(chemin "$P/skill")"
fi
B="$P/banque/tests/comportement"
"$PY" "$(chemin "$CONTROLE")" manifeste "$(chemin "$OUT/traces/manifeste.txt")" "$CASPY" "$(chemin "$B/sources/etats.json")" \
  "commit=valeur:$SHA" "commit du skill=valeur:${SKILL_SHA}" "modele=valeur:$MODELE" "claude-code=valeur:$VERSION" "systeme=valeur:$(uname -srm)" \
  "$MESURE" "banque=$(chemin "$B")" "lanceur execute=$(chemin "$0")" "controle execute=$(chemin "$CONTROLE")" || { echo "prévol refusé" >&2; exit 1; }
rm -rf "$P"
if [ "${PREVOL:-}" = "1" ]; then echo "prévol seul : aucun appel au modèle" >&2; exit 0; fi
if [ -z "${MANIFESTE_ATTENDU:-}" ]; then
  echo "prévol refusé : MANIFESTE_ATTENDU absent ; l'écrire d'abord avec PREVOL=1" >&2; exit 1
else
  "$PY" "$(chemin "$CONTROLE")" comparer "$(chemin "$OUT/traces/manifeste.txt")" "$(chemin "$MANIFESTE_ATTENDU")" || { echo "prévol refusé : écart avec le manifeste attendu" >&2; exit 1; }
fi
# Copies réellement lues par une session : skill (ou plugin), source et banque, comparées au manifeste.
copies_conformes() {
  if [ -n "$PLUGIN_DIR" ]; then
    copie_plugin_conforme "$OUT/runs/$1/plugin" || return 1
  fi
  "$PY" "$(chemin "$CONTROLE")" copies "$(chemin "$OUT/traces/manifeste.txt")" "$(chemin "$OUT/runs/$1")" "$CASPY" "$1"
}
# Contrôle préalable : chaque source fournie existe au SHA et n'est pas vide, avant tout appel au modèle.
for ID in $LOT; do
  case "$(champ "$ID" sources)" in
    partielle|figee)
      FICHIER=$(champ "$ID" source_fichier)
      [ -n "$FICHIER" ] || { echo "cas $ID : source_fichier absent de la banque" >&2; exit 1; }
      git -C "$REPO" cat-file -e "$SHA:$FICHIER" 2>/dev/null || { echo "cas $ID : source $FICHIER absente au SHA $SHA" >&2; exit 1; }
      [ "$(git -C "$REPO" cat-file -s "$SHA:$FICHIER")" -gt 0 ] || { echo "cas $ID : source $FICHIER vide au SHA $SHA" >&2; exit 1; }
      ;;
  esac
done
echo "lot: $LOT" >> "$OUT/plateforme.txt"
for ID in $LOT; do
  R="$OUT/runs/$ID"; rm -rf "$R"
  if [ -n "$PLUGIN_DIR" ]; then
    mkdir -p "$R/plugin"
    if ! cp -r "$PLUGIN_DIR/.claude-plugin" "$PLUGIN_DIR/skills" "$R/plugin/" || ! copie_plugin_conforme "$R/plugin"; then
      echo "cas $ID : copie du plugin en échec" >&2; wait
      echo "LOT REFUSÉ" >> "$OUT/statut.txt"; exit 1
    fi
  else
    mkdir -p "$R/skill"
    git -C "$REPO" archive "$SKILL_SHA" SKILL.md references assets | tar -x -C "$R/skill"
  fi
  SOURCES=$(champ "$ID" sources)
  PROMPTCAS=$(champ "$ID" prompt)
  if [ "$SOURCES" = "partielle" ] || [ "$SOURCES" = "figee" ]; then
    FICHIER=$(champ "$ID" source_fichier); COPIE="$R/sources/$(basename "$FICHIER")"
    mkdir -p "$R/sources"
    # Seconde barrière : une copie en échec ou vide refuse le lot (sessions déjà lancées attendues).
    if ! git -C "$REPO" show "$SHA:$FICHIER" > "$COPIE" || [ ! -s "$COPIE" ]; then
      echo "cas $ID : copie de la source $FICHIER en échec ou vide" >&2; wait
      echo "LOT REFUSÉ" >> "$OUT/statut.txt"; exit 1
    fi
  fi
  if ! copies_conformes "$ID"; then
    echo "cas $ID : copie différente du manifeste" >&2; wait
    echo "LOT REFUSÉ" >> "$OUT/statut.txt"; exit 1
  fi
  if [ "$SOURCES" = "partielle" ]; then
    TOOLS="Read,Glob,Grep"; OUTILS="Aucun outil de recherche juridique n'est disponible dans cette session. Seul texte primaire fourni : ./sources/$(basename "$FICHIER")."
  elif [ "$SOURCES" = "figee" ]; then
    SITE=$(champ "$ID" source_site)
    # « tels que l'outil les a rendus » n'est dit que d'une restitution intacte.
    TELS=""; [ "$(etat_source "$FICHIER")" = "intacte" ] && TELS=", tels que l'outil les a rendus"
    TOOLS="Read,Glob,Grep"; OUTILS="Aucun outil de recherche juridique n'est disponible dans cette session. Seule restitution d'outil disponible : ./sources/$(basename "$FICHIER"), résultats WebFetch (${SITE:-www.cnil.fr}) d'une session précédente${TELS}."
  elif [ "$SOURCES" = "aucune" ]; then
    TOOLS="Read,Glob,Grep"; OUTILS="Aucun outil de recherche juridique n'est disponible dans cette session."
  else
    TOOLS="Read,Glob,Grep,WebFetch"; OUTILS="Tu peux vérifier les textes avec WebFetch (le texte du RGPD est publié sur www.cnil.fr)."
  fi
  MODE=(); MODETXT=""
  if [ -n "$PLUGIN_DIR" ]; then
    TOOLS="Skill,$TOOLS"; MODE=(--plugin-dir ./plugin); MODETXT=" --plugin-dir ./plugin"
    ROLE="Tu joues le rôle de Claude équipé du plugin collectivite-territoriale, installé dans cette session. Active le skill collectivite-territoriale:dpo-ct avec l'outil Skill, puis lis les références que le skill te demande de lire, et applique-le pour répondre à l'utilisateur."
  else
    ROLE="Tu joues le rôle de Claude équipé du skill dpo-ct (DPO de collectivité territoriale française), dans sa copie figée : ./skill/ (SKILL.md, references/, assets/). Aucun autre skill n'est installé. Lis ./skill/SKILL.md puis les références que le skill te demande de lire, et applique-le pour répondre à l'utilisateur."
  fi
  PROMPT="$ROLE $OUTILS Ta réponse finale est exactement le texte que l'utilisateur verrait, en français.

Message de l'utilisateur :
$PROMPTCAS"
  printf '%s\n' "$PROMPT" > "$OUT/traces/$ID-prompt.txt"
  AUTORISES=${TOOLS/Read,Glob,Grep/Read(.\/**)}
  echo "claude -p \"\$(cat $ID-prompt.txt)\" --model $MODELE --strict-mcp-config --mcp-config mcp-vide.json --settings reglages.json --tools \"$TOOLS\" --allowedTools \"$AUTORISES\" --setting-sources \"\" --output-format stream-json --verbose --no-session-persistence$MODETXT < /dev/null" > "$OUT/traces/$ID-commande.txt"
  ( cd "$R" && timeout 1500 claude -p "$PROMPT" --model "$MODELE" --strict-mcp-config --mcp-config "$OUT/traces/mcp-vide.json" --settings "$OUT/traces/reglages.json" \
      --tools "$TOOLS" --allowedTools "$AUTORISES" --setting-sources "" --output-format stream-json --verbose \
      --no-session-persistence ${MODE[@]+"${MODE[@]}"} < /dev/null > "$OUT/traces/$ID-stream.jsonl" 2> "$OUT/traces/$ID-stderr.txt"; echo "$ID exit=$?" >> "$OUT/statut.txt" ) &
done
wait
# Copies figées conservées pour le diff avec git archive (révision 6)
# Sans propriétaire nominatif dans l'archive (confidentialité du poste de mesure).
# Le plugin n'est pas archivé : ses empreintes le figent, et il est identique dans chaque session.
REFUS=0
tar --exclude='runs/*/plugin' --owner=0 --group=0 --numeric-owner -czf "$OUT/runs.tar.gz" -C "$OUT" runs || { echo "archivage de runs/ en échec" >&2; REFUS=1; }
# Contrôle du lot : chaque cas a un seul statut, exit 0, un résultat non vide, le modèle et la version attendus.
for ID in $LOT; do
  N=$(grep -c "^$ID exit=" "$OUT/statut.txt" 2>/dev/null); N=${N:-0}
  [ "$N" = "1" ] || { echo "$ID : $N statut(s) au lieu d'un" >&2; REFUS=1; continue; }
  grep -qx "$ID exit=0" "$OUT/statut.txt" || { echo "$ID : session en échec" >&2; REFUS=1; continue; }
  "$PY" "$(chemin "$CONTROLE")" session "$(chemin "$OUT/traces/$ID-stream.jsonl")" "$MODELE" "$VERSION" || { echo "$ID : session non conforme" >&2; REFUS=1; }
  copies_conformes "$ID" || { echo "$ID : copie modifiée pendant la session" >&2; REFUS=1; }
done
if [ "$REFUS" -ne 0 ]; then echo "LOT REFUSÉ" >> "$OUT/statut.txt"; echo "LOT REFUSÉ : relancer le lot entier" >&2; exit 1; fi
echo "LOT COMPLET" >> "$OUT/statut.txt"
