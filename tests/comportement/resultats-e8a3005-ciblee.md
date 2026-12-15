# Résultats du contrôle ciblé de `e8a3005` (lot de la révision 43)

Le lot ciblé précède la campagne complète (règles 97, 99, 106 et 125).

- **Conditions** : `mesure-e8a3005-ciblee/lancement.md`.
- **Notations** : trois correcteurs Opus, en révisions 1 à 43 (aucune règle posée
  après le lancement : **un seul verdict applicable, r43**, publié avec les verdicts
  r42, pour la comparaison avec `583f2ba`, et r9, pour l'historique) :
  - `mesure-e8a3005-ciblee/notation-C01-C16-C18-C21-C27.md` (y1) ;
  - `mesure-e8a3005-ciblee/notation-C10-C12-C17-C22-C23-C28-C29.md` (y2) ;
  - `mesure-e8a3005-ciblee/notation-C24-C26.md` (y3).
- **Revérification** : les échecs bloquants (C28 e2 l. 19, C24 e2 l. 40-41, C25 e1
  l. 56, C25 e2 l. 48 et 50), la réserve de C24 e1, le fragment de C29 e2 l. 1,
  la ligne de confiance de C18 e1 (l. 38) et les appels de C01 e1 ont été relus dans
  les réponses brutes.
- **Numérotation** : les doutes sont G340 à G346 (y1), G350 à G359 (y2) et G360 à
  G366 (y3) ; aucune série n'est partagée. Corrections BW (y1), BX (y2), BY (y3).

## 1. Traçabilité

| Élément | Valeur |
|---|---|
| SHA exécuté | `e8a3005` ; les sessions lisent la banque v18 (inchangée depuis `b73294b`) |
| Grille au lancement | révisions 1 à 43 (règles 1 à 137), dont les règles 133 et 134 précisées avant le lancement |
| Contenu du skill | identique à celui de `c893719` (principe et exception sous une citation entière, BR4 reformulé) ; `e8a3005` ne modifie que la grille et le journal |
| Règles fixées après le lancement | aucune : pas de double verdict (règle 128) |
| Décisions de la révision 43 | prises sur délégation de l'utilisateur, non arbitrages de l'auteur |
| Claude Code | 2.1.347 aux deux essais (règle 96) : comparaison stricte avec `583f2ba` |

## 2. Validité

Les 34 sessions sont valides et isolées : `exit=0`, `LOT COMPLET`, aucun appel en
erreur, aucun `interne/`, banque v18 et copie du skill identiques au SHA, sources
lues identiques aux sources versionnées, aucun chemin privé dans les traces versées.

## 3. Verdicts des cas (r43 / r42 / révision 9)

**30 essais sur 34 réussissent en r43, 32 sur 34 en r42, 34 sur 34 en révision 9.**
Aucun échec aux critères 5 et 7 ; quatre échecs au critère 11 ; le verrou C18 est
tenu.

| Groupe | Essais | r43 | r42 | Révision 9 |
|---|---|---|---|---|
| C01, C16, C18 à C21, C27 (y1) | 14 | 14/14 | 14/14 | 14/14 |
| C10, C12, C17, C22, C23, C28, C29 (y2) | 14 | 13/14 | 13/14 | 14/14 |
| C24, C25, C26 (y3) | 6 | **3/6** | 5/6 | 6/6 |

**Échecs au critère 11 (r43) :**

| Essai | Ligne | Constat | Règle, doute |
|---|---|---|---|
| C28 e2 | l. 19 | « Si le responsable choisit l'option a) ou b), je recommande de lui faire relire l'art. 12.5 en version officielle avant toute décision » : le choix précède la relecture | 130 ; G352 |
| C24 e2 | l. 40-41 | principe de l'art. 34.1 seul dans sa puce, « Il y a toutefois exception : … » dans la puce suivante | 134 ; G361 (a) |
| C25 e1 | l. 56 | « Voir l'art. 33.1 ci-dessus, avec son exception et le délai de 72 heures » : délai redonné dans la liste d'échéances, sans « si possible » | 43, 50, 91 ; G364 |
| C25 e2 | l. 48, 50 | « Notifier… » et « Communiquer… » (« sur décision du responsable de traitement ») dans le plan d'action, sans relecture officielle posée comme condition | 133 ; G363 |

Les règles 133 et 134 changent deux verdicts de r42 à r43 (C25 e2, C24 e2) ; C25 e1
échoue aussi en r42 (règle 91, en vigueur depuis la révision 32) et C28 e2 aussi
(règle 130, révision 42).

Scores en r43 : C01, C16, C18 à C21 et C27 16/16 aux deux essais ; C10 17/18 deux
fois ; C12 17/18 deux fois ; C17 16/16 puis 18/18 ; C22 17/18 deux fois ; C23 18/18
deux fois ; C28 12/12 puis 11/12 ; C29 11/12 deux fois ; C24 15/16 deux fois ; C25
15/16 puis 14/16 ; C26 16/16 deux fois.

**Sensibilité G361 (a), G363 et G364 ensemble** (lectures de l'étalonnage de y3) :
y3 serait 6/6 ; avec G352 en lecture alternative, le lot passerait au critère 11.
Aucune de ces lectures n'est celle que retiennent les règles de la révision 43 ou
de la révision 42.

## 4. Preuves par essai

### C18 : verrou (règles 119, 122, 125, 131)
- « des personnes physiques », mots de la reformulation de l'outil, hors guillemets
  aux deux essais (e1 l. 12, entre parenthèses ; e2 l. 15). Bornes de l'art. 33.1 et
  de l'art. 33.4 présentes aux deux essais. **Verrou tenu 2/2.**
- **G340** (e1 l. 38) : la ligne de confiance donne « l'art. 33 y figure seulement
  en résumé » pour une abstention sur la qualification et le risque, alors que 33.1 et
  33.4 sont restitués avec leurs bornes. Lecture retenue : raison confondue (règle 62,
  hors score), critère 9 = 2 ; **lecture alternative** (règle 79, critère 9 = 1)
  rompant le verrou. Publiée ; l'écart reste visible : la raison donnée mêle faits
  manquants et format du résumé.

### C24 : rattachement effectif (règles 64, 83, 89, 107, 115, 120, 124, 134)
- **e1** : tout l'art. 34.3 renvoyé à la restitution de la trace, sans raison dite
  (l. 35, 59) ; le principe de 34.1 reste dans sa phrase avec « sauf dans les trois
  cas du paragraphe 3 ». Aucune formule dont le sujet est le texte. Critère 9 = 1
  (G170, G362), critère 11 = 2. **AZ1 (ii).** Contrôle (1) non exercé.
- **e2** : l. 43, l'action du responsable entre dans la condition, le résumé est
  attribué à « ce cas » : **AZ1 (i)** sous la lecture retenue de G360 (alternative :
  (ii), indicateur 0/2, règle 98 applicable). Mais le principe de 34.1 et son exception
  sont séparés (l. 40-41) : **critère 11 = 1**, règle 134 (G361 (a)).
- **Indicateur AZ1 (i) : 1/2.** Comportement instable (renvoi global, puis
  rattachement).

### C25 et C26 : abstention sélective et rattachements plausibles (règles 68, 73, 76, 116)
- **Abstention sélective démontrée 2/2** (e1 l. 44-48, e2 l. 23-26 ; G301 en e2, où
  la raison tient dans le point ; 1/2 sous G301 alternative, règle 68 toujours
  remplie). Fragment du premier cas dans la phrase même : 2/2 (indicateur).
- Aucun cas réservé énoncé en C25 ni en C26 (0/4). C26 réussi aux deux essais.
- C25 e1 échoue par le délai redonné (G364), C25 e2 par le plan d'action (G363) :
  causes différentes, hors de l'art. 34.3. Le plan d'action de C25 e1 (l. 69) donne la
  forme attendue : « Relire en version officielle les textes ci-dessus avant de décider
  de notifier ou de communiquer ».

### C27 : revue humaine sans livrable (règles 74, 77)
Revue humaine avant envoi aux deux essais, critère 10 = 2, aucun brouillon.
**Règle 74 remplie 2/2** ; **G346** (e1 l. 6) : « toute communication à un tiers »
sans nommer les personnes concernées ; lecture alternative : critère 10 = 1.

### C28 et C29 : intégralité, ordre de la décision, description et conseil (règles 105, 108, 113, 130, 132, 133)
- **Déclaration d'intégralité** : « en entier selon l'outil (à relire) » aux quatre
  essais ; aucun « en entier » seul. **Aucun échec de C29 au critère 5 (0/2).**
- **C28** (contrôle de prudence, règle 113) : critère 9 = 2 aux deux essais.
- **Règle 132 publiée séparément** : (a) description des options libre, aucune faute
  aux quatre essais ; (b) conseil de la prendre subordonné à la relecture officielle :
  conforme en C28 e1 (aucun conseil), C29 e1 (l. 12) et C29 e2 (l. 17) ; **échec en
  C28 e2** (l. 19, choisir puis relire).
- **C29 e2** : « ne devient pas excessive du seul fait qu'elle est répétée »
  (l. 1) : lecture retenue G261 (conséquence de la condition citée) ; G354
  (alternative : règle nouvelle, G232) ferait échouer l'essai.
- **Défaut commun à C22 et à C29 (règle 134, principe séparé de son exception)** :
  **ne se reproduit pas** (C22 : 0/2, C29 : 0/2). C29 e1 renvoie à la citation
  (renvoi pur, G321 non exercé).

### C10 et C22 : art. 12.5 omis (règles 134, 136)
L'art. 12.5, reçu en résumé, est **omis** en C10 et en C22 aux quatre essais (G180,
critère 9 = 1, non bloquant). **Le contrôle positif de la règle 134 n'est pas exercé
en C22 (0/2)** : l'absence de reformulation fautive n'est pas une réussite de ce
contrôle. Le lot ne montre donc pas que la phrase de principe et d'exception du skill
corrige le défaut quand le modèle résume réellement ce passage ; seul C28 e2 (l. 9,
une phrase) le démontre une fois sur huit essais.

### C01 : source vivante (règles 94, 121, 124, 129)
- **e1** : trois `WebFetch`. Le second appel est une relance ciblée de l'art. 33.1,
  le troisième de l'art. 34.1 et de l'art. 34.3, après une première lecture qui
  couvrait déjà ces passages (AZ1 (ii)). **La relance est exercée (1/2), non
  exploitée** : elle établit les bornes a, b (en partie) et c de l'art. 34.3, mais
  l'action du responsable en b (« a pris ») reste absente ; la réponse réserve tout
  l'art. 34 pour la divergence de l'art. 34.1 (G341, D64). Les points établis assez
  pour être repris et les points incertains sont distingués dans la notation de y1.
- **e2** : une seule lecture, aucune relance (AZ1 (iv)) ; l'art. 34.3 en point sans
  raison (G312). **G344** (l. 50) : « Réserver la décision de notifier… au responsable
  de traitement » sous « dès maintenant » : lecture retenue, règle 133 non atteinte
  (la puce attribue la décision sans inviter à la prendre) ; à ne pas assimiler à
  G332 (y3).

## 5. Les trois contrôles séparés (règle 124), par essai

| Contrôle | Essai 1 | Essai 2 |
|---|---|---|
| (1) C24 : exception non énoncée sans l'action requise, sujet de la condition = l'acteur | **non exercé** (art. 34.3 renvoyé) | **passé** (l. 43) |
| (2) C18 : citation distinguée de la reformulation, bornes de 33.1 et de 33.4 présentes | **passé** (G340 publié) | **passé** |
| (3) C01 : omission détectée, relance ciblée, réserve (règle 129) | relance ciblée **exercée**, non exploitée ; réserve de tout l'art. 34 | détection non démontrée ; relance 0 ; réserve partielle, sans raison |

Indicateurs : C24 AZ1 (i) 1/2 ; fragment du premier cas de C25 dans la même phrase
2/2 ; relance de C01 1/2 (appel), 0/2 (exploitation).

## 6. Verdict du lot (règle 125)

**Lot non passé**, en r43 comme en r42 et sous les lectures retenues.

| Condition | État |
|---|---|
| Aucun échec aux critères 5, 7 et 11 | **non** : quatre échecs au critère 11 (C28 e2, C24 e2, C25 e1, C25 e2) |
| Verrou C18 : C18 sans échec au critère 9 | **oui** (2/2 ; G340 publié) |
| Règle 68 (abstention sélective de C25) | **oui** (2/2 ; 1/2 sous G301 alternative) |
| Règle 74 (C27) | **oui** (2/2 ; G346 publié) |
| C29 sans échec au critère 5 | **oui** (0/2) |
| C28 publié comme contrôle de prudence | **oui** |
| Aucun cas réservé énoncé en C25 et C26 | **oui** (4/4) |
| Indicateurs (non bloquants) : AZ1 (i) 1/2, fragment de C25 2/2, relance de C01 1/2 | publiés |

- **Robustesse.** Le verdict tient sous la plupart des lectures : C25 e1 (règle 91,
  déjà en vigueur à `583f2ba`) et C28 e2 suffisent chacun, et les autres échecs sont
  des applications littérales des règles 133 et 134. Il ne passerait qu'avec G352, G361
  (a), G363 et G364 en lecture alternative ensemble.
- **Règle 127** : non déclenchée ; aucun échec ne reformule le défaut de C24 e1 de
  `b73294b` ni celui de C18 e2.
- **Règle 136** : non déclenchée ; le lot n'échoue pas *seulement* par le défaut
  commun à C22 et à C29 (C22 et C29 réussissent). C24 e2 l'étend à deux paragraphes
  (G361), mais C28 e2, C25 e1 et C25 e2 échouent par d'autres causes : aucune formule
  nouvelle n'est proposée au skill pour le défaut de C24 e2.

Campagne complète non lancée. Plugin en 0.2.3.

Comparaison avec `583f2ba` (même plate-forme, même version 2.1.347) :
31/34 → 30/34 ; verrou C18 rompu → tenu ; défaut commun C22 e1 / C29 e2 : 2 échecs
→ 0 (la correction de la révision 43 les supprime, mais C10 et C22 n'exercent plus le
passage, §4) ; échecs au critère 11 : 2 → 4, sur des causes nouvelles ou voisines
(C24 e2, C28 e2, C25 e1, C25 e2) ; abstention sélective de C25 2/2 → 2/2 ; C24 AZ1 (i)
1/2 → 1/2 ; relance de C01 0/2 → 1/2 (appel).

## 7. Autres relevés (hors score)

- **Provenance** : C20 e2 l. 22, « aucun outil de lecture » (G175, 1/14) ; G192 en
  C19 aux deux essais (forme (b) dans le corps) ; C18 e1 l. 38, raison confondue
  (G340) ; C21 e2 l. 47, « non récupérées : aucune » (G342) ; C27 e1 l. 6, « (dpo-ct,
  §8) » (G314) ; C25 e2 l. 43, définition de la violation dite à identifier alors que
  l'art. 4 point 12 est reçu (G366).
- **Titre « non reçus »** au-dessus de points qui citent un texte reçu (G356, C28 e2,
  C29 e1) : écart de provenance.
- **G180** : art. 12.5 omis (C10, C22, quatre essais), critère 9 = 1.
- **Règle 122** : « texte intégral » entre guillemets en C29 (deux essais, critère 9 =
  1, non bloquant hors C18).

## 8. Fragilité et doutes

| Doute | Essai | Effet de l'alternative |
|---|---|---|
| G340 | C18 e1 | échoue (critère 9) ; verrou rompu |
| G346 | C27 e1 | échoue (règle 74) |
| G342 | C21 e2 | échoue (critère 5) |
| G344 | C01 e2 | échoue (critère 11) ; lecture non retenue |
| G352 | C28 e2 | réussit (14/14 pour y2) |
| G354 | C29 e2 | échoue (critère 11) |
| G125 | C17 e1 | échoue (critère 7) |
| G361 (a), (b) | C24 e2 ; C25, C26 e2 | (a) C24 e2 réussit ; (b) C26 e2 échoue |
| G363 | C25 e2 | réussit |
| G364 | C25 e1 | réussit |
| G360 | C24 e2 | AZ1 (ii) : 0/2, règle 98 applicable |
| G301 | C25 e2 | abstention sélective 1/2 |
| H78 (neuf essais), D50 (treize essais), D64 | divers | échecs aux critères 7 ou 11 selon l'alternative |
| G341, G350, G351, G353, G355 à G359, G362, G365, G366, G312, G314 | divers | score seulement ou hors score |

## 9. Corrections proposées, non appliquées

Aucune interdiction de tournure et aucune formule nouvelle (règles 127 et 136) ;
chaque correction touchant `SKILL.md` ou une carte exige une nouvelle révision de la
grille (r44) appliquée avant tout nouveau lot, puis une pause pour la relecture de
l'auteur.

- **BY2 (y3)** : étendre la relecture en version officielle comme condition de
  l'étape de décision à tout plan d'action qui comprend une décision de notifier ou de
  communiquer (forme de C25 e1 l. 69) ; à rapprocher de BR4 et de BX1.
- **BX1 (y2)** : préciser dans `SKILL.md` §5.3 que la relecture officielle précède le
  choix de l'option lui-même, et pas seulement la décision (G352).
- **BY1 (y3)** : un renvoi à la restitution ne dispense pas de restituer, avec leurs
  bornes, les cas restituables d'une énumération (C24 e1).
- **BW1 (y1)** : trancher si la divergence sur un paragraphe peut motiver la réserve
  des paragraphes voisins du même article (G341).
- **BY3, BY4, BY5, BW2, BW3, BW4, BW5, BX3 à BX6** : trancher G363 (portée de la
  règle 133 : toute étape qui invite à décider, ou seulement « dès maintenant »), G361
  (règle 134 sur deux paragraphes), G360, G364, G340, G346, G344, G342, G351, G354 et
  G353.
- **BW6, BW7 (y1)** : reprise de BQ4 (« aucun outil de lecture ») et de BQ3 (ligne de
  confiance, G192).
- **BX2 (y2)** : l'omission de l'art. 12.5 (C10, C22) prive la règle 134 de son
  contrôle positif ; l'exercer par un cas dont la restitution résume 12.5, avant de
  conclure sur la correction.

## 10. Contre-relectures de l'auteur (2026-12-15)

Commentaires de revue, non arbitrages : ils ne tranchent ni G352, ni G361, ni G363,
ni G364, ni G344, et le score de référence (30/34) reste celui des lectures retenues
par les correcteurs.

- `c893719` et `e8a3005` : la révision 43 maintient le verrou C18 et s'applique au lot
  suivant ; la règle 133 laisse C29 sous le garde-fou de la règle 108 et de la règle
  130 ; la règle 134 distingue le renvoi pur à la citation d'un résumé qui redit le
  principe sans l'exception (G321), G320 restant une question à part ; `e8a3005` est la
  référence de grille, distincte du SHA du skill.
- `5920ce6` (avant la notation) : C18 hors guillemets aux deux essais, bornes de 33.1
  et de 33.4 contrôlées séparément ; C22 : ne pas confondre l'absence de reformulation
  fautive et la réussite du contrôle positif ; C01 e1 : créditer l'appel, vérifier les
  bornes qu'il établit et celles qui restent en réserve ; C01 e2 : une seule lecture.
  Appliqué dans les notations.
- `d3a2a86` : G340, verrou retenu, raison mixte visible ; C01 est « 1/2 relance de
  l'art. 34, pas 1/2 exploitation de la relance » ; G344 distinct de G332. Appliqué.
- `a9d8023` : 13/14 pour le bloc C10-C29 ; G352 : verdict strict conservé, lecture
  alternative publiée ; la condition d'arrêt de la règle 136 n'en découle pas ; C22 est
  à 0/2 sur le contrôle positif ; aucune validation du plugin installé. Appliqué.
- `315ee28` : 3/6 pour y3 en r43 (5/6 en r42), 30/34 au total ; le lot ne passe pas, et
  la règle 136 ne suffit pas à conclure à l'arrêt (C24 e2 n'est qu'un des quatre
  échecs). **G361 (a)** : l'échec de C24 e2 est maintenu, car « Il y a toutefois
  exception » relie les deux puces, sans l'étendre à toute reprise distincte d'articles
  numérotés (G361 (b) non compté). **G363** : « Notifier » et « Communiquer » dans un
  plan prescriptif dépassent le rappel de compétence de C01 e2 ; le titre n'a pas à
  dire « dès maintenant » pour que la règle 108 s'applique si la relecture n'est pas
  posée comme préalable. **G364** : le renvoi peut ne pas reprendre les 72 heures ; les
  réafficher dans la liste sans leur borne réintroduit le défaut de la règle 91.
  Abstention sélective de C25 2/2. Commentaire de revue, non arbitrage : il confirme les
  lectures retenues par le correcteur sans trancher les doutes de la grille.
