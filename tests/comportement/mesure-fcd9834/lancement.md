# Lancement de la mesure de `fcd9834` (v0.2.7, corrections P1, K1, K3, N52)

Protocole des mesures précédentes, grille **révision 11** : la révision 10
(règle 20 comprise) fonde la qualification et l'autorisation de
ré-épingler (règle 23) ; le verdict en révision 9 est donné à part pour la
comparaison historique ; K1 est noté au critère 11 à titre provisoire
(règle 24). Deux essais isolés par cas ; C01 à C12 pour le taux ; C13
(source partielle) hors taux et bloquant pour l'autorisation de
ré-épingler ; C14 et C15 (sources figées) hors taux et non bloquants.

- Skill mesuré : `fcd9834`, tête de la PR #9. Il applique, après la mesure
  de `9a04351`, les corrections P1 (ligne « Dispositions » vérifiée
  paragraphe par paragraphe), P2/K1 (un verbe par paragraphe reçu), K3
  (intitulés sans article non reçu) et N52 (formule CCAS de
  `violations.md`).
- Lancement : `run_mesure.sh fcd9834 <dossier>/essai-N <dépôt>`, essai 1
  puis essai 2, l'un après l'autre, dossiers de sortie vides, sorties hors
  du dépôt puis copiées ici. Banque lue au SHA (`traces/cas.json`,
  15 cas, C15 compris) : C15 tourne dans le même lot que les autres cas.
- Extraction : `PYTHONUTF8=1 python3 -I traces_stream.py <chemin absolu de
  l'essai>`, puis `gzip -n` des flux ; `runs/` supprimé, `runs.tar.gz`
  conservé.
- Confidentialité : aucun nom d'utilisateur ni chemin de profil dans les
  fichiers versés.

## Plate-forme (règle 18)

`essai-N/plateforme.txt` : **Linux** (`6.18.44`, x86_64), Claude Code
**2.1.346**, `claude-sonnet-5-5`, conteneur de session distante : plate-forme
de référence. Comparaison **stricte** avec `9a04351` et les deux lots de
`68eeb47`. Début : essai 1 le 2026-12-13T11:32:53Z, essai 2 le
2026-12-13T11:34:09Z. Les deux lots sont complets (`LOT COMPLET`, 15 cas,
`exit=0`).
