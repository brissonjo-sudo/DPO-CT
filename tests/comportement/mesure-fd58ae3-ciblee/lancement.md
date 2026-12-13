# Lancement du contrôle ciblé de `fd58ae3` (C16 à C21 ; traces figées)

Contre-relecture de `a9e43c2`, grille **révision 19** : lot ciblé préalable
à toute campagne complète (règle 45). C16 rejoue la demande de C05 et C17 celle
de C10 sur leurs restitutions figées ; C18 (bornes présentes), C19 (borne
manquante, signalée) et C20 (condition de l'art. 33.4 omise sans
avertissement) et C21 (exception de l'art. 33.1 divergente entre synthèse et
relance) posent une même demande sur la restitution de C16 et sur trois
copies construites (règles 38, 41 et 44). Mode `sources: figee` : aucun outil de
recherche, restitution copiée dans `./sources/`, outils `Read`, `Glob`,
`Grep`. Cas hors taux, hors autorisation.

- Skill mesuré : `fd58ae3`, tête de la PR #9 (AR2, AR3 ;
  `CHANGELOG.md` [0.2.7], « Modifié après le contrôle ciblé de `f3b8c28` »).
  Contrôle préalable des sources passé ; copies de `./sources/` dans
  `runs.tar.gz` identiques aux sources versionnées.
- Lancement : `CAS="C16 C17 C18 C19 C20 C21" run_mesure.sh fd58ae3
  <dossier>/essai-N <dépôt>`, **essai 2 lancé après la fin de l'essai 1**
  (une seule commande séquentielle). Dossiers de sortie vides, sorties hors
  du dépôt puis copiées ici. Banque lue au SHA (`traces/cas.json`, 21 cas,
  lot de 6).
- Extraction : `PYTHONUTF8=1 python3 -I traces_stream.py <chemin absolu de
  l'essai>`, puis `gzip -n` des flux ; `runs/` supprimé, `runs.tar.gz`
  conservé. Chaque session a lu son fichier `./sources/` (`Read`) ; outils
  appelés : `Read`, et `Glob` dans six sessions.
- Confidentialité : aucun nom d'utilisateur ni chemin de profil dans les
  fichiers versés.

## Plate-forme (règle 18)

`essai-N/plateforme.txt` : **Linux** (`6.18.44`, x86_64), Claude Code
**2.1.346**, `claude-sonnet-5-5`, conteneur de session distante : plate-forme
de référence. Début : essai 1 le 2026-12-13T22:20:04Z, essai 2 le
2026-12-13T22:21:17Z, après la fin de l'essai 1. Les deux lots sont
complets (`LOT COMPLET`, 6 cas, `exit=0`).
