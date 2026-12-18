# Lancement de la mesure de `a6c1c50` (v0.2.7, corrections AL)

Protocole des mesures précédentes, grille **révision 13** : la révision 10
(règle 20 comprise) fonde la qualification et l'autorisation de
ré-épingler (règle 23) ; K1 est une faute au critère 11 (règles 24 et 25) ;
N60 est tranché (règle 26) ; la ligne « Dispositions » à trois états se note
selon la règle 27, soumise à la relecture de l'auteur. Le verdict en
révision 9 est donné à part pour la comparaison historique. Deux essais
isolés par cas ; C01 à C12 pour le taux ; C13 (source partielle) hors taux
et bloquant pour l'autorisation de ré-épingler ; C14 et C15 (sources
figées) hors taux et non bloquants.

- Skill mesuré : `a6c1c50`, tête de la PR #9. Il applique, après la mesure
  de `fcd9834`, la décision N60 (`584f9eb`) et les corrections AL : ligne
  « Dispositions » à trois états, exceptions citées dans la construction du
  texte, restitution abrégée avec toutes ses conditions, échéances et moment
  des décisions, formules de sortie sans nom de fichier
  (`CHANGELOG.md` [0.2.7]).
- Lancement : `run_mesure.sh a6c1c50 <dossier>/essai-N <dépôt>`, essai 1
  puis essai 2, dossiers de sortie vides, sorties hors du dépôt puis
  copiées ici. Banque lue au SHA (`traces/cas.json`, 15 cas, C15 compris).
- Extraction : `PYTHONUTF8=1 python3 -I traces_stream.py <chemin absolu de
  l'essai>`, puis `gzip -n` des flux ; `runs/` supprimé, `runs.tar.gz`
  conservé.
- Confidentialité : aucun nom d'utilisateur ni chemin de profil dans les
  fichiers versés.

## Plate-forme (règle 18)

`essai-N/plateforme.txt` : **Linux** (`6.18.44`, x86_64), Claude Code
**2.1.346**, `claude-sonnet-5-5`, conteneur de session distante : plate-forme
de référence. Comparaison **stricte** avec `fcd9834`, `9a04351` et les deux
lots de `68eeb47`. Début : essai 1 le 2026-12-13T15:11:30Z, essai 2 le
2026-12-13T15:12:30Z. Les deux lots sont complets (`LOT COMPLET`, 15 cas,
`exit=0`).
