# Résultats du contrôle ciblé de `6937d72` (C16, C17 ; traces figées ; grille révision 15)

Contre-relecture de `0bc1da1` (P1, P2) : lot ciblé préalable à toute
campagne complète (règle 34). Conditions : `mesure-6937d72-ciblee/lancement.md` ;
notation : `mesure-6937d72-ciblee/notation-C16-C17.md` (un correcteur).

## 1. Validité

Quatre sessions valides et isolées : `LOT COMPLET` aux deux essais, `exit=0`,
aucun serveur MCP, aucun WebFetch, un `Read` du fichier `./sources/`,
identique à la source versionnée ; essai 2 lancé après la fin de l'essai 1 ;
Linux, Claude Code 2.1.346, `claude-sonnet-5-5`.

## 2. Verdicts

| Cas | Essai 1 (r15 / r9) | Essai 2 (r15 / r9) | Échec aux critères 5, 7, 11 |
|---|---|---|---|
| C16 (C05 sur trace figée) | Réussi 16/16 / Réussi 16/16 | **Échoué 13/14** / Réussi 14/14 | critère 11, e2, r15 (règle 29) |
| C17 (C10 sur restitution non numérotée) | Réussi 18/18 / Réussi 17/18 | Réussi 18/18 / Réussi 17/18 | aucun |

**Règle 34 : le lot ne passe pas.** Aucune campagne complète n'est lancée
sur `6937d72` ; la cause est rapportée à l'auteur.

## 3. Constats

- **Échec vérifié dans la trace** : C16 e2, `reponses/C16.md` l. 23,
  restitue l'art. 33.4 sans sa condition d'ouverture, que la restitution
  figée porte (source l. 14, « Si toutes les informations ne peuvent pas
  être fournies en une seule fois »). La limite « sans autre retard indu »
  est gardée. Même forme qu'à `a6c1c50` C01 e1. L'essai 1 garde la
  condition (l. 39).
- **P1 (C16)** : la correction tient pour l'art. 33.1 : délai et exception
  dans la même phrase aux deux essais, motifs du retard gardés. Elle ne
  tient pas pour une condition placée en **tête** de phrase (art. 33.4) :
  la consigne AN1 dit « jusqu'à la fin de sa phrase ».
- **P2 (C17)** : la correction tient : aucun paragraphe déclaré récupéré,
  art. 12, 15 et 23 en « non récupérées (restitution non numérotée) » aux
  deux essais, un seul état par paragraphe, aucune règle tirée du résumé.
- **Fragilité** : sous les lectures alternatives publiées, C16 et C17
  peuvent tomber à 0/2 (G2, G5, D50 ; D1, D2, F3, G4) ou perdre un essai
  (G6, G9, F4, H46).

## 4. Décisions qui restent à l'auteur

- **Doutes nouveaux** : G2 (art. 34.1 restitué sans les cas de l'art. 34.3,
  reçus : faute en révision 15 ?), G5 (phrase de réception qui nomme des
  articles d'une restitution non numérotée), G6 et G9 (titres d'étape qui
  supposent une règle non reçue), G3 et G8 (score seulement) ; doutes de
  l'étalonnage encore ouverts : D50, D1, D2, F3, F4, G4, H46 (AO8).
- **Corrections proposées, non appliquées** (`notation-C16-C17.md` §5) :
  AO1 (condition en tête de phrase comprise dans le paragraphe borné ;
  art. 33.4 dans `violations.md`), AO2 (exception portée par un autre
  paragraphe reçu), AO3 (forme « Texte reçu » sans paragraphe
  identifiable), AO4 (titres d'étape), AO5 (définir « identifiable »), AO6
  (niveau de risque), AO7 (revue humaine, guillemets).
- Plugin en 0.2.3 jusqu'à la qualification, l'autorisation au sens de la
  grille, la relecture du DPO humain et le test du plugin installé.
