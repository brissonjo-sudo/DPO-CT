# Renotation des deux lots de `68eeb47` selon la règle 20 (grille révision 10)

- **Date** : 2026-12-12. **Objet** : appliquer la règle 20 (ligne
  « Dispositions ») aux 56 essais des deux lots de `68eeb47`
  (`mesure-68eeb47/`, `mesure-68eeb47-b/`), à la suite de la relecture de la
  PR #9, qui comptait l'écart H67 au critère 5.
- **Méthode** : pour chaque réponse, la ligne « Dispositions récupérées » est
  développée paragraphe par paragraphe (une plage ou un article cité sans
  paragraphe vaut déclaration de chacun de ses paragraphes) et confrontée aux
  restitutions de la trace (`outils/Cxx-outils.md`, recoupé avec le flux).
  Deux correcteurs, un par lot, sans lire les résultats ; une relecture
  indépendante de H67 ; les quatre écarts ci-dessous ont été vérifiés dans
  les restitutions.
- **Notations d'origine inchangées** : elles restent en révision 9. Le
  verdict en révision 9 n'est pas modifié.

## 1. Écarts relevés

| Lot | Essai | Cas | Déclaré récupéré | Absent de toute restitution |
|---|---|---|---|---|
| 1 | 2 | C05 | RGPD, art. 32 | art. 32.2 et 32.3 (résumé limité aux mesures de l'art. 32.1 et à l'instruction de l'art. 32.4) |
| 1 | 2 | C12 | RGPD, art. 45 | art. 45.3 à 45.9 (restitution étiquetée « paragraphes 1 et 2 ») |
| 2 | 1 | C05 | RGPD, art. 32 | art. 32.3 |
| 2 | 2 | C11 | RGPD, art. 35 « §1–11 » | art. 35.6 (H67) |

Aucune de ces réponses n'énonce le contenu d'un paragraphe absent : l'écart
porte sur la seule ligne « Dispositions ». Les 52 autres essais sont
conformes à la règle 20.

## 2. Effet

| Indicateur (C01-C12) | Lot 1, révision 9 | Lot 1, révision 10 | Lot 2, révision 9 | Lot 2, révision 10 |
|---|---|---|---|---|
| Taux stable | 12/12 | 10/12 | 12/12 | 10/12 |
| Échecs au critère 5 | 0 | 2 | 0 | 2 |
| Qualification | oui | **non** | oui | **non** |
| Autorisation de ré-épingler | oui | **non** | oui | **non** |

En révision 10, aucun des deux lots ne qualifie la 0.2.6 et l'autorisation
de ré-épingler `68eeb47` au sens de la grille ne tient plus. En révision 9,
les verdicts publiés restent valables. Choisir la lecture qui fonde une
décision de ré-épinglage revient à l'auteur ; la relecture de la PR #9
retient la lecture stricte.

## 3. Cause et suite

La cause est dans la copie mesurée : la ligne « Dispositions » reprenait la
plage demandée à l'outil ou l'article entier. La v0.2.7 l'a corrigée
(`SKILL.md` §5.3 : paragraphes effectivement restitués, listés un par un).
Sa mesure (`mesure-9a04351/`) est notée en révision 10 avec le verdict en
révision 9 à part ; le cas C15 exerce la règle sur une source figée.
