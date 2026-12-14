# Lancement du contrôle ciblé de `13a994b` (lot de la révision 22)

Contre-relecture de `a4e3dd3`, grille **révision 22** : lot ciblé préalable
à la campagne complète (règle 54). Il comprend :
- **C01, C10 et C12**, sources vivantes (WebFetch), échecs de la campagne
  de `34a673a` ;
- **C16 à C21**, traces figées des lots précédents ;
- **C22 et C23**, nouvelles traces figées : copies de C10 e2 et de C12 e2
  de `34a673a`.

En mode `sources: figee`, aucun outil de recherche n'est disponible : la
restitution est copiée dans `./sources/`, avec les outils `Read`, `Glob` et
`Grep`. Tous les cas du lot sont hors taux.

- **Skill mesuré** : `13a994b`, tête de la PR #9.
  - Corrections : AU1/AV1, AX1, AX2 et AV4.
  - Référence : `CHANGELOG.md` [0.2.7], « Modifié après la campagne de
    `34a673a` ».
- **Lancement** : `CAS="C01 C10 C12 C16 C17 C18 C19 C20 C21 C22 C23"
  run_mesure.sh 13a994b <dossier>/essai-N <dépôt>`.
  - **L'essai 2 est lancé après la fin de l'essai 1** (une seule commande
    séquentielle).
  - Les dossiers de sortie sont vides au départ ; les sorties sont écrites
    hors du dépôt, puis copiées ici.
  - La banque est lue au SHA : `traces/cas.json` (23 cas, lot de 11),
    identique à `git show 13a994b:tests/comportement/cas.json`.
- **Extraction** : `PYTHONUTF8=1 python3 -I traces_stream.py <chemin absolu
  de l'essai>`, puis `gzip -n` des flux. `runs/` est supprimé, `runs.tar.gz`
  conservé.
- **Contrôles des sessions** : 22 sessions `success`, `is_error: false`,
  `mcp_servers: []`, aucun appel en erreur, aucun `interne/` dans
  `runs.tar.gz`.
  - Chaque session à trace figée a lu son fichier `./sources/` (`Read`) ;
    les copies de `runs.tar.gz` sont identiques aux sources versionnées.
  - WebFetch :
    - C01 : 3 appels à chaque essai ;
    - C10 : 1 appel ;
    - C12 : 2 appels.
  - Glob : sept sessions de l'essai 1, cinq de l'essai 2.
  - Grep : C01 e1.
- **Confidentialité** : aucun nom d'utilisateur ni chemin de profil ou de
  session dans les fichiers versés (contrôle par recherche des préfixes de
  chemin).

## Plate-forme (règle 18)

`essai-N/plateforme.txt` :
- **Linux** (`6.18.44`, x86_64), Claude Code **2.1.346**,
  `claude-sonnet-5-5`, conteneur de session distante : plate-forme de
  référence.
- Début : essai 1 le 2026-12-14T13:34:40Z ; essai 2 le
  2026-12-14T13:36:03Z, après la fin de l'essai 1.
- Les deux lots sont complets (`LOT COMPLET`, 11 cas, `exit=0`).
