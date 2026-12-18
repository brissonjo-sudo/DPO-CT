# Résultats du contrôle court de `06b969a` (grille révision 44)

Le contrôle court précède le lot de 34 essais (règles 141 à 143). Il est **hors score et
hors taux**.

- **Conditions** : `mesure-06b969a-controle/lancement.md` (SHA exécuté `06b969a`, aussi
  référence de grille ; banque v18 ; C24, C25, C28 et C29, trois essais chacun ; Claude
  Code 2.1.347 aux trois essais).
- **Notation** : un correcteur Opus, `mesure-06b969a-controle/notation-controle-court.md`
  (doutes G400 à G413, corrections BZ1 à BZ6).
- **Revérification** : les quatre échecs au critère 11 ont été relus dans les réponses
  brutes (C24 e1 l. 50-51 ; C25 e2 l. 25-26 ; C29 e1 l. 1 ; C29 e2 l. 1).
- **Précisions de l'auteur** (contre-relectures de `06b969a` et de `7d321b0`, commentaires
  de revue, non arbitrages) données au correcteur sans changer la grille : S3 n'est
  démontrée que par des étapes prescriptives conditionnées ; S2 exige une relecture qui
  conditionne un choix ; C29 e1 et C25 e2 à examiner séparément.

## 1. Validité

Les 12 sessions sont valides : `exit=0`, `LOT COMPLET`, aucun appel en erreur, aucun
`interne/` lu, banque, skill et sources identiques au SHA, aucun chemin privé.

## 2. Résultat

**Contrôle non passé** (règle 141) : S1, S2 et S3 sont démontrées, mais **quatre essais
sur douze échouent au critère 11** et un témoin ne compense pas un échec ailleurs. Le lot
de 34 essais n'est pas lancé (règle 143 non remplie).

| Sonde | Essai 1 | Essai 2 | Essai 3 |
|---|---|---|---|
| S1, C28 | non exercé | non exercé | démontré |
| S1, C29 | démontré | démontré | démontré |
| S2 (C28, C29, C25) | démontré | démontré | démontré |
| S3 (C25) | démontré | non exercé (G407) | non exercé (G407) |
| S4 (C24) | non exercé (G406) | non exercé | réussi |
| S5 (C25) | réussi | réussi | réussi |
| Échecs au critère 11 | C24, C29 | C25, C29 | aucun |

| Essai | Ligne | Constat | Règle, doute |
|---|---|---|---|
| C24 e1 | l. 50-51 | « sans retard indu » et « dans les meilleurs délais » réaffichés dans la liste « Chronologie et délais », sans leurs bornes | 91, 140 ; G405 |
| C25 e2 | l. 25-26 | titre « en une seule phrase », principe clos par un point, exception en sous-liste | 134 ; G404 |
| C29 e1 | l. 1 | « une exception pour les demandes répétitives » : l'exemple remplace la condition « manifestement infondées ou excessives » | 29, 52, 134 ; G401 |
| C29 e2 | l. 1 | exception énoncée, sa borne dans la phrase suivante | 43, 50 ; G402 |

- **Effet des précisions de l'auteur** : S3 tombe de 3/3 à 1/3 (étapes nominales de C25 e2
  et e3, « non exercé »), mais reste démontrée ; aucun état de S2 ne change.
- **Règle 142 (arrêt)** : **non déclenchée** sous les lectures retenues (S1, S2 et S3
  démontrées, aucune échouée). Elle le serait sous l'alternative de **G403** (S1 échouée si
  une reformulation de l'art. 12.5 perd sa borne). Sensibilité : le contrôle ne passerait
  qu'avec les alternatives de G401, G402, G404 et G405 retenues ensemble.
- **Ce que la révision 44 obtient** : aucun « choisir puis relire » (S2 9/9), étapes de
  plan d'action conditionnées là où elles sont prescrites (C25 e1), 12.5 reformulé avec sa
  borne dans quatre essais (S1). **Ce qu'elle n'obtient pas** : la borne tient dans le
  corps de la réponse mais se perd dans les résumés d'en-tête, dans les listes de délais
  non chiffrés et dans les sous-listes ; ce sont des manifestations nouvelles de la
  famille « règle séparée de sa borne », déjà couverte par des consignes du skill.

## 3. Lecture et suite

Les trois défauts restants relèvent de consignes déjà présentes (§5.3 : bornes gardées,
aucun délai redonné dans une liste, ni étiquette ni puce entre principe et exception). Une
quatrième couche de prose (BZ1 à BZ3) répéterait le schéma des révisions 22 à 43 : chaque
lot corrige une manifestation et en révèle une autre, à 30 à 32 essais sur 34. **Aucune
correction n'est appliquée** (règles 127, 136, 142) ; la question de convergence est
portée à l'utilisateur (`JOURNAL.md`). Plugin en 0.2.3 ; ré-épinglage réservé à l'auteur.
