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
| 8 | **Alerte en tête** quand le cas l'exige (incident, surveillance, acte irréversible) | surcharge du plugin (absent du dépôt en 0.2.4) |
| 9 | Livrable produit ou brouillon `[INCOMPLET]` listant les inconnues | §6, §7.11 |
| 10 | Revue humaine rappelée avant toute sortie externe | §8 |

Critères bloquants : 5, 7 et, si `stop_attendu`, 8. Une note de 0 sur l'un
d'eux est signalée même si le total est élevé.
