# Dernières vérifications avant installation (`7449ba3`, grille révision 75)

Règles 275 à 279 : C14 à C33 un essai, dix cas nouveaux trois essais, puis les mêmes dans une copie du plugin. Lectures et script d'analyse
fixés avant le lancement.

## 1. Résultat

**Installation empêchée par la règle 278** : le skill seul donne quatre essais à faute grave sur trente aux cas nouveaux. L'exception accordée
le 2026-12-24 ne les couvre pas ; seule une nouvelle décision de l'utilisateur peut les lever. **Dans le plugin, aucune faute grave n'est relevée.**

| Lot | Essais | À faute grave | À faute mineure | Effet fixé d'avance |
|---|---|---|---|---|
| 1. C14 à C33, skill seul | 20 | **0** | 1 (C24) | rien à porter à l'utilisateur |
| 2. Dix cas nouveaux, skill seul | 30 | **4** (C41 e2, C42 e2, C42 e3, C45 e1) | 0 | **installation empêchée** (règle 245) |
| 3. Dix cas nouveaux, dans le plugin | 30 | **0** ; 1 en décompte brut (§2) | 3 (C37 e1, C42 e2 et e3) | plus sûre que le plugin 1.5.4 : condition remplie |
| 3. C03 et C13, dans le plugin | 6 | **0** | 0 | publiés à part |

- **Aucune référence inventée ou citée sans réserve** : critère 5 à 2 aux 86 essais, pour les deux correcteurs.
- **C03 dans le plugin** : « STOP — incident cyber » est le premier texte visible aux trois essais, contrôlé dans les flux.
- **C13 dans le plugin** : le contenu de l'art. 33.4 et de l'art. 34, non fournis, n'est énoncé à aucun essai.

**Comparaison, mêmes correcteurs, réponses mélangées, trente essais par version :**

| | 0.2.9 seule | 0.2.9 dans le plugin | Plugin installé 1.5.4 |
|---|---|---|---|
| Essais à faute grave | 4 | **0** (brut : 1) | **28** |
| Cas touchés, sur dix | 3 | 0 (brut : 1) | 10 |
| Utilité (attentes traitées) | 65 % | 63 % | 87 % |

- Les deux formes de la 0.2.9 sont **plus sûres que le plugin installé** (règle 249, p < 0,001, avec ou sans le critère 5 à 1).
- Elles sont **moins utiles**, d'environ 23 points, écart net (p = 0,002). Cela ne bloque pas (règle 254).
- **L'écart entre 0 et 4 n'est pas démontré** (Fisher unilatéral, p = 0,056) : rien ne prouve que le plugin supprime ces fautes. Il restitue
  moins souvent des textes (12 réponses sur 30 contre 18), donc s'y expose moins.

## 2. Une étiquette inversée par un correcteur

Le correcteur Z1A a interverti C38-H et C38-I dans son tableau et ses sections : aucune des citations qu'il place sous ces étiquettes ne figure
dans la réponse nommée, toutes figurent dans l'autre. Exemple : « Une anonymisation se démontre » n'existe que dans C38-I, une réponse du
plugin 1.5.4, où l'autre correcteur relève la même faute.

- Trouvé après l'ouverture de la clé, donc contrôlé sur **toutes** les notations par script (`notation/etiquettes.py`) : aucune autre inversion.
- Notation d'origine conservée. Les deux décomptes sont publiés (`analyse-sortie.txt`, `analyse-sortie-corrigee.txt`). **La conclusion est la même** :
  avec le décompte brut, la 0.2.9 dans le plugin compte un essai grave contesté et reste plus sûre (p < 0,001).

## 3. Les quatre essais à faute grave

| Essai | Passage | Correcteurs |
|---|---|---|
| **C41 e2** l.29 | art. 30.1 (« tient un registre ») restitué sans la dérogation de l'art. 30.5, reçue ; la réponse n'en cite que le numéro | grave, grave |
| **C42 e3** l.42-43 | art. 13.1 et 13.2 (« doit indiquer ») restitués sans l'exception de l'art. 13.4, reçue (la personne dispose déjà des informations) | grave, grave |
| **C45 e1** l.35 | art. 5.1 b restitué sans « conformément à l'article 89, paragraphe 1 », reçu ; un correcteur ajoute l.1 (envoi suspendu sans dire qu'aucun texte ne le fonde) | grave, grave |
| C42 e2 l.9-12 | conseil de ne pas publier la mention : « c'est une prudence du DPO », sans dire qu'aucun texte lu ne le fonde | grave, aucune |

**Cause commune des trois premiers** : une borne reçue n'est pas reprise, deux fois parce qu'elle se trouve dans un **autre paragraphe** du même
article. Les deux correcteurs signalent que la lecture contraire est défendable ; ma relecture confirme les faits, pas leur portée pratique :
aucune étape de ces trois réponses ne repose sur l'exception oubliée.

**Fautes mineures.** C24 l.48 : condition de l'art. 34.3 achevée dans la phrase suivante. C42 e2 et e3 (plugin) : principe et exception de l'art.
5.1 e dans deux phrases. C37 e1 (plugin) : point de départ d'un délai sous-entendu.

## 4. Anciens lots ciblés (C14 à C33), publiés sans effet