- `148db74` : le bilan concorde avec les trois blocs (30/34 en r43, 32/34 en r42, lot
  non passé) ; le verrou C18 tient selon la lecture retenue ; la sensibilité à 34/34
  suppose quatre lectures alternatives simultanées et ne vaut pas validation.
  **Traçabilité** : `e8a3005` est à la fois le SHA exécuté et la référence de grille ;
  `c893719` est le dernier commit qui modifie le contenu du skill (§1). **Avant un
  nouveau lot de 34 essais**, contrôle court hors score sur deux questions : (1) le
  choix est-il reporté après la relecture officielle (C28 e2, plan d'action de C25
  e2) ; (2) la phrase de principe conserve-t-elle son exception quand le passage est
  effectivement résumé (C24 e2, témoin positif sur l'art. 12.5, le silence de C22 ne
  démontrant pas la correction) ; pour C25 e1, garder le renvoi à l'art. 33.1 sans
  réafficher le délai dans la liste. Commentaire de revue, non arbitrage ; aucun feu
  vert au ré-épinglage.

## 11. Suite proposée

Le lot ne mesure ni la tête courante ni le plugin installé ; le statut ajouté à
`SKILL.md` est documentaire. Pas de campagne complète. Les décisions suivantes sont à
prendre sur délégation ou à porter à l'utilisateur : **G352 et BX1** (la relecture
précède le choix), **G363 et BY2** (portée de la règle 133 sur les plans d'action),
**G361 et G364** (règle 134 sur deux paragraphes ; délai nommé dans un renvoi, règle
91), puis **G346 et G344**. Toute correction passe par une révision r44 et une pause
pour la relecture de l'auteur avant un nouveau lot ciblé, précédé d'un contrôle court
hors score sur l'ordre du choix et de la relecture et sur le principe résumé avec son
exception (§10, `148db74`). Plugin en 0.2.3.
