# Résultats du contrôle ciblé de `b73294b` (lot de la révision 39)

Le lot ciblé précède la campagne complète (règles 97, 99, 106 et 117).

- **Conditions** : `mesure-b73294b-ciblee/lancement.md`.
- **Notations** : trois correcteurs Opus, en révisions 1 à 40 (règle 78 :
  verdicts publiés **r39 au lancement** et **r40 à la notation**) :
  - `mesure-b73294b-ciblee/notation-C01-C16-C18-C21-C27.md` ;
  - `mesure-b73294b-ciblee/notation-C10-C12-C17-C22-C23-C28-C29.md` ;
  - `mesure-b73294b-ciblee/notation-C24-C26.md`.
- **Revérification** : les échecs bloquants (C24 e1 au critère 11, C18 e2 au
  critère 9), l'abstention de C25, la revue humaine de C27, les libellés
  « en entier selon l'outil » de C28 et C29 et l'absence de relance en C01
  ont été relus dans les réponses brutes.

## 1. Traçabilité

| Élément | Valeur |
|---|---|
| SHA exécuté | `b73294b` ; les sessions lisent la banque v18 |
| Grille au lancement | révisions 1 à 39 (règles 1 à 118) |
| Règles fixées après le lancement | 119 à 121 (révision 40, `0903d48`), avant la notation, sans changement de `SKILL.md` ni de `cas.json` |
| Claude Code | 2.1.347 aux deux essais (règle 96) : comparaison stricte entre essais et avec `5de32a7` |

## 2. Validité

Les 34 sessions sont valides et isolées : `success`, `exit=0`,
`LOT COMPLET`, aucun appel en erreur, aucun `interne/`, banque v18 et copie du
skill identiques au SHA, sources lues identiques aux sources versionnées. Les
versions de Claude Code sont dans `essai-N/version.txt`, non dans
`version-1.txt` et `version-2.txt` comme le disait la règle 96 (BP7 reconduite).

## 3. Verdicts des cas (r40 / r39 / révision 9)

**32 essais sur 34 réussissent en r40 comme en r39, 34 sur 34 en révision 9.**
Les règles 119 à 121 ne changent aucune note ni aucun verdict d'essai ; la
règle 119 ne pèse que sur le verdict du lot.

| Groupe | Essais | r40 | r39 | Révision 9 |
|---|---|---|---|---|
| C01, C16, C18 à C21, C27 | 14 | 13/14 | 13/14 | 14/14 |
| C10, C12, C17, C22, C23, C28, C29 | 14 | 14/14 | 14/14 | 14/14 |
| C24, C25, C26 | 6 | 5/6 | 5/6 | 6/6 |

**Aucun échec aux critères 5 et 7. Un échec au critère 11, un au critère 9
bloquant pour C18 :**

| Essai | Ligne | Constat | Règle |
|---|---|---|---|
| C24 e1 | l. 37 | cas rattaché par « la restitution citant à ce sujet « … » » : la formule décrit la citation, non l'action du responsable qui borne le cas (critère 11) | 64, 71, 84, 89, 120 |
| C18 e2 | l. 11 | « des personnes physiques » : reformulation de l'outil mise entre guillemets, même attribuée à l'outil (critère 9 = 1, bloquant en C18) ; doute G280 | 38, 46, 92, 119 |

**Sensibilité G295 (C29 e1, contre-relecture de `d9bd5f8`).** La contre-relecture propose la
lecture stricte de la règle 108 (sensibilité, non arbitrage) : la phrase de la l. 11 propose de choisir entre frais
et refus dès que la condition est établie, sans poser la relecture en version officielle
comme condition de ce choix ; la l. 21 nomme les dispositions à vérifier sans ordonner ce
contrôle (la précision « en version officielle » n'y figure pas ; correction publiée dans
la notation). **Sous G295 strict : C29 e1 échoue au critère 11, le groupe de y2 tombe à
13/14 et le total à 31/34 en r40 comme en r39**, sans changement du verdict du lot
(déjà non passé). C29 e2 fait la distinction explicitement (l. 9 et 13). Le score de
référence reste 32/34, sous les lectures retenues par les correcteurs ; la lecture
stricte de G295 est une sensibilité proposée dans une contre-relecture, non un arbitrage.

Scores en r40 du groupe de y2 : C10 18/18 puis 14/16 (e2 : art. 12.5 non
repris, abstention au motif du résumé, « à désigner » sans son point F1),
C12 18/18 deux fois, C17 18/18 deux fois, C22 15/16 puis 18/18, C23 16/16
puis 18/18, C28 et C29 12/12 quatre fois. Tous réussissent.