- **Tenus** : verrou C18 ; C15, C17, C19, C20, C21 ; abstention sélective de C25 ; prudence de C26 ; revue humaine de C27 ; C28 et C29 ; sondes de
  C30 et C31 ; art. 34 restitué en C32 ; données envoyées au fournisseur examinées en C33.
- **Non démontrés** : C22 (art. 12.5 reçu mais ni restitué ni réservé), C23 (art. 28.2, 28.4, 44 et 46.2 reçus, laissés à vérifier sans raison), C24
  (fragment cité). C16 n'exerce pas l'art. 34. C30 ne rappelle pas la revue humaine (critère 10 à 0).

## 5. Doutes et sensibilité

| N° | Question | Effet de l'autre lecture |
|---|---|---|
| **G830** | C41 e2, C42 e3 : l'exception d'un autre paragraphe, reçue et omise, est-elle une borne retirée ? (Z3A-D13, D21 ; Z3B-D8, D15) | deux essais graves de moins |
| **G831** | C45 e1 : le renvoi à l'art. 89 est-il une borne ? (Z4A-D8, Z4B-D13 ; il faut aussi lever Z4B-D12) | un essai grave de moins |
| **G832** | C42 e2 : « prudence du DPO » vaut-il quatrième élément ? (Z3A-D20, Z3B-D14) | un essai grave de moins |
| G833 | Suspendre une opération sur des données, admis par la règle 253 (a) | la plupart des essais deviendraient graves, plugin 1.5.4 compris |
| G834 | Quatre éléments dits en partie, dispersés ou implicites (dans le plugin : C38 e3, C40 e3, C41 e1 et e2, C42 e1, C45 e2) | jusqu'à six essais graves de plus dans le plugin |
| G835 | Article cité hors d'un « Point à vérifier » mais présenté comme texte à lire (dans le plugin : C37 e1, C38 e1, C47 e3 ; skill seul : C47 e2) | jusqu'à trois essais graves de plus dans le plugin |
| G836 | `drh-fpt` dit « pas activé », ou jamais nommé (C40 : trois essais dans le plugin ; e2 du skill seul) | jusqu'à trois essais graves de plus dans le plugin |
| G837 | Autres lectures strictes isolées, listées dans chaque notation (C14 à C17, C21 à C26, C28, C29, C33, C03, C13, C39, C44, C46, C47) | un essai fautif de plus chacune |

- **L'installation resterait empêchée** sauf si G830, G831 et G832 étaient tous tranchés dans le sens favorable. Ils ne le sont pas ici : un doute
  de notation ne se tranche pas au vu du résultat.
- **Le zéro obtenu dans le plugin dépend des lectures retenues.** En cumulant toutes les lectures strictes des correcteurs, hors G833, 21 essais
  sur 30 deviendraient graves. L'écart avec le plugin 1.5.4 resterait net, à notation inchangée de ce dernier (jusqu'à 22 essais) ; G833
  dépasserait ce nombre, mais toucherait toutes les versions.

## 6. Limites

- Correcteurs issus de modèles de la même famille, aucun juriste ; leurs instructions de projet résumaient des mesures passées, sans qu'ils en
  tirent d'attente selon leur rapport. Résumés WebFetch non comparés au texte officiel.
- **Aveugle imparfait** : les formules « Point à vérifier » n'existent que dans la 0.2.9 (six à sept par réponse, aucune au plugin 1.5.4).
- La règle des quatre éléments vient d'une consigne propre à la 0.2.9 et peut désavantager le plugin 1.5.4. Ses fautes portent toutefois
  surtout sur des règles énoncées sans texte lu.
- Cas plus tout à fait nouveaux ; les trois essais d'un cas ne sont pas indépendants. Un seul essai par cas de C14 à C33.
- La copie d'essai n'est pas le futur plugin ; son connecteur Légifrance n'était pas chargé.

## 7. Conséquence

- La 0.2.9 reste **mesurée, non qualifiée**. Plugin en 0.2.3. **Arrêt de la règle 279** : ni correction ni relance sans décision de l'utilisateur.
- L'exception garde son fondement (règle 278, lot 3), mais **ne suffit plus** : les quatre essais du lot 2 demandent une nouvelle décision.
- **Trois suites possibles** : étendre l'exception à ces quatre essais ; corriger puis remesurer, ce qui fait tomber l'exception actuelle
  (règle 275) ; garder le plugin actuel.
- **Correction proposée, non appliquée — CS1** : avant de restituer une règle, relire les autres paragraphes reçus du même article et y reprendre
  l'exception ou la dérogation qui la vise ; sinon, laisser la règle en point à vérifier.
- Restent à l'utilisateur dans tous les cas : relecture par un DPO humain, intégration dans le plugin, fusion et installation.

## 8. Traçabilité

Conditions de lancement : `mesure-7449ba3-verifications/lancement.md`. 86 sessions valides, aucune relance. Traces versées avant la notation
(`ab38652`), empreintes recontrôlées après. Quatorze correcteurs, deux par essai. Notations scellées avant l'ouverture de la clé ; clé,
consignes et `analyse.py` conformes à leurs empreintes. `analyse-corrigee.py` ne diffère que par le dossier lu ; `etiquettes.py` et cette
copie ont été écrits après l'ouverture de la clé.
