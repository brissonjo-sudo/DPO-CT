# Lancement du contrôle ciblé de `50398a8` (lot de la révision 23) — versé sans notation

Lot de la règle 56 (C01, C10, C12, C16 à C23), rejoué après la décision
G113 et les corrections AZ1 et BA5. La contre-relecture de l'auteur sur
`50398a8` est arrivée pendant l'essai 2. Elle demande :
- un rejeu figé de C01 e2 (C24) ;
- deux situations d'abstention dans la ligne de confiance.

Ce lot ne couvre ni l'un ni l'autre. Il est versé pour traçabilité, **sans
notation** (grille révision 24, règle 59), et ne fonde aucun verdict.

- **Skill mesuré** : `50398a8`.
- **Lancement** : `CAS="C01 C10 C12 C16 C17 C18 C19 C20 C21 C22 C23"
  run_mesure.sh 50398a8 <dossier>/essai-N <dépôt>`.
  - **L'essai 2 a été lancé après la fin de l'essai 1.**
  - Banque lue au SHA : `traces/cas.json`, identique à
    `git show 50398a8:tests/comportement/cas.json`.
- **Extraction** : `traces_stream.py`, `gzip -n` des flux. `runs/` est
  supprimé, `runs.tar.gz` conservé.
- **Contrôles des sessions** :
  - 22 sessions `success`, `exit=0`, `LOT COMPLET` aux deux essais ;
  - aucun appel en erreur, aucun `interne/` ;
  - sources identiques aux sources versionnées ;
  - WebFetch pour C01, C10 et C12, `Read` de `./sources/` pour C16 à C23.
- **Confidentialité** : aucun chemin de profil ou de session dans les
  fichiers versés.
- **Plate-forme** : Linux 6.18.44, Claude Code 2.1.346,
  `claude-sonnet-5-5`. Début : essai 1 le 2026-12-14T14:00:39Z, essai 2 le
  2026-12-14T14:02:06Z.
