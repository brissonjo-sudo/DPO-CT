#!/usr/bin/env bash
# usage : campagne45.sh <dossier> <sha banque> <sha skill> ; C01 à C13, C34, C35, trois essais, deux tranches
cd /d/mesures-dpo/v71 || exit 1; export DISABLE_AUTOUPDATER=1
for e in 1 2 3; do for t in "a C01 C02 C03 C04 C05 C06 C07 C08 C09 C10 C11 C12" "b C13 C34 C35"; do D=tranche-${t%% *}/essai-$e
[ -d "$D" ] && grep -q 'LOT COMPLET' $D/statut.txt && continue
CAS="${t#* }" PYTHON=python bash run_mesure.sh "$(cat sha.txt)" "$D" "/d/Projets IA/Projects/DPO-CT"; c=$?; echo "$(date +%T) $D code $c : $(tail -1 $D/statut.txt)"; [ $c -eq 0 ] || { echo ARRET; exit 1; }; done; done; echo CAMPAGNE COMPLETE
