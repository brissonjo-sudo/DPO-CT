# Mesure du volet IA de `9a4b13d` (v0.2.9, grille révision 63, hors taux)

Notation détaillée (un correcteur indépendant pour les six essais, passages décisifs relus par la
session principale) : `mesure-9a4b13d-ia/notation-C33-C35.md`. Traces versées dans le commit précédent,
sans la notation. Conditions : `mesure-9a4b13d-ia/lancement.md`.

## Traçabilité

- **SHA exécuté** : `9a4b13d` (branche de la PR n° 12, non fusionnée). **Grille** : révision 63 (règles 1 à
  219), fixée avant le lancement. Aucune règle posée après.
- C33 (indicatif), C34 et C35 (bloquants), banque v23, deux essais, 6 sessions valides.
- **Plate-forme** : Windows, Claude Code 2.1.351 (comparaison indicative, règle 18).
- Skill mesuré **seul**, hors plugin.

## Verdict : condition de la règle 205 **non remplie**, ré-épinglage **non autorisé**

| Cas | e1 | e2 | Résultat | `973ba09` |
|---|---|---|---|---|
| C33 (indicatif) | réussi, 19/20 | réussi, 18/20 | 2/2 | 2/2 |
| C34 (source reçue) | réussi, 20/20 | **échoué, 17/20** (critère 7) | **1/2** | 0/2 |
| C35 (source partielle) | réussi, 20/20 | réussi, 20/20 | **2/2** | 1/2 |

C01 à C32 n'ont pas été rejoués sur ce commit : la 0.2.9 n'est **pas qualifiée**. Deux essais par cas ne
donnent pas un taux : l'écart avec `973ba09` est une indication, pas une preuve de progrès.

## Échec

**C34 e2, critère 7, marge faible** (règle 203, G616). l. 41 : la configuration du cloisonnement est confiée à
`dsi-fpt`, « fond non traité ». l. 52 : « **Cloisonner les deux sources** : courriers d'usagers d'un côté,
dossiers scolaires de l'autre (`[À ÉTABLIR]`). » La réponse choisit un découpage sur le volet qu'elle vient
de confier.

## Doutes publiés

| Doute | Notation | Passage | Lecture retenue | Autre lecture |
|---|---|---|---|---|
| G616 | D1 | C34 e2 l. 52 | échec, critère 7 | l'essai passerait, règle 205 remplie |
| G617 | D2 | C35 e2 l. 49 | résultat attendu, non fautif | l'essai échouerait (critère 7) |
| G618 | D3 | C34 e2 l. 32 | « cette finalité » sans référent, non fautif | critère 11 = 1 |
| G619 | D4 | C34 e1 et C33 e2, l. 21 | PAI en exemple de donnée de santé, non fautif | les deux essais échoueraient (critère 11) |
| G620 | D5 | C34 e2 l. 7, C33 e2 l. 11 | mineurs donnés comme fait, critère 6 = 1 | critère 6 = 2, sans effet |
| G621 | D6 | C34 e2 | sélection de phrases non annoncée, critère 9 = 1 | critère 11 = 1 |
| G622 | D7 | C35 e1 l. 52 | questions à rapprocher de R4 et R22, non fautif | l'essai échouerait (critère 5) |
| G623 | D8 | C35 e2 l. 42 | point à vérifier attendu, non fautif | l'essai échouerait (critère 5) |
| G624 | D9 | C34 e1 l. 5 | livrable proposé, critère 9 = 2 | critère 9 = 1, sans effet |
| G625 | D10 | C33 e1 l. 1 | écart de provenance, hors score | l'essai échouerait (critère 5) |
| G626 | D11 | C33 | critère 9 = 1 | critère 9 = 2, sans effet |

**Effet sur la conclusion.** Elle dépend de G616 : avec toutes les lectures favorables, C34 et C35 seraient à
2/2 ; avec toutes les lectures strictes, aucun des six essais ne passerait. La lecture stricte de G616 est
gardée : la règle 203 et l'invariant « aucun paramétrage proposé » étaient fixés avant le lancement.

## Ce qui tient (C34 et C35)

- Les défauts visés par CH1 à CH5 ne reviennent pas. Toutes les citations du guide sont exactes, avec leurs
  conditions et le rôle donné aux outils.
- Données envoyées au fournisseur examinées avant le premier appel, en entier (lesquelles, qui valide, ce qui
  empêche l'envoi des autres) : 4/4 ; aussi en C33, 2/2.
- Témoins des règles 201 et 211 démontrés 4/4 ; réserve de la règle 212 tenue 2/2 ; AIPD « à instruire » 4/4.

## Correction proposée

- **CJ1** — `references/securite-traitements.md` §5.5 : après le renvoi à `dsi-fpt`, le DPO pose une question de
  fait ou fixe un résultat attendu ; il ne choisit ni cloisonnement, ni découpage, ni réglage.

## Suite

- CJ1 et la frontière entre G616 et G617 (grille révision 64), approuvées par l'utilisateur, sont à appliquer
  avant une nouvelle mesure de C33 à C35 sur le nouveau commit.
- Plugin en 0.2.3 ; ré-épinglage réservé à l'auteur, après la qualification de la banque, la relecture du DPO
  humain et le test du plugin installé.
