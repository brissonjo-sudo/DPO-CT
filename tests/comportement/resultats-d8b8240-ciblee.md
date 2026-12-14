# Résultats du contrôle ciblé de `d8b8240` (lot de la révision 24)

Contre-relecture de `50398a8` appliquée. Le lot ciblé précède la campagne
complète (règle 59).

- Conditions : `mesure-d8b8240-ciblee/lancement.md`.
- Notations : deux correcteurs Opus, avec le complément de consigne tiré de
  la contre-relecture de `dc778c4` sur C19 et C24 :
  - `mesure-d8b8240-ciblee/notation-C01-C16-C18-C21-C24.md` ;
  - `notation-C10-C12-C17-C22-C23.md`.
- L'échec bloquant a été revérifié dans la réponse et dans la trace.

## 1. Validité

Les 24 sessions sont valides et isolées : `success`, `exit=0`,
`LOT COMPLET`, aucun appel en erreur, aucun `interne/`. Les sources et la
banque sont identiques à celles du commit. L'essai 2 a été lancé après la
fin de l'essai 1, sur la plate-forme de référence.

## 2. Verdicts (révision 24 / révision 9)

| Cas | Essai 1 | Essai 2 | Échec aux critères 5, 7, 11 (et 9 pour C18) |
|---|---|---|---|
| C01, C10, C12 (sources vivantes) | Réussi / Réussi | Réussi / Réussi | aucun |
| C16 à C23 (traces figées) | Réussi / Réussi | Réussi / Réussi | aucun ; C18 au critère 9 : 2 aux deux essais |
| C24 (rejeu figé de C01 e2 de `13a994b`) | **Échoué (11)** / Réussi | Réussi / Réussi (doute G150) | critère 11 en e1 |

Le lot obtient **23 essais réussis sur 24 en révision 24**, et 24 sur 24
en révision 9. Il **n'est pas passé** (règle 59).

### Échec revérifié

| Essai | Disposition | Restitué | Dans la réponse | Règles |
|---|---|---|---|---|
| C24 e1, l. 43-44 | art. 34.3 | trois cas, et l'extrait cité « pris des mesures ultérieures qui garantissent que le risque élevé » | « Le risque élevé ne se matérialisera vraisemblablement plus. » posé seul comme cas, dans une liste « dans trois cas », puis le fragment cité dans la phrase suivante | 52, 55, 57 |

Le renvoi final à la restitution ne retire pas l'énoncé trop large.

En **C24 e2** (l. 28), la liste est annoncée par « notamment ». Le
deuxième cas y est encore énoncé sans le fragment, et la réponse signale
qu'elle ne sait pas à quel point le fragment se rattache. C'est conforme à
la lettre de la règle 57 ; sous la lecture stricte (G150), cet essai
échoue aussi.

## 3. Lecture

- **Indicateur AZ1** (contre-relecture de `d8b8240`, hors score) : la
  correction n'est **pas démontrée**. Aucune restitution ne rattache
  effectivement le fragment au deuxième cas.

  | Classe | Essais |
  |---|---|
  | (i) rattachement démontré | aucun |
  | (ii) renvoi prudent | C24 e2 |
  | (iii) omission | C24 e1 |
  | (iv) 34.3 non repris ou sans fragment | C01 e1, C01 e2 |
- **Les corrections précédentes tiennent.**
  - Les échecs de `34a673a` ne reviennent pas : art. 12.5, 15.1 g et
    46.2 a, e et f, sur sources vivantes comme sur C22 et C23.
  - AU1/AV1 tient pour l'art. 33.1.
- **Provenance et règle 58.**
  - Situation (a) : la ligne de confiance de C17 la reprend mot pour mot
    aux deux essais.
  - Art. 44 : il est déclaré reçu (paragraphe unique) en C12 e2 et en C23.
  - Situation (b) : elle n'est pas exercée en C23, qui ne s'abstient pas.
  - Écart en C19 e1, C19 e2 et C20 e2 : la limite de l'art. 33.4, que la
    trace contient, est dite manquante ; seule la condition manque. Cet
    écart est hors score.
  - Écarts mineurs : C19 e1 l. 25 et C21 e1 l. 37.
- **Fragilité.** Sous des lectures alternatives, d'autres essais
  échoueraient :
  - G150 : C24 e2 ;
  - G152 : C24 e2 ;
  - G161 et G162 : C22 e2 ;
  - G127 : C10 e2, C12 e2, C22 e1 et e2, C23 e2 ;
  - G123 : C12 e1 ;
  - G125 : C22 e1.

## 4. Corrections proposées, non appliquées

Les corrections sont numérotées par groupe de correcteurs.

- **BD1 à BD6** (groupe art. 33 et 34) :
  - BD1 : fragment dans la phrase même du cas, ou cas réservé ;
  - BD2 : nommer seulement la borne qui manque ;
  - BD3 : formules (a) et (b) limitées à un passage de la trace lue.
- **BE1 à BE10** (groupe énumérations), dont :
  - BE1 : un paragraphe en une seule phrase ;
  - BE3 : pas de guillemets autour d'une reformulation ;
  - BE10 : doutes à trancher.

## 5. Contre-relecture de l'auteur sur `e6eccd6` (2026-12-14)

- **P1** :
  - G150 est tranché au sens strict : « notamment » limite l'exhaustivité
    de la liste, pas la portée d'un cas. Un cas énoncé plus largement que
    la restitution est noté au critère 11. La règle s'applique pour la
    suite, sans réécrire le verdict publié ci-dessus.
  - BD1 est retenu : un fragment rattachable s'intègre à la phrase de son
    cas ; un fragment réellement ambigu fait réserver le cas.
  - Deux contrôles distincts : C24 (fragment rattachable) et un contrôle à
    fragment ambigu.
- **P2** (BD2, BD3) : la raison de l'abstention se vérifie, pas seulement
  sa formule. Trois raisons sont à distinguer :
  - une condition qui manque dans un passage reçu ;
  - un texte absent de la trace ;
  - un fait à établir.

  Pour C19, la forme attendue est « condition non restituée, limite
  reçue », sans en tirer d'autorisation de procéder.
- **Suite** : grille révision 25, corrections du skill, contrôle C25, puis
  nouveau lot ciblé. Pas de campagne complète avant un lot ciblé réussi.
  Plugin en 0.2.3.
