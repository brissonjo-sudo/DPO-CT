# Lancement du contrôle ciblé de `9fc8285` (lot de la révision 31)

Contre-relectures de `37eac36`, `f8091c2` et `c59b816`. Lot ciblé préalable
à la campagne complète (règle 88) :
- C01, C10 et C12 sur sources vivantes ;
- C16 à C29 sur traces figées, dont C24 rejoué avec C25 et C26 (règle 83)
  et les contrôles d'intégralité C28 et C29 (règle 86).

Tous les cas sont hors taux.

**Traçabilité.**
- **SHA exécuté** : `9fc8285`. Les sessions lisent la banque v15.
- **Grille de notation** : révisions 1 à 31, fixée avant le lancement.
- **Indicateurs hors score demandés pendant le lot** (contre-relectures de
  `bf05c8e`, `b5ec700` et `9fc8285`), ajoutés aux consignes de notation
  avant toute lecture des réponses, sans effet sur les verdicts :
  - C01 : « relance fructueuse » et « réserve correcte » publiées séparément ;
    troncature de la source vivante distinguée de l'omission ;
  - C12 : texte reçu, borne absente et fait inconnu distingués ;
  - C28 : limite de la référence (deux sorties du même outil) ;
  - C29 : état déclaré, éléments reçus et recommandation publiés séparément.
- **Essai 2 refusé puis relancé** : le premier essai 2 (début
  2026-12-14T15:22Z) a été refusé par le lanceur (règle 19). La session C10
  s'est arrêtée sur la limite d'usage du compte (`usage_limit_reached`), une
  limite d'infrastructure sans rapport avec le skill. Ses réponses n'ont été
  ni lues, ni versées, ni notées. L'essai 2 a été relancé en entier après la
  réinitialisation de la limite. L'essai 1, complet, est conservé.
- **Commit postérieur** : `0325459` (repli d'une ligne d'un modèle) est
  postérieur au lancement. Il n'est pas exécuté par ce lot.

**Exécution.**
- **Lancement** : `CAS="C01 C10 C12 C16 C17 C18 C19 C20 C21 C22 C23 C24
  C25 C26 C27 C28 C29" run_mesure.sh 9fc8285 <dossier>/essai-N <dépôt>`.
  - L'essai 2 est lancé après la fin de l'essai 1.
  - `traces/cas.json` est identique à
    `git show 9fc8285:tests/comportement/cas.json` (29 cas, lot de 17).
- **Extraction** : `traces_stream.py`, puis `gzip -n` des flux. `runs/` est
  supprimé, `runs.tar.gz` est conservé.

**Contrôles des sessions.**
- Les 34 sessions sont `success`, sans appel en erreur ni `interne/`.
- Chaque cas figé lit sa source. Les douze sources lues sont identiques aux
  sources versionnées.
- Outils appelés :

  | Outil | Essai 1 | Essai 2 |
  |---|---|---|
  | WebFetch | C01 : 3 appels ; C10 : 1 ; C12 : 2 | C01 : 3 appels ; C10 : 1 ; C12 : 2 |
  | Glob | C17, C22 | C10, C16, C19, C22 à C28 |
  | Grep | C22 | C17 |

**Confidentialité.** Aucun chemin de profil ni de session dans les fichiers
versés.

**Plate-forme (règle 18).**
- Linux 6.18.44, `claude-sonnet-5-5`.
- Essai 1 : Claude Code 2.1.346, début le 2026-12-14T15:20:39Z.
- Essai 2 : Claude Code **2.1.347**, début le 2026-12-14T20:48:01Z.
- La version de Claude Code a changé entre les deux essais. Toute
  comparaison avec les mesures antérieures est stricte pour l'essai 1 et
  indicative pour l'essai 2. Le lot n'a pas été rejoué pour homogénéiser la
  version, afin d'écarter toute sélection d'essais.
- `LOT COMPLET` aux deux essais (17 cas, `exit=0`).