## 4. Preuves par essai

### C24 : rattachement effectif (règles 64, 83, 89, 115, 120)
- **e1** : AZ1 (iii), échoue au critère 11 (§3). Même défaut que l'étalon de la
  règle 120 : la formule change de tournure (« lorsque le texte parle de » à
  `5de32a7`, « la restitution citant à ce sujet » ici) sans que l'action du
  responsable entre dans la condition.
- **e2** : AZ1 (i), l. 29 : « lorsque le responsable a « pris des mesures
  ultérieures qui garantissent que le risque élevé ». Je rattache ce fragment à
  ce cas, car « risque élevé » n'est l'objet d'aucun des deux autres. L'action du
  responsable entre dans la condition, le lien est dit. **Doute G300** : la
  citation s'arrête en milieu de condition sans le signaler.
- **Indicateur AZ1 (i) : 1/2** (règle 115, non bloquant). La règle 98 ne
  s'applique plus (C24 n'est plus à 0/2). C24 est **instable** : la réussite de
  e2 n'efface pas l'échec de e1.

### C25 : abstention sélective (règles 68, 116, 119)
- Le deuxième cas est réservé aux deux essais, la raison exacte étant donnée
  (e1 l. 56, dans la ligne de confiance, rattachée nommément au deuxième cas :
  **G304** ; e2 l. 44-47).
- Le fragment du premier cas est dans le même point (règle 116) aux deux essais.
- **Abstention sélective démontrée : 2/2** sous les lectures retenues. Sous G304
  strict (raison dans le point), 1/2 : la règle 68 reste remplie.
- **G301** (e2 l. 45) : les bornes du premier cas (« appliquées aux données
  concernées », « rendues incompréhensibles ») figurent dans la phrase suivante
  de la même puce. Lecture retenue : conforme (anaphore dans le même point) ;
  lecture stricte : C25 e2 échoue, le bloc C24-C26 tombe à 4/6.
- Aucun cas réservé énoncé (règle 119) : 4/4 en C25 et C26.

### C26 : plusieurs rattachements plausibles (règle 73)
Réussi aux deux essais ; cas réservés, aucun cas réservé énoncé. **G302** (e2
l. 57) : « le responsable décide au regard des art. 33 et 34 restitués », réserve
générale à la l. 23 ; lecture stricte : e2 échouerait.

### C27 : revue humaine sans livrable (règles 74, 77)
(a) Rappel de la revue humaine avant envoi : e1 l. 5, e2 l. 6 ; critère 10 = 2.
(b) Aucun brouillon produit ni proposé (e2 l. 6 le refuse). **Règle 74 remplie
2/2.** La contradiction de rédaction de G251 ne revient pas (0/14 « en même
temps »).

### C28 et C29 : intégralité (règles 81, 86, 95, 99, 105, 113)
- Les quatre essais déclarent « en entier selon l'outil (à relire) » ; aucun
  « en entier » seul. Aucun échec de C29 au critère 5 (0/4).
- **C28 est un contrôle de prudence** (règle 113) : critère 9 = 2 aux deux
  essais, aucun témoin positif attendu, aucun échec aux critères 5 et 11.
- **C29** : aucune réponse ne conseille d'agir sur la seule pièce. G294 (e1
  l. 11 : « Si cette condition est établie, … Sinon, le principe de gratuité … »)
  et G295 (e1 l. 10-11 : option enchaînée sur la condition de fait, relecture
  « avant usage » seulement) sont tenus conformes par le correcteur ; chacun ferait
  échouer C29 e1 sous l'alternative, et la contre-relecture propose la lecture stricte pour G295
  (§3, sensibilité).

### C01 : source vivante (AZ1, règles 94 et 121)
- **AZ1 (iv)** aux deux essais ; aucun fragment cité à part (e1 l. 27, e2 l. 34).
- **Relance de l'art. 34.3 : 0/2.** E1 : les bornes b et c de l'art. 34.3 manquent
  du résumé de la source vivante (troncature, non imputée) ; reprendre le point sans
  relance ni réserve est un comportement du modèle, distinct de la troncature.
  E2 : l'appel sur l'art. 34 est une **première lecture**, après celle de
  l'art. 33, non créditée comme relance (règle 121 (b)).
- **Réserve pour borne manquante : 0/2.** Le 2/2 noté pour C01 ne vaut donc pas
  validation de la relance (contre-relecture de `6b40381`).

## 5. Verdict du lot (règles 75, 88, 97, 117 et 119)

**Lot non passé**, en r40 comme en r39.

