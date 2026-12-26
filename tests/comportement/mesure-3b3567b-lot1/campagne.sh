#!/usr/bin/env bash
# Lot 1 de la 0.2.10 (grille révisions 78 à 81, règle 294) : 29 sessions, skill seul.
# Usage : campagne.sh <étape> <dossier de travail absolu, hors du dépôt> <dépôt>
#   prevol  : écrit le manifeste, sans appeler le modèle, et le copie dans le dossier de la mesure (à verser avant les essais)
#   essais  : joue les essais 1, 2 puis 3 avec ce manifeste ; s'arrête au premier lot refusé, sans relance
#   traces  : extrait et compresse les traces, les copie dans le dossier de la mesure et scelle leurs empreintes
set -u
ETAPE=$1; W=$2; REPO=$3
SHA=3b3567bc599b8c5e8ebee984dc70a078eeecb1dc
MESURE="$REPO/tests/comportement/mesure-3b3567b-lot1"
export DISABLE_AUTOUPDATER=1 PYTHONUTF8=1
PORTE="C02 C07 C41 C42 C45"; TEMOINS="C21 C25 C51 C52 C53 C54 C55"
PY=${PYTHON:-python}
mkdir -p "$W/outils"
for F in run_mesure.sh controle_mesure.py traces_stream.py; do
  git -C "$REPO" show "$SHA:tests/comportement/outils/$F" > "$W/outils/$F" || exit 1
done
case "$ETAPE" in
  prevol)
    PREVOL=1 PYTHON=$PY bash "$W/outils/run_mesure.sh" "$SHA" "$W/prevol" "$REPO" || exit 1
    cp "$W/prevol/traces/manifeste.txt" "$MESURE/manifeste.txt";;
  essais)
    for E in 1 2 3; do
      LOT="$PORTE $TEMOINS"; [ "$E" = 3 ] && LOT=$PORTE
      CAS=$LOT PYTHON=$PY MANIFESTE_ATTENDU="$MESURE/manifeste.txt" bash "$W/outils/run_mesure.sh" "$SHA" "$W/essai-$E" "$REPO" \
        || { echo "ARRET à l'essai $E : ne pas relancer"; exit 1; }
      echo "essai $E : $(tail -1 "$W/essai-$E/statut.txt")"
    done; echo "LOT 1 JOUE";;
  traces)
    for E in 1 2 3; do
      S="$W/essai-$E"; command -v cygpath >/dev/null 2>&1 && S=$(cygpath -m "$S")
      "$PY" -I "$(command -v cygpath >/dev/null 2>&1 && cygpath -m "$W/outils/traces_stream.py" || echo "$W/outils/traces_stream.py")" "$S" || exit 1
    done
    ( cd "$W" && find essai-1 essai-2 essai-3 -path '*/runs/*' -prune -o -type f -print0 | LC_ALL=C sort -z | xargs -0 sha256sum ) \
      > "$MESURE/empreintes-avant-notation.sha256" || exit 1
    for E in 1 2 3; do
      mkdir -p "$MESURE/essai-$E"; ( cd "$W/essai-$E" && tar --exclude=./runs -cf - . ) | tar -xf - -C "$MESURE/essai-$E"
      gzip -n "$MESURE/essai-$E"/traces/*-stream.jsonl || exit 1
    done; echo "TRACES VERSEES";;
  *) echo "étape inconnue" >&2; exit 1;;
esac
