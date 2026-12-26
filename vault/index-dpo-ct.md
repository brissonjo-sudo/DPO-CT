---
tags: [skill/dpo-ct, index]
version: 0.2.10
date: 2026-12-26
---

# Index — skill `dpo-ct`

> Hub de navigation du dépôt. **Aucun contenu métier ici** : uniquement des
> pointeurs. Le vault n'est pas packagé à l'exécution.

## Couche 1 — routeur

| Besoin | Fichier repo |
|---|---|
| Qualifier une situation, détecter les frontières, orienter | `../references/analyse-situation.md` |

## Couche 2 — branches

| Besoin | Fichier repo |
|---|---|
| Gouvernance et registre | `../references/gouvernance-registre.md` |
| AIPD | `../references/aipd.md` |
| Droits des personnes | `../references/droits-personnes.md` |
| Sous-traitance et transferts (frontière `dcp-fpt`) | `../references/sous-traitance-transferts.md` |
| Sécurité des traitements (frontière `dsi-fpt`) | `../references/securite-traitements.md` |
| Violations | `../references/violations.md` |
| Relations avec la CNIL | `../references/relations-cnil.md` |
| Traitements des collectivités | `../references/secteur-collectivites.md` |
| Sources et vérification | `../references/socle-sources-verification.md` |
| Gabarit de conception des branches (méta) | `../references/_gabarit-branche.md` |

## Couche 3 — générateurs

Dossier `../assets/` (six modèles de livrables).

## Frontières

`SKILL.md` §5.4 : `dpm-fpt`, `drh-fpt`, `dsi-fpt`, `dirfi-fpt`, `dcp-fpt`,
`recherche-juridique`.

## Review et mesure

| Besoin | Fichier repo |
|---|---|
| Dernière review complète (constats, scores, réserves) | `../docs/review-2026-12-10.md` |
| Banque de cas et grille de notation | `../tests/comportement/` |
| Cas nouveaux C36 à C45 et réserve : origine et tirage | `../tests/comportement/cas-nouveaux-origine.md` |
| Comparaison sur les cas nouveaux (fautes graves : 0.2.9 5/30, plugin installé 25/30, 0.2.3 seule 30/30 ; ré-épinglage empêché) | `../tests/comportement/resultats-d19583c-nouveaux.md` |
| Seconde comparaison (fautes graves : 0.2.9 1/30, contesté, plugin installé 28/30 ; utilité 67 % contre 87 % ; ré-épinglage en attente du DPO humain) | `../tests/comportement/resultats-28e0914-nouveaux.md` |
| 45 essais exigés sur la 0.2.9 (1 à faute grave, 5 à faute mineure ; seuil non atteint, ré-épinglage non autorisé) | `../tests/comportement/resultats-546d795.md` |
| 45 essais refaits après CQ1 à CQ4 (1 à faute grave, 3 à faute mineure ; seuil non atteint, ré-épinglage non autorisé) | `../tests/comportement/resultats-7449ba3.md` |
| Dernières vérifications de l'exception (fautes graves : skill seul 4/30, dans le plugin 0/30, plugin installé 28/30 ; installation empêchée) | `../tests/comportement/resultats-7449ba3-verifications.md` |
| Avis de cinq modèles d'IA sur les doutes de notation (synthèse) | `../docs/relecture-dpo/synthese-panel-2026-12-24.md` |
| Mesure `b365226` (grille révision 2 : 1/12) | `../tests/comportement/resultats-b365226.md` |
| Mesure isolée `836b87b` (un essai : 5/12) | `../tests/comportement/resultats-836b87b.md` |
| Mesure isolée `6f93bbe` (v0.2.5, deux essais : stable 4/12) | `../tests/comportement/resultats-6f93bbe.md` |
| Dernière mesure isolée (`99d9170`, v0.2.6 : 9/12 et 9/12, stable 8/12 ; seuil 9/12) | `../tests/comportement/resultats-99d9170.md` |
| Mesures de `68eeb47` (v0.2.6, deux lots : stable 12/12 et 12/12 ; ré-épinglage autorisé au sens de la grille) | `../tests/comportement/resultats-68eeb47.md`, `../tests/comportement/resultats-68eeb47-b.md` |
| Mesure du volet IA de la 0.2.8 (`973ba09` : C33 2/2, C34 0/2, C35 1/2 ; ré-épinglage non autorisé) | `../tests/comportement/resultats-973ba09-ia.md` |
| Mesure du volet IA de la 0.2.9 (`9a4b13d` : C33 2/2, C34 1/2, C35 2/2 ; ré-épinglage non autorisé) | `../tests/comportement/resultats-9a4b13d-ia.md` |
| Seconde mesure du volet IA de la 0.2.9 (`7d9c892` : C33 2/2, C34 0/2, C35 2/2 ; ré-épinglage non autorisé) | `../tests/comportement/resultats-7d9c892-ia.md` |
| Troisième mesure du volet IA de la 0.2.9 (`b8ae22e` : C34 2/2, C35 2/2, dépendant de G638 ; banque non rejouée) | `../tests/comportement/resultats-b8ae22e-ia.md` |
| Campagne complète de la 0.2.9 (`2e09f5a` : stable 7/12, C34 2/2, C35 2/2 ; banque non qualifiée, ré-épinglage non autorisé) | `../tests/comportement/resultats-2e09f5a.md` |
| Seconde campagne complète de la 0.2.9 (`3cfe4ca` : stable 7/12, C34 2/2, C35 2/2, C18 0/2 ; banque non qualifiée, ré-épinglage non autorisé) | `../tests/comportement/resultats-3cfe4ca.md` |
| Mesure de référence de la 0.2.3 et comparaison avec la 0.2.9 (essais à faute grave : 39/39 contre 3/26 ; n'autorise pas le ré-épinglage) | `../tests/comportement/resultats-5b33862-reference.md` |
| Dossier de relecture du DPO humain (document 1 : questions, à remplir avant d'ouvrir le document 2 : résultats et avis) | `../docs/relecture-dpo/` |
| Second avis de cinq IA sur la version finale de la 0.2.9, à l'origine de la 0.2.10 | `../docs/relecture-dpo/synthese-version-finale-2026-12-26.md` |
| Intégration de la 0.2.9 dans le plugin, par exception (les notes antérieures sont historiques) | `../docs/note-plugin-0.2.9.md` |
| Ré-épinglage dans le plugin, note 0.2.6 (historique) | `../docs/note-plugin-0.2.6.md` |
