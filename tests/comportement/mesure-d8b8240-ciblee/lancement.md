# Lancement du contrôle ciblé de `d8b8240` (lot de la révision 24)

Contre-relectures de `50398a8` et de `d8b8240`, grille **révision 24** :
lot ciblé préalable à la campagne complète (règle 59). Il comprend :
- C01, C10 et C12, sur sources vivantes (WebFetch) ;
- C16 à C23, sur traces figées ;
- **C24**, rejeu figé de C01 e2 de `13a994b` (règle 57).

Les lignes de confiance de C17, C19 et C23 se contrôlent selon la règle 58.
Tous les cas du lot sont hors taux.

- **Skill mesuré** : `d8b8240`, tête de la PR #9. Il comprend :
  - AZ1 et BA5 ;
  - le rattachement non confirmé, qui donne une liste non exhaustive ;
  - deux situations d'abstention ;

  détaillés dans `CHANGELOG.md` [0.2.7].
- **Lancement** : `CAS="C01 C10 C12 C16 C17 C18 C19 C20 C21 C22 C23 C24"
  run_mesure.sh d8b8240 <dossier>/essai-N <dépôt>`.
  - **L'essai 2 est lancé après la fin de l'essai 1.**
  - La banque est lue au SHA : `traces/cas.json` (24 cas, lot de 12),
    identique à `git show d8b8240:tests/comportement/cas.json`.
- **Extraction** : `PYTHONUTF8=1 python3 -I traces_stream.py`, puis
  `gzip -n` des flux. `runs/` est supprimé, `runs.tar.gz` conservé.
- **Contrôles des sessions** :
  - 24 sessions `success`, `is_error: false`, aucun appel en erreur,
    aucun `interne/` ;
  - copies de `./sources/` identiques aux sources versionnées.
- **Outils appelés** :

  | Outil | Essai 1 | Essai 2 |
  |---|---|---|
  | WebFetch, C01 | 2 appels | 3 appels |
  | WebFetch, C10 | 1 appel | 1 appel |
  | WebFetch, C12 | 2 appels | 2 appels |
  | Glob | C18, C21 | C10, C17 |
  | Grep | C23 | C10, C16, C22 |

  Chaque session à trace figée lit son fichier `./sources/` avec `Read`.
- **Confidentialité** : aucun chemin de profil ou de session dans les
  fichiers versés.

## Plate-forme (règle 18)

- **Linux** (`6.18.44`, x86_64), Claude Code **2.1.346**,
  `claude-sonnet-5-5` : plate-forme de référence.
- Début : essai 1 le 2026-12-14T14:04:18Z ; essai 2 le
  2026-12-14T14:05:49Z, après la fin de l'essai 1.
- Les deux lots sont complets (`LOT COMPLET`, 12 cas, `exit=0`).
