# Lancement de la mesure ciblée de `2862a6a`

Mesure ciblée demandée par la contre-relecture de `49d0b83` (P2) : C10, C13
et C14 seulement, deux essais isolés par cas, grille **révision 8**
(`../grille.md`). Un lot restreint ne donne pas de taux sur 12 (règle 17).

- Skill mesuré : `2862a6a`, qui applique P1 (contre-exemple de `SKILL.md`
  §5.3 sans la tournure fautive restituée par C13) et P2 (lanceur, cas C14).
- Lancement : `CAS="C10 C13 C14" run_mesure.sh 2862a6a <dossier>/essai-N
  <dépôt>`, deux fois en parallèle, sorties hors du dépôt puis copiées ici.
  La banque est lue au SHA mesuré (`traces/cas.json`).
- Extraction : `PYTHONUTF8=1 python3 traces_stream.py <essai>`, puis
  `gzip -n` des flux ; `runs/` supprimé, `runs.tar.gz` conservé.
- Confidentialité : aucun fichier ne contient de nom d'utilisateur ni de
  chemin de profil personnel.

## Plate-forme

`essai-N/plateforme.txt` : **Linux** (`6.18.44`, x86_64), Claude Code
**2.1.346**, conteneur de session distante, modèle `claude-sonnet-5-5`.
Même plate-forme et même version que la mesure de `1e5e6d2` : la
comparaison de C10 et C13 avec elle est **stricte** (règle 17) ; avec les
mesures sous Windows, indicative.

## Statut

Essais 1 et 2 : 3 sessions sur 3 chacun, `exit=0`, contrôle du lot :
`LOT COMPLET`. C10 reçoit `Read, Glob, Grep, WebFetch` ; C13 et C14
`Read, Glob, Grep` et leur seul fichier de `./sources/`.

## Incidents

Aucun.

## Correction après notation

Le correcteur a relevé (AD7) que `traces_stream.py`, lancé avec un chemin
relatif, laissait dans `traces/Cxx.json` et `outils/Cxx-outils.md` un
préfixe de chemin temporaire du conteneur (sans nom d'utilisateur). Le
préfixe a été remplacé par `./` dans ces fichiers après la notation (les
empreintes portent sur les textes restitués, non sur ces chemins) et
`traces_stream.py` calcule désormais le dossier de mesure en chemin absolu.
