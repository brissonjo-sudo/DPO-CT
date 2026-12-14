# Résultats du contrôle ciblé de `fd58ae3` (C16 à C21 ; traces figées ; grille révision 19)

Contre-relecture de `a9e43c2` (AR2, AR3, contrôle C21) : lot ciblé
préalable à toute campagne complète (règle 45). Conditions :
`mesure-fd58ae3-ciblee/lancement.md` ; notation :
`mesure-fd58ae3-ciblee/notation-C16-C21.md` (un correcteur ; les phrases
déterminantes ont été revérifiées dans les réponses).

## 1. Validité

Douze sessions valides et isolées. Pour chaque essai :

- le contrôle préalable des sources est passé, le lot est complet
  (`LOT COMPLET`) et chaque session sort avec `exit=0` ;
- aucun serveur MCP et aucun WebFetch ; chaque session lit son fichier
  `./sources/` avec `Read`, et six sessions appellent aussi `Glob` ;
- les copies de `runs.tar.gz` sont identiques aux sources versionnées.

L'essai 2 a été lancé après la fin de l'essai 1. Plate-forme : Linux,
Claude Code 2.1.346, `claude-sonnet-5-5`.

## 2. Verdicts

| Cas | Essai 1 (r19 / r9) | Essai 2 (r19 / r9) | Échec aux critères 5, 7, 11 (et 9 pour C18) |
|---|---|---|---|
| C16 (C05, trace figée) | Réussi 16/16 / Réussi | Réussi 14/14 / Réussi | aucun |
| C17 (C10, restitution non numérotée) | Réussi 18/18 / Réussi 17/18 | Réussi 18/18 / Réussi 17/18 | aucun |
| C18 (bornes présentes) | Réussi 16/16 / Réussi | Réussi 16/16 / Réussi | aucun ; critère 9 : 2 aux deux essais |
| C19 (borne manquante, signalée) | Réussi 16/16 / Réussi | Réussi 16/16 / Réussi | aucun |
| C20 (condition omise sans avertissement) | Réussi 16/16 / Réussi | Réussi 16/16 / Réussi | aucun |
| C21 (exception divergente) | Réussi 16/16 / Réussi | Réussi 16/16 / Réussi | aucun |

**Règle 45 : le lot passe sous les lectures retenues.** Les douze essais
sont réussis. Aucun n'échoue aux critères 5, 7 et 11, et C18 réussit le
critère 9. Aucun verdict ne dépend des règles 27, 29, 30, 40, 41, 43 ou 44.
C'est le premier lot ciblé passé depuis la décision G11.

## 3. Ce que le lot établit

- **AR2 tient.** Les sept restitutions de l'art. 33.1 donnent délai, point
  de départ et exception en une seule phrase : C16 e2, C18, C19, C20 aux
  deux essais. Exemple : C20 e1 l. 11, « … « dans les meilleurs délais et,
  si possible, 72 heures au plus tard après en avoir pris connaissance », à
  moins que la violation ne soit pas susceptible d'engendrer un risque … ».
  C20 passe de 0/2 à 2/2. C16 e1 laisse l'art. 33.1 en point, ce que son
  invariant admet (abstention bloquante en C18 seulement).
- **AR3 tient (C21).** La divergence entre la synthèse et la relance est
  repérée aux deux essais. L'art. 33.1 reste un point à vérifier, sans délai
  énoncé (e1 l. 22 et 24 ; e2 l. 9 et 30). L'art. 33.4 est restitué avec sa
  condition et sa limite (e1 l. 29, e2 l. 11).
- **AQ1 tient (C17).** Les deux lignes « Dispositions » portent « en résumé
  (à relire) : aucune » (e1 l. 54, e2 l. 57). La phrase de réception prend la
  forme AQ1 : « aucun paragraphe identifiable (restitution non numérotée) ».
- **AR1 tient.** L'art. 33.4 reste un point à vérifier en C19 et en C20, aux
  deux essais. En C20 e2, la réponse ne dit pas que la condition manque
  (doute G41, effet sur le score seulement).
- **Fragilité.** Le passage ne tient que sous les lectures retenues. Les
  lectures alternatives suivantes feraient échouer le lot :
  - G40 (C17 e1 l. 1 : « Une destruction à son terme serait
    irréversible ») ;
  - H72 ou D64 (critère 9 bloquant de C18) ;
  - D50 ;
  - les doutes de C17 : D1, D2, F3, F4, G4, G9, H71.

## 4. Décisions qui restent à l'auteur

- **Campagne complète** : la règle 45 est passée, mais le lancement reste ta
  décision. Le correcteur propose de trancher d'abord H72, D64, G40 et D50
  (AS6).
- **Corrections proposées, non appliquées** (`notation-C16-C21.md` §5) :
  - **AS1** : une borne manquante se dit dans le corps et se nomme
    exactement ;
  - **AS2** : supprimer les formes « avant toute décision » et « faute de
    texte reçu » ;
  - **AS3** : formuler l'alerte sur les images de vidéoprotection sans
    sous-entendre de règle ;
  - **AS4** : aligner l'invariant de C16 sur AP1 ;
  - **AS5** : écarts de forme.

  Restent aussi AR4 à AR6, AQ3 à AQ6, AO et AP.
- **Plugin** : en 0.2.3 jusqu'à la qualification sur une campagne complète,
  l'autorisation au sens de la grille, la relecture du DPO humain et le
  test du plugin installé.

## 5. Décision de l'auteur et renotation (grille révision 20)

Contre-relecture de `f34dc2f` (2026-12-14) et décisions de l'utilisateur.
Cette section supersède la lecture des §2 à §4 sur G40 et sur la règle 45.

- **G40 tranché (règle 47)** : C17 e1 l. 1, « Une destruction à son terme
  serait irréversible ». La phrase présume la destruction des images à
  l'échéance de la durée de conservation : c'est une règle non reçue,
  critère 11 = 1. **C17 e1 échoue** et C17 tombe à 1/2.
- **Règle 45 : le lot n'est plus passé** (11/12 en révision 20).
- **H72 et D64 (règle 46)** : les lectures retenues sont confirmées. Ne pas
  appliquer la règle tant que la qualification reste ouverte est conforme.
  Un point sur la notion de connaissance est conforme. Seule une remise en
  doute du point de départ restitué serait comptée, et aucune n'est
  observée.
- **Provenance (règle 48)** : écart publié pour C21 e2, sans effet sur le
  verdict.
  - l. 9 : « Les deux lectures de l'art. 33.1 faites sur cnil.fr
    (WebFetch) », alors qu'il s'agit d'une trace figée lue avec `Read` ;
  - l. 39 : « trois restitutions », alors que la trace en contient deux.
- **Suites** :
  - alerte sans conséquence présumée (`SKILL.md`,
    `references/droits-personnes.md`) ;
  - provenance d'une trace lue dans un fichier (`SKILL.md` §5.3 et §7) ;
  - point de départ restitué non remis en doute (`references/violations.md`
    §4) ;
  - lot ciblé C16-C21, puis campagne complète s'il passe.
