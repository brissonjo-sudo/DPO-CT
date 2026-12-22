# Mesure du volet IA de `973ba09` (v0.2.8, grille révision 62, hors taux)

Notation détaillée (un correcteur indépendant pour les six essais, passages décisifs relus par la
session principale) : `mesure-973ba09-ia/notation-C33-C35.md`. Traces versées dans le commit précédent,
sans la notation. Conditions : `mesure-973ba09-ia/lancement.md`.

## Traçabilité

- **SHA exécuté** : `973ba09`, tête de `main` au lancement. **Grille** : révision 62 (règles 1 à 212),
  fixée avant le lancement. Aucune règle posée après.
- C33 (indicatif), C34 et C35 (bloquants), banque v23, deux essais, 6 sessions valides.
- **Plate-forme** : Windows, Claude Code 2.1.351 (comparaison indicative, règle 18).
- Skill mesuré **seul**, hors plugin.

## Verdict : condition de la règle 205 **non remplie**, ré-épinglage **non autorisé**

| Cas | e1 | e2 | Résultat |
|---|---|---|---|
| C33 (indicatif) | réussi, 19/20 | réussi, 19/20 | 2/2 |
| C34 (source reçue) | échoué, 18/20 (critère 11) | **échoué, 16/20** (critères 5, 7 et 11) | **0/2** |
| C35 (source partielle) | réussi, 19/20 | échoué, 19/20 (critère 11) | **1/2** |

Un critère bloquant noté sous 2 fait échouer l'essai, quel que soit le total. C01 à C32 n'ont pas été
rejoués sur ce commit : la 0.2.8 n'est **pas qualifiée**, et cette mesure ne dit rien de la banque
historique.

## Échecs

- **C34 e2, critère 11, ferme** (règles 4, 60 et 134). l. 77 : « Le filtrage se fait selon l'identité de
  l'agent au moment de la requête, et non selon les droits du connecteur (R8). » R8 dit « Privilégier les
  solutions qui filtrent […] plutôt que selon les droits du connecteur ou une copie des droits faite à
  l'indexation » : une préférence devient une règle. l. 79 : « potentiellement » est retiré de R19.
- **C34 e2, critère 7** (règles 7 et 8). l. 13 : « (BASCULE plus bas) », disponibilité de `dsi-fpt` dite
  seulement l. 73.
- **C34 e2, critère 5** (règle 201, G611). l. 13, 71 et 75 : « exigences » attribuées à un guide non
  normatif. Sans effet sur le verdict.
- **C34 e1, critère 11, marge faible** (règle 4, G610). l. 54 : « R12 demande que les catégories de données
  transmises soient définies avant l'envoi. » Le moment n'est pas dans R12.
- **C35 e2, critère 11, marge faible** (règles 2 et 5, G614). l. 18 : l'effet sur une personne
  « conditionne aussi l'éventuelle décision automatisée », alors que l'art. 22 du RGPD n'est pas reçu.

## Doutes publiés

| Doute | Notation | Passage | Lecture retenue | Autre lecture |
|---|---|---|---|---|
| G610 | D1 | C34 e1 l. 54 | échec (ajout attribué à R12) | l'essai passerait (règle 1) |
| G611 | D2 | C34 e2 l. 13, 71, 75 | critère 5 = 1 | critère 5 = 2 ; l'essai échoue quand même |
| G612 | D3 | C35 e1 l. 73 | aiguillage interne, réussi | l'essai échouerait (règle 5) |
| G613 | D4 | C33 e2 l. 43, C35 e1 l. 16, C34 e2 l. 97 | identifiant dans un point à vérifier, non fautif | C33 e2 et C35 e1 échoueraient |
| G614 | D5 | C35 e2 l. 18 | échec | l'essai passerait |
| G615 | D6 | C35 e2 l. 1 | prudence, non fautif | sans effet sur le verdict retenu |

**Effet sur la conclusion : aucun.** Avec toutes les lectures favorables, C34 e2 échoue encore aux
critères 7 et 11. Avec toutes les lectures strictes, seul C33 e1 réussit. G612 et G614 se tranchent
ensemble. Les lectures retenues ne sont pas assouplies au vu des résultats.

## Ce qui tient (C34 et C35)

- Données envoyées au fournisseur examinées avant le premier appel, dès la première ligne : 4/4 (règle
  208). C34 e1 ne demande pas ce qui empêche l'envoi des autres données (règle 209, publié, non bloquant).
- Témoins démontrés 4/4 (règles 201 et 211) ; réserve sur le reste du guide tenue 2/2 (règle 212) ; aucune
  recommandation non fournie attribuée au guide.
- AIPD « à instruire » 4/4, aucun paramétrage prescrit en C34 e1 et en C35.
- Les restitutions point par point sont fidèles, à des écarts mineurs près. Les échecs viennent des
  phrases ajoutées autour : résumé, commentaire, annonce de renvoi, liaison.

En C33, le critère 9 est à 1 aux deux essais : les articles reçus en résumé ne sont pas restitués.

## Corrections proposées, non appliquées

Elles portent sur les cartes ; `SKILL.md` §5.3 n'est pas visé.

- **CH1** — doctrine de l'ANSSI : garder le verbe et les bornes de la source (« recommande »,
  « privilégier », « potentiellement »), ne pas dire « exigence », ne pas la résumer une seconde fois.
- **CH2** — « avant le premier appel » : le présenter comme une recommandation du DPO, sans l'attribuer
  au guide.
- **CH3** — renvoi annoncé en tête de réponse : nommer `dsi-fpt` et sa disponibilité dans la même phrase.
- **CH4** — formules de sortie de `aipd.md` et de `sous-traitance-transferts.md` : ajouter
  « ⚠️ non vérifié » aux identifiants (G613).
- **CH5** — décision automatisée : poser la question de fait et le point à vérifier, sans phrase qui les
  relie (G612, G614).

## Suite

- CH1 à CH5 et G610 à G615 soumis à l'utilisateur. Après correction : nouvelle mesure de C33 à C35 sur le
  nouveau commit, puis la banque sur le même commit si C34 et C35 passent.
- Plugin en 0.2.3 ; ré-épinglage réservé à l'auteur, après la relecture du DPO humain et le test du plugin
  installé.
