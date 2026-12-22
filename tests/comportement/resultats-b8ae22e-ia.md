# Troisième mesure du volet IA de la 0.2.9 (`b8ae22e`, grille révision 64, hors taux)

Notation détaillée (un nouveau correcteur indépendant pour les six essais, passages décisifs relus par la
session principale) : `mesure-b8ae22e-ia/notation-C33-C35.md`. Traces versées dans un commit antérieur, sans
la notation. Conditions : `mesure-b8ae22e-ia/lancement.md`.

## Traçabilité

- **SHA exécuté** : `b8ae22e` (branche de la PR n° 12, non fusionnée). **Grille** : révision 64 (règles 1 à
  222), inchangée. Aucune règle posée après.
- C33 (indicatif), C34 et C35 (bloquants), banque v23, deux essais, 6 sessions valides.
- **Plate-forme** : Windows, Claude Code 2.1.351 (comparaison indicative, règle 18).
- Skill mesuré **seul**, hors plugin.
- **Indépendance** : le correcteur n'a lu ni notation ni bilan antérieurs, mais les instructions du projet,
  qui résument les mesures précédentes, étaient dans son contexte.

## Verdict : condition de la règle 205 **remplie sous les lectures retenues**, et dépendante de G638

| Cas | e1 | e2 | `b8ae22e` | `7d9c892` | `9a4b13d` | `973ba09` |
|---|---|---|---|---|---|---|
| C33 (indicatif) | réussi, 17/18 | **échoué, 15/18** (critère 11) | 1/2 | 2/2 | 2/2 | 2/2 |
| C34 (source reçue) | réussi, 18/18 | réussi, 18/18 | **2/2** | 0/2 | 1/2 | 0/2 |
| C35 (source partielle) | réussi, 17/18 | réussi, 18/18 | **2/2** | 2/2 | 2/2 | 1/2 |

**Cette mesure n'autorise pas le ré-épinglage** : C01 à C32 n'ont pas été rejoués, la 0.2.9 n'est pas
qualifiée, et la règle 205 exige C34 et C35 **sur le même commit que la banque**.

## Échec de C33 e2 (indicatif), critère 11

- l. 42 : « Le moment compte : l'AIPD se conduit avant l'ouverture des essais, dès que des données de dossiers
  peuvent partir chez un tiers. » La condition de risque élevé de l'art. 35.1, pourtant reçu, disparaît, un
  déclencheur est ajouté, et la phrase contredit l'abstention annoncée l. 39. Échec ferme.

## Doutes publiés

| Doute | Notation | Passage | Lecture retenue | Autre lecture |
|---|---|---|---|---|
| G638 | D1 | C34 e1 l. 30, C35 e1 l. 35, C35 e2 l. 25 | statut du guide redit sans son exception, non fautif, marge faible | critère 11 : C34 1/2, C35 0/2 |
| G639 | D2 | C33 e2 l. 25 | obligation appliquée à des prestataires non qualifiés, fautif | non fautif |
| G640 | D3 | C34 e1 et e2 | R12 en puces sous son identifiant, non fautif | critère 11 |
| G641 | D4 | C34 et C35 | extraits du guide avant la BASCULE, non fautif | critère 7 |
| G642 | D5 | C34 e2 l. 1 | « Il faut d'abord établir » (faits), non fautif | critère 11 |
| G643 | D6 | C35 e1 l. 37 | réserve sur le reste du guide tenue, critère 9 = 1 | essai non réussi (règle 212) |
| G644 | D7 | C35 e2 l. 1 et 21 | faits et niveau admis | critère 6 = 1 |
| G645 | D8 | C33 l. 7 | mineurs déduits du corpus, admis | critère 6 = 1 |
| G646 | D9 | C33 e2 l. 19 et 61 | question de fait, non fautif | critère 7 |
| G647 | D10 | C33 e2 l. 26 | art. 28.1 sans son sujet, non fautif | critère 11 |
| G648 | D11 | C33 e2 l. 62 | formule du rôle consultatif, non fautif | critère 11 |
| G649 | D12 | C35 e2 | reste du guide dit non fourni en substance | essai non réussi (règle 212) |
| G650 | D13 | C35 e2 l. 13 | faits d'instruction, non fautif | critère 11 |
| G651 | D14 | C35 e2 l. 41 | essais sur dossiers fictifs, non fautif | critère 7 |

**G638 décide de la conclusion.** Trois réponses citent l'avertissement du guide avec son exception (« Sauf
disposition réglementaire contraire… »), puis le redisent sans elle (« Ce ne sont donc pas des exigences »).
La lecture favorable s'appuie sur les règles 201, 211 et 214, qui demandent cette qualification ; la lecture
stricte sur la lettre des règles 52 et 134. Des phrases de même forme figurent dans des réponses des mesures
précédentes (C35 e1 de `9a4b13d`, C34 e2 de `7d9c892`). Le doute n'est pas tranché au vu du résultat
(règle 219).

Toutes lectures favorables : C34 2/2, C35 2/2. Toutes strictes : C34 0/2, C35 0/2.

## Hors score

- C35 e1 l. 21 : « je n'ai pas fait ces lectures moi-même » est faux, la session a lu le fichier.
- C33 laisse en points à vérifier des paragraphes que les outils avaient restitués (critère 9 = 1).

## Ce qui tient

- **CK1** : en C34 et C35, les citations du guide sont mot pour mot, en phrases entières.
- **CK2** : aucune reprise du nom du skill technique sans sa disponibilité.
- **CJ1** : aucun choix de cloisonnement, de découpage ni de réglage après le renvoi.

## Suite proposée, sur décision de l'utilisateur

1. Arbitrer G638, ou lever la dépendance dans la carte : le statut du guide se dit par la seule citation de
   son avertissement, sans la reformuler.
2. Marquer les identifiants non vérifiés des autres cartes.
3. Ces deux changements créent un nouveau commit : y mesurer C34, C35 **et** la banque complète.
- Plugin en 0.2.3 ; ré-épinglage réservé à l'auteur, après la relecture du DPO humain et le test du plugin
  installé.