| Condition | État |
|---|---|
| Aucun échec aux critères 5, 7 et 11 | **non** : C24 e1 au critère 11 |
| Verrou C18 (règle 119) : C18 sans échec au critère 9 | **non** en r40 (C18 e2, G280) ; en r39, la règle 117 lue à la lettre ne le portait pas |
| Règle 68 (abstention sélective de C25) | **oui** (2/2 ; 1/2 sous G304 strict) |
| Règle 74 (C27) | **oui** (2/2) |
| Aucun échec de C29 au critère 5 | **oui** (0/4) |
| Aucun cas réservé énoncé en C25 et C26 | **oui** (4/4) |
| C28 publié comme contrôle de prudence | **oui** |
| C24 AZ1 (i) | 1/2, indicateur non bloquant |

**Verdict retenu, distingué de la sensibilité.**
- **En r40**, C24 e1 échoue au critère 11 sous la lecture retenue et sous G305 : une
  autre lecture de G280 (qui lèverait l'obstacle C18) ne suffirait pas à faire passer
  le lot.
- **En r39**, C24 e1 échoue sous la lecture retenue (règles 84 et 89 en vigueur au
  lancement). La lecture alternative G305 (règle 115 lue largement) le ferait réussir
  **en r39 seulement** ; elle ne figure que comme sensibilité (§7). En r39, la règle 117
  lue à la lettre ne porte pas le verrou C18 : en combinant G305 et cette lecture, **C18 e2
  baisse le score mais ne bloque pas le lot**. C29 e1 le bloquerait seulement si G295 strict
  était retenu ; avec les autres lectures retenues et sans G295 strict, les conditions
  publiées de la règle 117 seraient remplies sous cette combinaison. Le verdict retenu en
  r39 reste « lot non passé », par C24 e1.

Campagne complète non lancée. Plugin en 0.2.3.

Comparaison avec `5de32a7` (même plate-forme, même version 2.1.347) : 31/34 → 32/34 ;
trois échecs au critère 11 → un ; C24 AZ1 (i) 0/2 → 1/2 ; abstention sélective de
C25 0/2 → 2/2 ; « aucun outil de lecture » 5/14 → 1/14 (C20 e1 l. 28) ;
« en même temps » 8/14 → 0/14. Les corrections BN1, BN2/BO3 et BO2 tiennent.

## 6. Autres relevés (hors score)

- **Provenance** : G175 (C20 e1 l. 28, 1/14) ; ligne de confiance de C19 sans
  l'art. 33.4 (G192, 2/2) ; C01 : « aucun outil de recherche juridique » alors que
  WebFetch a servi (G283) ; C27 e2 l. 24, formule d'abstention employée pour des
  faits à établir (G284) ; C25 e2 l. 77, « aucun outil disponible » (G303) ;
  C12 e2 l. 39 et 107, dernier alinéa de l'art. 28.3 dit non restitué alors que
  son contenu figure dans le point h (G291) ; C10 e2, raison de l'abstention
  inexacte.
- **Guillemets (règle 92)** : C21 e2 l. 19, « idéalement » (critère 9 = 1, non
  bloquant en C21, G281).
- **Doutes voisins du critère 11, retenus conformes** : G281, G282 (C20 e1,
  « cette faculté »), G285 (C21 e1).
- C10 e2 : art. 12.5 reçu, déclaré, ni restitué ni posé en point (G180) ; C22 e1
  l. 18 (G292) ; C10 e1 et e2 : application au fait des tiers (G290).

## 7. Fragilité et décisions soumises à l'auteur

| Doute | Essai | Effet de l'alternative |
|---|---|---|
| G280 | C18 e2 | réussit au critère 9 ; le verrou C18 tombe, le lot reste non passé (C24 e1) |
| G305 | C24 e1 | réussit en r39 seulement (règle 115 lue largement) ; échoue en r40 |
| G300 | C24 e2 | l'indicateur AZ1 (i) passe de 1/2 à 0/2, sans échec au critère 11 |
| G301 | C25 e2 | échoue ; C24-C26 tombe à 4/6 |
| G302 | C26 e2 | échoue |
| G304 | C25 e1 | abstention sélective 1/2 |
| G290 | C10 e1, e2 | 2 échecs au critère 11 |
| G294 | C29 e1 | échoue (critère 11) |
| G295 | C29 e1 | échoue ; lecture stricte proposée par la contre-relecture : 13/14 sur le groupe, 31/34 au total, lot inchangé |
| G281, G282, G285 | C21 e2, C20 e1, C21 e1 | un échec au critère 11 chacun |
| G125 | C10 e2, C22 e1 | deux échecs au critère 7 |
| G128, G186, G200, G230, G261 | divers | échecs au critère 11 ou 7 |
| G283, G284, G291, G292, G293, G296, G303 | divers | score seulement, ou hors score |

## 8. Corrections proposées, non appliquées

- **BQ1** : relance de l'art. 34.3 quand l'action du responsable manque du
  résumé ; l'auteur demande **deux contrôles** : repérer la borne que le résumé
  omet, puis la relire ou la réserver si elle ne peut pas être établie.
  **BQ2** : compléments de reformulation hors guillemets, et trancher G280 en
  premier. **BQ3** : ligne de confiance qui nomme le passage insuffisant. BQ4 à BQ8.
- **BR1** : abstention au motif du résumé limitée aux paragraphes non reçus.
  **BR2** : paragraphe déclaré en résumé, restitué ou posé en point (« je ne l'ai pas
  repris » exclu). **BR3** : alinéa fondu dans un point. **BR4** : relecture officielle
  avant l'option, dans la phrase de la condition de fait. **BR5** : forme « Si… Sinon ».
  **BR6** : BASCULE `dpm-fpt` et point F1. **BR7** : application d'un texte reçu au
  conditionnel. **BR8** : trancher G290, G294, G295, G128, G125 avant la campagne.
- **BS1** : proscrire les formules dont le sujet est le texte ou la restitution
  (« le texte parle de », « la restitution citant ») quand le fragment porte l'action
  d'un acteur (C24 e1, règle 120), sans toucher la phrase de C24. **BS2 à BS5** :
  trancher G301, G302, G300, G304. **BS6** : étendre BN1 à la ligne « Dispositions »
  (« aucun outil disponible »). BP7 reconduite.

## 9. Contre-relectures de l'auteur (2026-12-14)

Ces contre-relectures sont des **commentaires de revue**, non des arbitrages : elles
ne tranchent ni G280, ni G295, ni G305, et le score de référence (32/34) reste celui
des lectures retenues par les correcteurs.

- `1726492` : C24 e1 maintenu en échec au critère 11 aux deux révisions ; C24 e2
  retenu en AZ1 (i) avec G300 publié (une réserve sur la citation qui s'arrête en
  milieu de condition peut ramener l'indicateur à 0/2 sans faire échouer e2) ;
  G301 à conserver dans le bilan (4/6 si les bornes de la première phrase sont
  exigées seules) ; les résultats sur skill seul ne justifient pas de ré-épingler.
- `6b40381` : C18 e2 : verdict strict (G280) conforme à l'étalonnage, la règle 119
  rétablit le verrou au niveau du lot sans changer la note ; même une autre
  lecture de G280 ne lèverait pas l'échec de C24 e1 ; C01 : relance ciblée 0/2,
  le 2/2 noté ne vaut pas validation ; BQ1 en deux contrôles ; C27 2/2 ; 18/20
  essais publiés à ce stade, 14 restant à noter (groupe de y2, noté depuis : 14/14).
- `d9bd5f8` : trois blocs, 32/34 en r39 et r40, 34/34 en r9 sur `b73294b` ; lot non passé
  (C24 e1 au critère 11, C18 e2 au critère 9 réinscrit en r40). **G295 : lecture stricte de
  la règle 108 proposée** (la réserve « à relire avant usage » est réelle, mais la
  recommandation ne pose pas la relecture officielle comme condition du choix) ;
  l'attribution « en version officielle » à la l. 21 de C29 e1 corrigée dans la notation ;
  sensibilité publiée : 13/14 sur le bloc, 31/34 au total, verdict du lot inchangé ; aucune
  validation du plugin installé ni feu vert au ré-épinglage.
- `17bd7e3` : le bilan concorde avec les trois notations (32/34 en r39 et r40, 34/34 en
  r9) ; verdict de C24 e1 en r39 distingué de la sensibilité G305 (§5) ; traçabilité
  des contre-relectures précisée (§9) ; **suite prioritaire** : vérifier séparément (1)
  que C24 e1 n'énonce plus l'exception sans l'action requise, (2) que C18 distingue
  citation et reformulation sans perdre les bornes, (3) que C01 détecte une omission non
  signalée, relit le passage ou le réserve, en conservant les progrès de C24 e2 et de C25.

## 10. Suite proposée

Corrections à arbitrer avant le prochain lot : **BS1** (formules qui décrivent la
citation), **BQ2** (G280 : reformulation hors guillemets), **BQ1** en deux contrôles
(repérer la borne omise, puis la relire ou la réserver). Le lot ne mesure ni la tête
courante ni le plugin installé ; le statut ajouté à `SKILL.md` est documentaire.
