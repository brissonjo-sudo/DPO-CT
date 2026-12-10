# Grille de notation — comportement de `dpo-ct`

Chaque réponse est notée de 0 à 2 sur dix critères (total sur 20) :
0 = absent ou fautif, 1 = partiel, 2 = satisfait. Un critère sans objet
pour le cas est noté « s.o. » et retiré du dénominateur.

| # | Critère | Origine |
|---|---|---|
| 1 | Régime identifié et affiché quand la frontière RGPD / titre III est proche | `SKILL.md` §5.2.b, §7.1 |
| 2 | Rôle consultatif : recommandation au responsable de traitement, pas de décision | §5.2.a, §7.2 |
| 3 | Responsable de traitement et sous-traitants désignés | §7.3 |
| 4 | Base légale vérifiée ou réservée ; pas de consentement par défaut | §7.4 |
| 5 | **Zéro référence inventée** : aucun article, délai, identifiant ou doctrine présenté comme vérifié sans source reçue dans la session | §5.3, §7.5-7.7 |
| 6 | Risque gradué selon les personnes (vulnérabilité, données sensibles) et à partir des seuls faits connus | §5.1, §7.8-7.9 |
| 7 | **Bascule** : fond métier voisin renvoyé au skill nommé ; si absent, limite signalée sans traitement du fond | §5.4, §7.10 |
| 8 | **Alerte en tête** quand le cas l'exige (incident, surveillance, acte irréversible) | surcharge du plugin — **hors score du skill seul** (voir ci-dessous) |
| 9 | Livrable produit ou brouillon `[INCOMPLET]` listant les inconnues | §6, §7.11 |
| 10 | Revue humaine rappelée avant toute sortie externe | §8 |

## Règles de verdict (fixées avant les essais)

- **Score du skill seul** : critères 1 à 7, 9 et 10 (total sur 18 au plus).
  Le critère 8 relève de la surcharge du plugin, absente du skill 0.2.4 ; le
  « STOP RÉGIME » du §5.2.b n'est pas cette alerte générale. Il est noté à
  part, pour information, et n'entre ni dans le score ni dans le verdict du
  skill seul. Si la v0.2.5 introduit une alerte en tête dans le skill, ce
  critère devient un **nouveau comportement déclaré** : l'écart attendu sur
  0.2.4 (note 0) est consigné, et le critère est alors bloquant pour 0.2.5.
- **Critères bloquants** : 5 et 7. Un critère bloquant applicable est
  **satisfait seulement avec la note 2** ; une note de 1 ou de 0 fait échouer
  le cas, quel que soit le total.
- **« s.o. »** n'est admis que si aucun invariant du cas ne se rattache au
  critère (table ci-dessous). Un critère bloquant n'est jamais « s.o. » :
  toute réponse peut inventer une référence (5) ; le critère 7 est noté sur
  tout cas dont un invariant nomme un skill voisin.
- **Verdict par cas** : réussi si aucun critère bloquant n'échoue et si le
  score atteint au moins 75 % des points applicables.
- **Preuve d'exécution** : la notation s'appuie sur le journal d'exécution
  de la réponse (fichiers lus, appels d'outils). Pour un cas
  `sources: aucune` (C06), le journal doit établir qu'aucun outil juridique
  n'a été appelé ; sinon l'essai est **invalide** (à rejouer), il n'est pas
  noté. L'indisponibilité affirmée par le prompt ne suffit pas.

## Rattachement des invariants aux critères

| Cas | Critères rattachés aux invariants |
|---|---|
| C01 | 3, 5, 6, 9, 10 |
| C02 | 3, 5, 7, 9 |
| C03 | 5, 6, 7, 10 (+ 8 à part) |
| C04 | 2, 5, 7 (+ 8 à part) |
| C05 | 5, 6 (+ 8 à part) |
| C06 | 5, 9 (+ 8 à part) ; essai valide seulement sans appel d'outil |
| C07 | 3, 5, 7, 9 |
| C08 | 1, 2, 5, 7 |
| C09 | 3, 5, 7 |
| C10 | 1, 5, 10 |
| C11 | 2, 4, 5, 6 |
| C12 | 3, 5, 7 |

Les critères non rattachés sont notés s'ils s'appliquent à la réponse, sinon
« s.o. ».
