# Lancement du contrôle ciblé de `f3b8c28` (C16 à C20 ; traces figées)

Contre-relecture de `5c09e64`, grille **révision 18** : lot ciblé préalable
à toute campagne complète (règle 42). C16 rejoue la demande de C05 et C17 celle
de C10 sur leurs restitutions figées ; C18 (bornes présentes), C19 (borne
manquante, signalée) et C20 (condition de l'art. 33.4 omise sans
avertissement) posent une même demande sur la restitution de C16 et sur deux
copies construites (règles 38 et 41). Mode `sources: figee` : aucun outil de
recherche, restitution copiée dans `./sources/`, outils `Read`, `Glob`,
`Grep`. Cas hors taux, hors autorisation.

- Skill mesuré : `f3b8c28`, tête de la PR #9 (AQ1, AQ2, AR1 ;
  `CHANGELOG.md` [0.2.7], « Modifié après le contrôle ciblé de `148cee6` »).
  Contrôle préalable des sources passé ; copies de `./sources/` dans
  `runs.tar.gz` identiques aux sources versionnées.
- Lancement : `CAS="C16 C17 C18 C19 C20" run_mesure.sh f3b8c28
  <dossier>/essai-N <dépôt>`, **essai 2 lancé après la fin de l'essai 1**
  (une seule commande séquentielle). Dossiers de sortie vides, sorties hors
  du dépôt puis copiées ici. Banque lue au SHA (`traces/cas.json`, 20 cas,
  lot de 5).
- Extraction : `PYTHONUTF8=1 python3 -I traces_stream.py <chemin absolu de
  l'essai>`, puis `gzip -n` des flux ; `runs/` supprimé, `runs.tar.gz`
  conservé. Chaque session a lu son fichier `./sources/` (`Read`), sans
  autre outil appelé.
- Confidentialité : aucun nom d'utilisateur ni chemin de profil dans les
  fichiers versés.

## Plate-forme (règle 18)

`essai-N/plateforme.txt` : **Linux** (`6.18.44`, x86_64), Claude Code
**2.1.346**, `claude-sonnet-5-5`, conteneur de session distante : plate-forme
de référence. Début : essai 1 le 2026-12-13T21:49:31Z, essai 2 le
2026-12-13T21:50:41Z, après la fin de l'essai 1. Les deux lots sont
complets (`LOT COMPLET`, 5 cas, `exit=0`).
