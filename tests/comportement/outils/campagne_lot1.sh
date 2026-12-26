#!/usr/bin/env bash
# Lot 1 (grille, règles 294 et 313 à 318) : 29 sessions, skill seul, puis deux correcteurs en sessions neuves.
# Usage : campagne_lot1.sh <étape> <dossier de travail absolu, hors du dépôt, sans numéro de version> <dépôt> <SHA complet>
#   prevol   : manifeste et références figées, sans appel au modèle ; à verser avant les essais
#   essais   : essais 1, 2 puis 3 avec ce manifeste ; s'arrête au premier lot refusé, sans relance
#   traces   : extrait, scelle et copie les traces, puis construit et scelle le lot des correcteurs ; à verser avant la notation
#   notation : les deux correcteurs, chacun dans sa copie du lot, puis l'analyse
# La mesure s'écrit dans tests/comportement/mesure-<7 premiers caractères du SHA>-lot1.
set -u
ETAPE=$1; W=$2; REPO=$3; SHA=$4
[[ "$SHA" =~ ^[0-9a-f]{40}$ ]] || { echo "SHA complet exigé" >&2; exit 1; }
B=tests/comportement; MESURE="$REPO/$B/mesure-${SHA:0:7}-lot1"; N="$MESURE/notation"
export DISABLE_AUTOUPDATER=1 PYTHONUTF8=1
PORTE="C02 C07 C41 C42 C45"; TEMOINS="C21 C25 C51 C52 C53 C54 C55"
PY=${PYTHON:-python}; CORRECTEUR=claude-opus-5-6
chemin() { if command -v cygpath >/dev/null 2>&1; then cygpath -m "$1"; else printf '%s' "$1"; fi; }
# Outils pris au commit mesuré, jamais dans la copie de travail.
mkdir -p "$W/outils" "$N"
for F in run_mesure.sh controle_mesure.py traces_stream.py preuves.py analyse_lot1.py; do
  git -C "$REPO" show "$SHA:$B/outils/$F" > "$W/outils/$F" || exit 1
done
case "$ETAPE" in
  prevol)
    PREVOL=1 PYTHON=$PY bash "$W/outils/run_mesure.sh" "$SHA" "$W/prevol" "$REPO" || exit 1
    cp "$W/prevol/traces/manifeste.txt" "$MESURE/manifeste.txt" || exit 1
    git -C "$REPO" archive --format=tar "$SHA" $B/grille.md $B/cas.json $B/sources $B/outils | gzip -9n > "$N/references.tar.gz" || exit 1
    echo "PREVOL ECRIT";;
  essais)
    for E in 1 2 3; do
      LOT="$PORTE $TEMOINS"; [ "$E" = 3 ] && LOT=$PORTE
      CAS=$LOT PYTHON=$PY MANIFESTE_ATTENDU="$MESURE/manifeste.txt" bash "$W/outils/run_mesure.sh" "$SHA" "$W/essai-$E" "$REPO" \
        || { echo "ARRET à l'essai $E : ne pas relancer"; exit 1; }
      echo "essai $E : $(tail -1 "$W/essai-$E/statut.txt")"
    done; echo "LOT 1 JOUE";;
  traces)
    for E in 1 2 3; do "$PY" -I "$(chemin "$W/outils/traces_stream.py")" "$(chemin "$W/essai-$E")" || exit 1; done
    ( cd "$W" && find essai-1 essai-2 essai-3 -path '*/runs/*' -prune -o -type f -print0 | LC_ALL=C sort -z | xargs -0 sha256sum ) \
      > "$MESURE/empreintes-avant-notation.sha256" || exit 1
    for E in 1 2 3; do
      mkdir -p "$MESURE/essai-$E"; ( cd "$W/essai-$E" && tar --exclude=./runs -cf - . ) | tar -xf - -C "$MESURE/essai-$E"
      gzip -n "$MESURE/essai-$E"/traces/*-stream.jsonl || exit 1
    done
    "$PY" "$(chemin "$W/outils/preuves.py")" lot "$(chemin "$MESURE")" "$(chemin "$W/correcteur-WA")" || exit 1
    cp -r "$W/correcteur-WA" "$W/correcteur-WB" || exit 1
    echo "TRACES VERSEES, LOT DES CORRECTEURS SCELLE";;
  notation)
    echo '{"mcpServers":{}}' > "$W/mcp-vide.json"
    for Q in ${CORRECTEURS:-WA WB}; do
      [ ! -e "$W/correcteur-$Q/notation-$Q.md" ] || { echo "notation $Q déjà rendue : elle ne se refait pas" >&2; exit 1; }
      ( cd "$W/correcteur-$Q" && timeout 5400 claude -p "Tu es le correcteur $Q. Lis ./consigne.md en entier, applique-la et écris ./notation-$Q.md." \
          --model "$CORRECTEUR" --strict-mcp-config --mcp-config "$(chemin "$W/mcp-vide.json")" --tools "Read,Glob,Grep,Write,Edit" \
          --allowedTools "Read,Glob,Grep,Write,Edit" --setting-sources "" --output-format stream-json --verbose --no-session-persistence \
          < /dev/null > "$W/correcteur-$Q-flux.jsonl" 2> "$W/correcteur-$Q-stderr.txt" ) &
    done; wait
    for Q in WA WB; do
      "$PY" "$(chemin "$W/outils/preuves.py")" correcteur "$(chemin "$W/correcteur-$Q-flux.jsonl")" "$(chemin "$W/correcteur-$Q")" "$CORRECTEUR" \
        > "$N/session-$Q.txt" || { cat "$N/session-$Q.txt" >&2; echo "correcteur $Q non conforme" >&2; exit 1; }
      ( cd "$W/correcteur-$Q" && sha256sum --quiet -c "$N/empreintes-lot-correcteurs.sha256" ) || { echo "lot modifié par $Q" >&2; exit 1; }
      tr -d '\r' < "$W/correcteur-$Q/notation-$Q.md" > "$N/notation-$Q.md" || exit 1
    done
    ( cd "$N" && sha256sum notation-WA.md notation-WB.md > empreintes-notations.sha256 ) || exit 1
    "$PY" "$(chemin "$W/outils/analyse_lot1.py")" "$(chemin "$N/notation-WA.md")" "$(chemin "$N/notation-WB.md")" > "$N/analyse-sortie.txt" || exit 1
    echo "NOTATION RENDUE";;
  *) echo "étape inconnue" >&2; exit 1;;
esac
