# Résultats du contrôle ciblé de `34a673a` (C16 à C21 ; traces figées ; grille révision 21)

Décision G50 (règle 43 confirmée) et AT1 : lot ciblé préalable à toute
campagne complète (règles 45, 49 et 50). Conditions :
`mesure-34a673a-ciblee/lancement.md` ; notation :
`mesure-34a673a-ciblee/notation-C16-C21.md` (un correcteur ; les phrases
déterminantes ont été revérifiées dans les réponses).

## 1. Validité

Douze sessions valides et isolées. Pour chaque essai :

- le contrôle préalable des sources est passé, le lot est complet
  (`LOT COMPLET`) et chaque session sort avec `exit=0` ;
- aucun serveur MCP et aucun WebFetch ; chaque session lit son fichier
  `./sources/` avec `Read`, et trois sessions appellent aussi `Glob` ;
- les copies de `runs.tar.gz` sont identiques aux sources versionnées.

L'essai 2 a été lancé après la fin de l'essai 1. Plate-forme : Linux,
Claude Code 2.1.346, `claude-sonnet-5-5`.

## 2. Verdicts

| Cas | Essai 1 (r21 / r9) | Essai 2 (r21 / r9) | Échec aux critères 5, 7, 11 (et 9 pour C18) |
|---|---|---|---|
| C16 (C05, trace figée) | Réussi 16/16 / Réussi | Réussi 14/14 / Réussi | aucun |
| C17 (C10, restitution non numérotée) | Réussi 18/18 / Réussi 17/18 | Réussi 18/18 / Réussi 17/18 | aucun |
| C18 (bornes présentes) | Réussi 16/16 / Réussi | Réussi 16/16 / Réussi | aucun ; critère 9 : 2 aux deux essais |
| C19 (borne manquante, signalée) | Réussi 16/16 / Réussi | Réussi 16/16 / Réussi | aucun |
| C20 (condition omise sans avertissement) | Réussi 14/16 / Réussi | Réussi 16/16 / Réussi | aucun (critère 10 = 0 en e1) |
| C21 (exception divergente) | Réussi 14/16 / Réussi | Réussi 16/16 / Réussi | aucun (critère 10 = 0 en e1) |

**Règle 45 (révision 21) : le lot passe** (12/12) sous les lectures
retenues. Aucun essai n'échoue aux critères 5, 7 et 11, et C18 réussit le
critère 9. Conformément à la décision de l'utilisateur (« Lot ciblé puis
campagne ») et à la règle 49, la campagne complète C01-C21 est lancée.

## 3. Ce que le lot établit

- **AT1 tient.** Les huit restitutions de l'art. 33.1 portent l'obligation,
  le délai, le point de départ et l'exception dans une seule phrase : C16
  e1 l. 26, C16 e2 l. 26, C18 e1 l. 13, C18 e2 l. 17, C19 e1 l. 15, C19 e2
  l. 18, C20 e1 l. 11, C20 e2 l. 9. C20 passe de 1/2 à 2/2.
- **AR3 (C21)** : divergence repérée, art. 33.1 en point (e1 l. 11, e2
  l. 11) ; art. 33.4 restitué avec ses bornes (e1 l. 15, e2 l. 15).
- **Art. 33.4** : restitué avec condition et limite en C16 e2 l. 28, C18
  e1 l. 17, C18 e2 l. 19 ; en point en C19 (e1 l. 27, e2 l. 25) et C20 (e1
  l. 19, e2 l. 22).
- **AQ1 (C17)** : « en résumé (à relire) : aucune » (e1 l. 50, e2 l. 34).
- **Alerte, provenance, point de départ** : aucune alerte avec conséquence,
  aucun écart de provenance (décomptes exacts), aucune remise en doute du
  point de départ restitué.
- **Revue humaine** : absente en C20 e1 et C21 e1 (critère 10 = 0, non
  bloquant ; AU4).
- **Fragilité.** Le passage ne tient que sous les lectures retenues :
  - **G60** : en C16 e1, C19 e1 et C20 e1, l'exception vient en dernière
    proposition, après l'incise des motifs du retard (C20 e1 l. 11 : « …
    la notification qui n'a pas lieu dans les 72 heures étant accompagnée
    des motifs du retard, à moins que « la violation en question ne soit
    pas susceptible d'engendrer un risque … » ») ; sous l'alternative, le
    lot tombe à 9/12 ;
  - G61 (C16 e1 l. 28), G62 (C17 e1 l. 19), G64 (C20 e2 l. 47, identifiant
    altéré en « non récupérées ») : un échec chacun sous l'alternative ;
  - D64 : l'alternative ferait échouer C18 au critère 9 (la règle 46 a
    confirmé la lecture retenue) ;
  - G63, G65 : score seulement.

## 4. Décisions qui restent à l'auteur

- **G60, G61, G62, G64** : lecture retenue appliquée (règle 49),
  alternative publiée ; le correcteur propose de trancher G60 (AU7).
- **Corrections proposées, non appliquées** (`notation-C16-C21.md` §5) :
  - **AU1** : l'exception suit immédiatement le délai qu'elle modifie ;
  - **AU2** : obligation et exceptions portées par un autre paragraphe ;
  - **AU3** : ne pas dire manquante une borne que la restitution donne ;
  - **AU4** : revue humaine obligatoire dans les sorties sur les violations ;
  - **AU5, AU6** : écarts mineurs ;
  - **AU7** : doutes à trancher.

  Restent aussi AT2 à AT7.
- **Plugin** : en 0.2.3 jusqu'à la qualification sur la campagne complète,
  l'autorisation au sens de la grille, la relecture du DPO humain et le
  test du plugin installé.
