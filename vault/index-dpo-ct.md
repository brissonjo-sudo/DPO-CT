---
tags: [skill/dpo-ct, index]
version: 0.2.5
date: 2026-12-10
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
| Mesure `b365226` (grille révision 2 : 1/12) | `../tests/comportement/resultats-b365226.md` |
| Mesure isolée `836b87b` (un essai : 5/12) | `../tests/comportement/resultats-836b87b.md` |
| Dernière mesure isolée (`6f93bbe`, deux essais : 8/12 et 4/12, stable 4/12) | `../tests/comportement/resultats-6f93bbe.md` |
| Ré-épinglage dans le plugin | `../docs/note-plugin-0.2.5.md` |
