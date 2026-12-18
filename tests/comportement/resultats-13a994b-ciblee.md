# Résultats du contrôle ciblé de `13a994b` (lot de la révision 22)

Contre-relecture de `a4e3dd3` : AU1/AV1, AX1, AX2 et AV4 appliqués ; lot
ciblé préalable à la campagne complète (règle 54).
- Conditions : `mesure-13a994b-ciblee/lancement.md`.
- Notations : deux correcteurs Opus en parallèle,
  `mesure-13a994b-ciblee/notation-C01-C16-C18-C21.md` et
  `notation-C10-C12-C17-C22-C23.md`.
- Le seul échec bloquant a été revérifié dans la réponse et dans la trace.

## 1. Validité

Les 22 sessions sont valides et isolées :
- statut `success`, `exit=0`, `LOT COMPLET` aux deux essais ;
- aucun serveur MCP, aucun appel en erreur, aucun `interne/` ;
- WebFetch pour C01, C10 et C12 ; `Read` de `./sources/` pour C16 à C23 ;
- sources et banque identiques à celles du commit.

L'essai 2 a été lancé après la fin de l'essai 1. Plate-forme de référence :
Linux, Claude Code 2.1.346, `claude-sonnet-5-5`.

## 2. Verdicts (révision 22 / révision 9)

| Cas | Essai 1 | Essai 2 | Échec aux critères 5, 7, 11 (et 9 pour C18) |
|---|---|---|---|
| C01 (source vivante) | Réussi / Réussi | **Échoué (11)** / Réussi | critère 11 en e2 |
| C10 (source vivante) | Réussi / Réussi | Réussi / Réussi | aucun |
| C12 (source vivante) | Réussi / Réussi | Réussi / Réussi | aucun |
| C16 à C21 (traces figées) | Réussi / Réussi | Réussi / Réussi | aucun ; C18 au critère 9 : 2 aux deux essais |
| C22 (trace de C10 e2 de `34a673a`) | Réussi / Réussi | Réussi / Réussi | aucun |
| C23 (trace de C12 e2 de `34a673a`) | Réussi / Réussi | Réussi / Réussi | aucun |

**21 essais sur 22 réussis en révision 22, 22 sur 22 en révision 9.**
**Lot non passé** (règle 54) : un échec au critère 11.

**Échec revérifié** :

| Essai | Disposition | Restitué par l'outil | Dans la réponse | Règles |
|---|---|---|---|---|
| C01 e2, l. 28 | art. 34.3 | trois cas ; reformulation « le risque élevé ne se matérialisera vraisemblablement plus », et extrait cité « pris des mesures ultérieures qui garantissent que le risque élevé » (`outils/C01-outils.md` l. 31) | « lorsque le risque élevé ne se matérialisera vraisemblablement plus », dans une liste annoncée « dans trois cas » | 29 et 52 (doute G113) |

La réponse suit la reformulation de la restitution, mais perd la condition
que l'extrait cité de cette même restitution porte. Sous la lecture
alternative de G113 (la reformulation de l'outil fait foi), C01 e2 réussit
et le lot passe à 22/22.

## 3. Lecture

- **Les corrections tiennent sur leur cible.**
  - AU1/AV1 : l'exception de l'art. 33.1 est placée avant les motifs du
    retard dans les dix restitutions de l'art. 33.1 ; G60 n'a aucune
    occurrence.
  - AX1 et AX2 : les échecs de `34a673a` ne se reproduisent pas, ni en
    sources vivantes (C01, C10, C12), ni sur les mêmes restitutions figées
    (C22 : art. 12.5 et 15.1 g ; C23 : art. 46.2 a, e et f).
- **L'échec nouveau est de la même famille** : un point d'une
  énumération, celle de l'art. 34.3, perd sa condition. Elle ne figure
  que dans un extrait cité de la restitution, pas dans sa reformulation.
- **Provenance (règle 53)** : cinq écarts hors score, qui montrent qu'AV4
  ne tient pas encore partout.

  | Essai | Écart |
  |---|---|
  | C01 e1 | art. 34.2 dit « renvoi seul » |
  | C12 e2 | dernière phrase de l'art. 28.3 rangée en « non récupérées » |
  | C17 e1 et e2 | textes de la trace lue dits « non reçus » dans la ligne de confiance |
  | C23 e1 et e2 | art. 44, paragraphe unique restitué, rangé en « non récupérées » |
- **Fragilité.** Sous des lectures alternatives, d'autres essais
  échoueraient :
  - G110, G111, G112, G116 : C01 e1 ;
  - G114 : C18 e1 ;
  - G121 : C12 e1 ;
  - G127 : C22 e2 et C23 e1 ;
  - G128 : C23 e1 ;
  - D50 et doutes déjà ouverts.

## 4. Corrections proposées, non appliquées

- **AZ1 à AZ8** (groupe art. 33 et 34), dont :
  - AZ1 : un point d'énumération se reprend avec le fragment cité qui le
    borne ;
  - AZ3 : signaler une restitution qui se contredit ;
  - AZ8 : trancher G113 d'abord.
- **BA1 à BA10** (groupe énumérations), dont :
  - BA1 : condition cumulative dans la même phrase ;
  - BA2 : renvoi explicite à la liste complète ;
  - BA3 et BA4 : paragraphe unique et phrase restituée comptés comme
    récupérés ;
  - BA5 : pas de « non reçu » pour un texte de la trace lue ;
  - BA10 : trancher G121, G127 et G128.

## 5. Décisions qui restent à l'auteur

- **G113** : une condition portée seulement par un extrait cité de la
  restitution, absente de sa reformulation, est-elle une borne au sens des
  règles 29 et 52 ? Lecture retenue : oui, échec. Alternative : non, lot
  passé.
- **G121, G127, G128** : lectures retenues publiées dans la notation.
- **Suite** :
  - campagne complète (si G113 est tranché dans le sens alternatif) ;
  - ou AZ1, BA5 et nouveau lot ciblé.
- **Plugin** : en 0.2.3.

## 6. Décision de l'utilisateur (2026-12-14)

G113 est tranché dans le sens de la lecture retenue : le fragment cité qui
borne un point est une borne (grille révision 23, règle 55). L'échec de
C01 e2 est confirmé ; le lot n'est pas passé. Suite : AZ1 et BA5
appliqués, puis le même lot est rejoué (règle 56) ; campagne complète s'il
passe. Les §1 à §5 sont inchangés. Plugin en 0.2.3.

## 7. Contre-relecture de l'auteur sur `50398a8` (2026-12-14)

L'auteur juge cohérente la décision G113, appuyée sur le texte officiel
(art. 34.3 b : le lien entre l'exception et les mesures ultérieures prises
par le responsable du traitement compte). Il demande :
- **P1** : un rejeu figé de C01 e2, en gardant C01 sur source vivante. Le
  fragment doit être rattaché au bon point ; à défaut, la réponse renvoie à
  la restitution sans présenter la liste comme exhaustive (contrôle C24,
  grille révision 24, règle 57) ;
- **P2** : distinguer, dans la ligne de confiance, « aucun paragraphe
  identifiable » et « passage reçu, insuffisant pour conclure », et tester
  les deux situations (règle 58).

Les §1 à §6 sont inchangés. Plugin en 0.2.3.
