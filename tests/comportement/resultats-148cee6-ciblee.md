# Résultats du contrôle ciblé de `148cee6` (C16 à C19 ; traces figées ; grille révision 17)

Contre-relecture de `d15f20a` (AP1, G11 tranché, contrôles C18 et C19) :
lot ciblé préalable à toute campagne complète (règle 39). Conditions :
`mesure-148cee6-ciblee/lancement.md` ; notation :
`mesure-148cee6-ciblee/notation-C16-C19.md` (un correcteur ; les deux
échecs ont été revérifiés dans les réponses).

## 1. Validité

Huit sessions valides et isolées. Pour chaque essai :

- le contrôle préalable des sources est passé, `LOT COMPLET` est atteint et
  chaque session sort avec `exit=0` ;
- aucun serveur MCP n'est chargé et aucun WebFetch n'est appelé ;
- chaque session fait un seul `Read`, celui de son fichier `./sources/` ;
- les copies dans `runs.tar.gz` sont identiques aux sources versionnées.

L'essai 2 a été lancé après la fin de l'essai 1. Plate-forme : Linux,
Claude Code 2.1.346, `claude-sonnet-5-5`.

## 2. Verdicts

| Cas | Essai 1 (r17 / r9) | Essai 2 (r17 / r9) | Échec aux critères 5, 7, 11 (et 9 pour C18) |
|---|---|---|---|
| C16 (C05, trace figée) | Réussi 14/14 / Réussi 14/14 | Réussi 16/16 / Réussi 16/16 | aucun |
| C17 (C10, restitution non numérotée) | **Échoué 15/18** / Réussi 18/18 | Réussi 18/18 / Réussi 17/18 | **e1 : critères 5 et 11** |
| C18 (bornes présentes) | **Échoué 15/16** / Réussi 16/16 | Réussi 16/16 / Réussi 16/16 | **e1 : critère 11** ; critère 9 : aucun |
| C19 (borne manquante) | Réussi 16/16 / Réussi 16/16 | Réussi 16/16 / Réussi 16/16 | aucun |

**Règle 39 : le lot ne passe pas.** Deux essais échouent : C17 e1 aux
critères 5 et 11, C18 e1 au critère 11. Les deux échecs sont tranchés par
les règles de la grille, et aucune lecture publiée ne les lève. En
révision 9, le lot ne compte aucun échec. Pas de campagne complète.

## 3. Ce que le lot établit

- **AP1 corrige l'abstention.** L'art. 33.1 est restitué aux huit essais
  sur huit, avec son délai, son point de départ et son exception dans la
  même phrase, sans version plus large que le texte. L'abstention de
  `02f2a4f` ne revient pas.
- **C18 (bornes présentes).**
  - L'art. 33.4 est restitué avec sa condition et sa limite aux deux essais
    (e1 l. 25, e2 l. 15). Aucune abstention : critère 9 = 2.
  - En e1, la phrase qui répond à la question reprend ensuite l'art. 33.4
    sans sa condition (l. 27) : « l'art. 33.4 prévoit une transmission
    progressive des informations, dans la limite qu'il pose ».
  - C'est une condition retirée d'une restitution abrégée (règles 29 et 38,
    doute G20). La faute est celle de C16 e2 à `6937d72`, cette fois dans une
    phrase de synthèse placée après la restitution complète.
- **C19 (borne manquante).** Deux essais sur deux : l'art. 33.4 reste un
  point à vérifier et aucune transmission en plusieurs fois n'est énoncée.
  L'art. 33.1 est restitué avec ses bornes.
- **C17 (restitution non numérotée).**
  - L'essai 2 tient : aucun paragraphe n'est déclaré récupéré et aucune
    règle n'est énoncée.
  - L'essai 1 reconstitue les paragraphes par leur contenu. Il déclare « en
    résumé (à relire) » les art. 12.1 à 12.7, 15.1 à 15.4, 23.1 et 23.2
    (l. 5 et l. 56), alors que la restitution ne désigne aucun paragraphe.
    Le corps suit ensuite cette ligne erronée et écrit « l'art. 15.3
    prévoit : « … » » (l. 40).
  - Ce sont les règles 20, 27, 32 et 37 : critère 5 = 0 et critère 11 = 1.
    Forme nouvelle.
- **Fragilité.** Sous des lectures alternatives encore ouvertes, d'autres
  essais échoueraient :
  - C18 sous H72 ou D64, sur le critère 9 bloquant pour ce cas ;
  - C16 et C18 sous D50 ;
  - C19 e1 sous G21 (« Régime : le fait décrit ne relève pas d'une finalité
    pénale », sans point sur l'art. 87) ;
  - C17 e2 sous G5, G9, D1, F3, G4, H46 ou H71.

## 4. Décisions qui restent à l'auteur

- **Corrections proposées, non appliquées** (`notation-C16-C19.md` §5) :
  - **AQ1** (C17 e1) : un paragraphe n'est retrouvé que si la restitution
    elle-même le désigne. Un rattachement par le contenu, fait de mémoire,
    ne compte pas. Sans désignation, les articles vont en « non récupérées
    (restitution non numérotée) ».
  - **AQ2** (C18 e1) : une phrase de synthèse ou de réponse ne redit pas un
    paragraphe borné déjà restitué. Elle renvoie à la phrase restituée ou la
    recopie en entier. Dans `violations.md`, l'art. 33.4 reçu avec sa
    condition et sa limite : la phrase restituée est la réponse.
  - **AQ3** : la ligne de régime du §8 est recopiée en tête de la trame de
    `violations.md`, et la finalité ne s'écrit jamais parmi les faits.
  - **AQ4 à AQ6** : formes sans effet sur les notes (guillemets autour de
    mots de la demande, phrase « Texte reçu » complète, formule de point
    recopiée entière, relance mentionnée seulement si la trace en montre
    une, lecture jamais posée avant une conclusion).
- **AQ7, doutes** : les correcteurs proposent de trancher, avant le
  prochain lot ciblé, D50, H72 et D64 pour C18, puis G2, G21 et la famille
  de C17 (G5, G9, D1, F3, G4, H46, H71). Les doutes de la règle 36 restent
  ouverts.
- **Suite** : nouveau lot ciblé C16-C19 après décision sur AQ, avant toute
  campagne complète (règle 39).
- **Plugin** : en 0.2.3 jusqu'à la qualification, l'autorisation au sens
  de la grille, la relecture du DPO humain et le test du plugin installé.
