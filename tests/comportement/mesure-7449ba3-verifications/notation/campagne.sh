#!/usr/bin/env bash
# r = C14 à C33, un essai, skill seul ; a = dix cas, skill seul ; p = dix cas + C03 et C13 dans la copie du plugin. Deux files en même temps.
cd /d/mesures-dpo/v75 || exit 1; export DISABLE_AUTOUPDATER=1 PYTHON=python; SHA=$(cat sha.txt); N="C37 C38 C39 C40 C41 C42 C44 C45 C46 C47"
un() { local D=$1; shift; [ -d "$D" ] && grep -q 'LOT COMPLET' "$D/statut.txt" && return 0
env "$@" bash run_mesure.sh "$SHA" "$D" "/d/Projets IA/Projects/DPO-CT"; local c=$?; echo "$(date +%T) $D code $c : $(tail -1 "$D/statut.txt")"; return $c; }
seul() { un r/essai-1 SKILL_SHA=7449ba3 "CAS=$(seq -f 'C%g' -s ' ' 14 33)" || return 1; for e in 1 2 3; do un a/essai-$e SKILL_SHA=7449ba3 "CAS=$N" || return 1; done; }
greffe() { for e in 1 2 3; do un p/essai-$e PLUGIN_DIR=/d/mesures-dpo/v75/plugin "CAS=C03 C13 $N" || return 1; done; }
seul & A=$!; greffe & B=$!; wait $A; a=$?; wait $B; b=$?; [ $a -eq 0 ] && [ $b -eq 0 ] && echo CAMPAGNE COMPLETE || { echo ARRET; exit 1; }
