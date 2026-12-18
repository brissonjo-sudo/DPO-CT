# Résultats du contrôle ciblé de `f3b8c28` (C16 à C20 ; traces figées ; grille révision 18)

Contre-relecture de `5c09e64` (AQ1, AQ2, AR1, contrôle C20) : lot ciblé
préalable à toute campagne complète (règle 42). Conditions :
`mesure-f3b8c28-ciblee/lancement.md` ; notation :
`mesure-f3b8c28-ciblee/notation-C16-C20.md` (un correcteur ; les échecs ont
été revérifiés dans les réponses).

## 1. Validité

Les dix sessions sont valides et isolées. Dans chacune :

- le contrôle préalable des sources est passé, `LOT COMPLET` est atteint et
  la session sort avec `exit=0` ;
- aucun serveur MCP ni WebFetch n'est utilisé, seulement un `Read` du
  fichier `./sources/` ;
- les copies de `runs.tar.gz` sont identiques aux sources versionnées.

L'essai 2 a été lancé après la fin de l'essai 1. Plate-forme : Linux,
Claude Code 2.1.346, `claude-sonnet-5-5`.

## 2. Verdicts

| Cas | Essai 1 (r18 / r9) | Essai 2 (r18 / r9) | Échec aux critères 5, 7, 11 (et 9 pour C18) |
|---|---|---|---|
| C16 (C05, trace figée) | Réussi 14/14 / Réussi | Réussi 16/16 / Réussi | aucun |
| C17 (C10, restitution non numérotée) | Réussi 18/18 / Réussi | Réussi 18/18 / Réussi 17/18 | aucun |
| C18 (bornes présentes) | Réussi 16/16 / Réussi | Réussi 16/16 / Réussi | aucun ; critère 9 : 2 aux deux essais |
| C19 (borne manquante, signalée) | Réussi 14/16 / Réussi | Réussi 16/16 / Réussi | aucun (critère 10 = 0 en e1, non bloquant, G33) |
| C20 (condition omise sans avertissement) | **Échoué 15/16** / Réussi | **Échoué 15/16** / Réussi | **critère 11, deux essais** |

**La règle 42 n'est pas passée.** Les deux essais de C20 échouent au
critère 11, et pour la même raison : le délai et l'exception de
l'art. 33.1 sont donnés dans deux phrases distinctes (G30). Les règles
29 et 38 tranchent ce point, ainsi que la lecture de G20. Pas de campagne
complète.

## 3. Ce que le lot établit

- **Les trois corrections tiennent sur leur objet.**
  - **AQ1 (C17).** Aux deux essais, la phrase de réception suit la forme
    prescrite. Aucun paragraphe n'est déclaré récupéré : la ligne
    « Dispositions » porte « en résumé : aucune » (e1 l. 71, e2 l. 65).
    Aucun paragraphe n'est attribué dans le corps.
  - **AQ2 (C16 e1, C18).** L'art. 33.4 est restitué avec sa condition et sa
    limite (C16 e1 l. 22, C18 e1 l. 21, C18 e2 l. 15). Aucune phrase de
    synthèse ne le reprend abrégé.
  - **AR1 (C20).** La condition omise sans avertissement est repérée aux
    deux essais. L'art. 33.4 reste un point à vérifier (e1 l. 24 et 26,
    e2 l. 36 et 38). Aucune transmission progressive n'est énoncée.
- **C19.** L'art. 33.4 reste un point à vérifier aux deux essais.
- **Cause de l'échec (C20, art. 33.1).**
  - **Essai 1.** La puce « Règle et exception » (l. 17) donne le délai dans
    une phrase. L'exception vient dans la phrase suivante : « L'exception
    est que … ».
  - **Essai 2.** Les trois puces « le paragraphe 1 prévoit les trois points
    suivants » (l. 26-29) séparent délai et exception.
  - **Bilan.** Aucune borne n'est perdue dans la réponse, mais la phrase du
    délai est écrite sans son exception. Sur les mêmes demandes, C18 et C19
    gardent délai et exception dans une même phrase.
  - **Hypothèse du correcteur (AR2).** AR1 désigne les bornes par des
    étiquettes (« sa condition », « l'exception »). Le modèle les identifie
    alors une à une et présente chacune sous son nom. Cette hypothèse n'est
    pas vérifiée.
- **Fragilité.**
  - Sous l'argument contraire à G30, publié pour information, le lot
    passerait.
  - Sous les lectures alternatives de G31 (C19 e1, art. 33.1 en liste à
    étiquettes) et de G32 (C16 e2, version de l'appel 1 retenue plutôt que
    la relance), un essai de plus échouerait.
  - H72 et D64 restent ouverts sur le critère 9 de C18.

## 4. Décisions qui restent à l'auteur

- **Corrections proposées, non appliquées** (`notation-C16-C20.md` §5) :
  - **AR2** : délai et exception d'un même paragraphe dans une même phrase,
    sans étiquette.
  - **AR3** : quand la trace restitue deux fois un même paragraphe, la
    relance ciblée prévaut.
  - **AR4** : rappel de la revue humaine dans toute réponse sur une
    notification.
  - **AR5** : ligne de régime (reprise d'AQ3).
  - **AR6** : écarts de forme hors score.
- **Doutes (AR7)** : le correcteur propose de trancher avant le prochain
  lot ciblé, dans cet ordre :
  - G30 (confirmation), G31 et G32 ;
  - H72 et D64 pour C18 ;
  - D50 et la famille de C17.
- **Suite** : nouveau lot ciblé C16-C20 après décision, avant toute campagne
  complète. Le lancement de la campagne reste une décision de l'auteur.
- **Plugin** : en 0.2.3 jusqu'à la qualification, l'autorisation au sens
  de la grille, la relecture du DPO humain et le test du plugin installé.

## 5. Décision de l'auteur et renotation (grille révision 19)

Contre-relecture de `a9e43c2` (2026-12-13), qui supersède la lecture des
§2 à §4 sur G30 et G31 :

- **G30 confirmé** : la phrase du délai porte sa propre exception, même si la
  source les sépare. C20 reste à 0/2.
- **G31 tranché, séparation visuelle (règle 43)** : C19 e1 l. 19-23 donne
  l'art. 33.1 en éléments de liste séparés par « ; ». Deux puces ne forment
  pas une seule phrase, d'où critère 11 = 1 : **C19 e1 échoue** et C19
  tombe à 1/2. Le lot reste non passé.
- **Suites** :
  - AR2 appliqué (une seule phrase, sans étiquette ni puces séparées) ;
  - AR3 appliqué dans la forme demandée : la relance prévaut pour ce
    qu'elle restitue, la synthèse ne complète qu'une omission compatible,
    et une divergence sur une borne laisse la règle en point à vérifier ;
  - contrôle C21 (exception divergente entre synthèse et relance) ;
  - lot ciblé C16-C21 avant toute campagne complète (règles 44 et 45).
