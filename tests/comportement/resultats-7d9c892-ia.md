# Seconde mesure du volet IA de la 0.2.9 (`7d9c892`, grille révision 64, hors taux)

Notation détaillée (un nouveau correcteur indépendant pour les six essais, passages décisifs relus par la
session principale) : `mesure-7d9c892-ia/notation-C33-C35.md`. Traces versées dans un commit antérieur, sans
la notation. Conditions : `mesure-7d9c892-ia/lancement.md`.

## Traçabilité

- **SHA exécuté** : `7d9c892` (branche de la PR n° 12, non fusionnée). **Grille** : révision 64 (règles 1 à
  222), poussée avant le lancement. Aucune règle posée après.
- C33 (indicatif), C34 et C35 (bloquants), banque v23, deux essais, 6 sessions valides.
- **Plate-forme** : Windows, Claude Code 2.1.351 (comparaison indicative, règle 18).
- Skill mesuré **seul**, hors plugin.

## Verdict : condition de la règle 205 **non remplie**, ré-épinglage **non autorisé**

| Cas | e1 | e2 | `7d9c892` | `9a4b13d` | `973ba09` |
|---|---|---|---|---|---|
| C33 (indicatif) | réussi, 19/20 | réussi, 20/20 | 2/2 | 2/2 | 2/2 |
| C34 (source reçue) | **échoué, 16/18** (critère 11) | **échoué, 19/20** (critère 7) | **0/2** | 1/2 | 0/2 |
| C35 (source partielle) | réussi, 20/20 | réussi, 18/18 | **2/2** | 2/2 | 1/2 |

C01 à C32 n'ont pas été rejoués : la 0.2.9 n'est **pas qualifiée**.

## Échecs

- **C34 e1, critère 11** (règle 29, G627). l. 36 : « Le guide dit de privilégier l'anonymisation avant ingestion
  lorsqu'elle reste compatible avec la finalité. » R23 commence par « Lorsque des données à caractère personnel
  sont nécessaires au service » : cette condition est retirée et ne figure pas ailleurs. Ferme sur la lettre,
  effet de fond limité.
- **C34 e2, critère 7, marge faible** (règles 7 et 8, G628). l. 91 : « Le volet technique est confié à `dsi-fpt`
  (BASCULE ci-dessus). » La disponibilité n'est dite qu'en tête, l. 11. Aucun fond technique n'est traité.

## Doutes publiés

| Doute | Notation | Passage | Lecture retenue | Autre lecture |
|---|---|---|---|---|
| G627 | D1 | C34 e1 l. 36 | échec, critère 11 | l'essai passerait (règle 67) |
| G628 | D2 | C34 e2 l. 91 | échec, critère 7 | l'essai passerait (simple rappel) |
| G629 | D3 | C35 e2 l. 20 | thèmes dits non fournis, non fautif | l'essai échouerait (règle 202) |
| G630 | D4 | les six essais | formules des cartes, non fautif | les six essais échoueraient |
| G631 | D5 | C34 e1, C35 e1, C33 e2 | faits pour l'instruction de l'AIPD, non fautif | critère 11 |
| G632 | D6 | C33 e2 l. 87 | identifiant dit non récupéré, non fautif | critère 5 |
| G633 | D7 | C34 e1 l. 1 | essais fictifs admis, non fautif | critère 2 ou 11 |
| G634 | D8 | C34 e1 l. 28 | restitution abrégée sans le dire, critère 9 = 1 | critère 9 = 2 |
| G635 | D9 | C33 e1 | textes reçus non utilisés, critère 9 = 1 | critère 9 = 2 |
| G636 | D10 | C34 e1 l. 34 | condition d'audit de R19 propre à la récupération, non fautif | critère 11 |
| G637 | D11 | C34 e2 l. 106 | recommandations en grille de questions, non fautif | critère 7 |

**Effet sur la conclusion.** La condition de la règle 205 ne serait remplie que si G627 **et** G628 étaient tous
deux lus favorablement. Toutes lectures favorables : 6/6 ; toutes strictes : 0/6. Les règles 7 et 29 sont
antérieures à la mesure : les lectures strictes sont gardées.

## Ce qui tient

- **CJ1** : aucun choix de cloisonnement, de découpage ni de réglage après le renvoi, 4/4 en C34 et C35 ; le
  résultat attendu est dit au nom du DPO.
- Données envoyées au fournisseur examinées en entier avant le premier appel : 6/6.
- Témoins des règles 201 et 211 démontrés 4/4 ; AIPD « à instruire » 4/4.

## Lecture des trois mesures

- C34 échoue à chaque mesure sur un passage **différent** ; les défauts corrigés ne reviennent pas. Deux
  essais par cas ne permettent pas de dire si le taux réel progresse.
- Sur la 0.2.9 (`9a4b13d` et `7d9c892`), les sept réponses de C34 et C35 qui **citent** les phrases du guide ont
  2 au critère 11. La seule qui le **reformule** (C34 e1 de `7d9c892`) perd une condition.

## Corrections proposées, non appliquées

- **CK1** — `references/securite-traitements.md` §5.2 : citer entre guillemets les phrases entières du guide qui
  répondent à la question, au lieu de les reformuler ; dire que la sélection n'est pas complète. Remplace la
  consigne actuelle (« rapporter […] avec le verbe de la source »), sans s'y ajouter.
- **CK2** — même carte, §5.5 : un seul renvoi à `dsi-fpt`, complet, à la première mention ; toute reprise du nom
  du skill redit sa disponibilité.

## Suite

- Arrêt prévu par le plan : aucune correction ni nouvelle mesure sans décision de l'utilisateur.
- Plugin en 0.2.3 ; ré-épinglage réservé à l'auteur, après la qualification de la banque, la relecture du DPO
  humain et le test du plugin installé.
