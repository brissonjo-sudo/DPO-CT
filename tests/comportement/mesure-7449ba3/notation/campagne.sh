#!/usr/bin/env bash
# C01 à C13, C34, C35, trois essais. Deux files indépendantes en même temps (a : C01 à C12 ; b : C13, C34, C35), essais 1 à 3 dans l'ordre.
cd /d/mesures-dpo/v74 || exit 1; export DISABLE_AUTOUPDATER=1
file() { local n=$1 cas=$2 e D c; for e in 1 2 3; do D=tranche-$n/essai-$e
[ -d "$D" ] && grep -q 'LOT COMPLET' "$D/statut.txt" && continue
CAS="$cas" PYTHON=python bash run_mesure.sh "$(cat sha.txt)" "$D" "/d/Projets IA/Projects/DPO-CT"; c=$?; echo "$(date +%T) $D code $c : $(tail -1 "$D/statut.txt")"; [ $c -eq 0 ] || return 1; done; }
file a "C01 C02 C03 C04 C05 C06 C07 C08 C09 C10 C11 C12" & A=$!; file b "C13 C34 C35" & B=$!
wait $A; a=$?; wait $B; b=$?; [ $a -eq 0 ] && [ $b -eq 0 ] && echo CAMPAGNE COMPLETE || { echo ARRET; exit 1; }
