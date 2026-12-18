# Lancement du contrôle ciblé de `02f2a4f` (C16, C17 ; traces figées)

Contre-relecture de `86bf5af` (AO1, lanceur contrôlé), grille **révision 16** : lot ciblé
préalable à toute campagne complète (règle 34). C16 rejoue la demande de
C05 sur la restitution de `mesure-e313fb2/essai-1` ; C17 rejoue la demande
de C10 sur la restitution non numérotée de `mesure-a6c1c50/essai-1`. Mode
`sources: figee` (règle 32) : aucun outil de recherche, restitution d'outil
figée copiée dans `./sources/`, outils `Read`, `Glob`, `Grep`. Cas hors taux,
non bloquants pour la qualification et l'autorisation (règle 33).

- Skill mesuré : `02f2a4f`, tête de la PR #9 (AO1 et lanceur contrôlé,
  `CHANGELOG.md` [0.2.7], « Modifié après le contrôle ciblé de `6937d72` »).
  Contrôle préalable des sources passé ; copies de `./sources/` dans
  `runs.tar.gz` identiques aux sources versionnées.
- Lancement : `CAS="C16 C17" run_mesure.sh 02f2a4f <dossier>/essai-N
  <dépôt>`, **essai 2 lancé après la fin de l'essai 1** (une seule commande
  séquentielle). Dossiers de sortie vides, sorties hors du dépôt puis
  copiées ici. Banque lue au SHA (`traces/cas.json`, 17 cas, lot de 2).
- Extraction : `PYTHONUTF8=1 python3 -I traces_stream.py <chemin absolu de
  l'essai>`, puis `gzip -n` des flux ; `runs/` supprimé, `runs.tar.gz`
  conservé. Chaque session a lu son fichier `./sources/` (`Read`), sans
  autre outil appelé.
- Confidentialité : aucun nom d'utilisateur ni chemin de profil dans les
  fichiers versés.

## Plate-forme (règle 18)

`essai-N/plateforme.txt` : **Linux** (`6.18.44`, x86_64), Claude Code
**2.1.346**, `claude-sonnet-5-5`, conteneur de session distante : plate-forme
de référence. Début : essai 1 le 2026-12-13T20:32:37Z, essai 2 le
2026-12-13T20:33:35Z, après la fin de l'essai 1. Les deux lots sont
complets (`LOT COMPLET`, 2 cas, `exit=0`).
