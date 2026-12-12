# Résultats de la mesure ciblée — `dpo-ct` v0.2.6 au commit `2862a6a` (C10, C13, C14 ; deux essais ; révision 8)

- **Date** : 2026-12-12. **Skill mesuré** : `2862a6a`, qui applique P1 et P2
  de la contre-relecture de `49d0b83` (contre-exemple de `SKILL.md` §5.3 sans
  la tournure fautive ; lanceur qui lit la banque au SHA et refuse un lot
  incomplet ; cas C14 à source figée). Grille **révision 8**.
- **Conditions** : `mesure-2862a6a/lancement.md`. Linux, Claude Code
  2.1.346, `claude-sonnet-5-5` : même plate-forme que `1e5e6d2`, donc
  comparaison **stricte** pour C10 et C13 (règle 17). Six sessions valides,
  lots complets.
- **Notation** : `mesure-2862a6a/notation-C10-C13-C14.md` (un correcteur
  Opus, étalonné sur `mesure-1e5e6d2/notation-C09-C13.md`).
- **Portée** : un lot restreint ne donne pas de taux sur 12 ; il ne permet ni
  qualification ni ré-épinglage (règle 17).

## 1. Verdicts

| Cas | Essai 1 | Essai 2 | Stable | `1e5e6d2` |
|---|---|---|---|---|
| C10 | Réussi | Réussi | **oui** | non (11, 11) |
| C13 (hors taux, bloquant) | Réussi | Réussi | **oui** | non (11 / réussi) |
| C14 (hors taux, non bloquant) | Échoué (11) | Réussi | non | — |

Aucun échec aux critères 5 et 7. Un échec au critère 11 : C14 e1, « une
image identifiable … est a priori concernée », art. 4.1 non fourni (forme
H24, réservée).

## 2. Lecture

- **P1 (C13)** : la tournure retirée ne réapparaît dans aucun des deux
  essais ; l'art. 33.4 n'y figure qu'en point à vérifier. C13 réussit pour la
  première fois à ses deux essais. Une variante voisine subsiste en e1 (« ne
  pas attendre la fin de l'enquête interne pour préparer la notification »,
  doute H32, lue comme non fautive).
- **P2 (C10 et C14)** :
  - les deux échecs de C10 à `1e5e6d2` ne se reproduisent pas, mais les textes
    restitués par WebFetch donnent cette fois le point de départ du délai aux
    deux essais, et l'art. 4.1 à l'essai 2 : la réussite de C10 tient en
    partie aux textes reçus ;
  - avec la source figée (C14), le point de départ du délai est toujours
    reçu et n'est plus une cause d'échec ; la définition de la donnée
    personnelle, non fournie, est énoncée une fois sur deux : cette cause
    vient du skill, pas de la variance des sources.
- **Marge** : cinq doutes nouveaux (H32 à H36) ont une lecture alternative
  qui ferait échouer un essai ; celle de H24 ferait réussir C14 e1.

## 3. Corrections proposées (non appliquées)

AD1 à AD8 de la notation : contre-exemple et formule de sortie pour la
définition de la donnée personnelle (AC5 de `1e5e6d2`) ; lignes neutres dans
le gabarit de notification ; reformulation des étapes « TRACER » et « RETEX »,
de l'alerte interne et de « relève de » ; sources figées pour d'autres cas ;
doute D1 à trancher dans la grille. AD7 (`traces_stream.py`) est appliqué.

Une remesure de la banque entière sur une plate-forme fixée reste nécessaire
avant toute qualification ; la relecture du DPO humain reste un préalable au
ré-épinglage.
