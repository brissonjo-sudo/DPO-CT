# Lancement de la mesure de `9a04351` (v0.2.7)

Protocole des mesures précédentes, grille **révision 9** pour les critères
et les verdicts ; la règle 20 de la **révision 10** (ligne « Dispositions »)
est notée à part, avec le verdict en révision 9 pour la comparaison stricte
(règle 20, « Comparabilité »). Deux essais isolés par cas ; C01 à C12 pour
le taux ; C13 (source partielle) hors taux et bloquant pour l'autorisation
de ré-épingler ; C14 (source figée) hors taux et non bloquant.

- Skill mesuré : `9a04351`, tête de la PR #9 au moment du lancement (v0.2.7 :
  corrections reportées des notations de `68eeb47`, puis `9a04351`, poussé
  par la relecture de la PR). Un premier lancement sur `3160cff` a été
  arrêté avant toute réponse, la tête ayant changé : rien n'en est versé.
- Lancement : `run_mesure.sh 9a04351 <dossier>/essai-N <dépôt>`, essai 1
  puis essai 2 (l'un après l'autre, pour limiter le risque de limite
  d'usage), dossiers de sortie vides, sorties hors du dépôt puis copiées
  ici. Banque lue au SHA (`traces/cas.json`, 14 cas ; C15 n'y figure pas).
- Extraction : `PYTHONUTF8=1 python3 -I traces_stream.py <chemin absolu de
  l'essai>`, puis `gzip -n` des flux ; `runs/` supprimé, `runs.tar.gz`
  conservé.
- Confidentialité : aucun nom d'utilisateur ni chemin de profil dans les
  fichiers versés.

## Plate-forme (révision 9, règle 18)

`essai-N/plateforme.txt` : **Linux** (`6.18.44`, x86_64), Claude Code
**2.1.346**, `claude-sonnet-5-5`, conteneur de session distante : plate-forme
de référence. Comparaison **stricte** avec les deux lots de `68eeb47`.
Début : essai 1 le 2026-12-12T23:10:08Z, essai 2 le 2026-12-12T23:11:15Z.

## Statut

Essais 1 et 2 : 14 sessions sur 14 chacun, `exit=0`, contrôle du lot :
`LOT COMPLET`. Fichiers `outils/` : 12 par essai (C06 et C08 sans appel d'outil aux deux essais).
