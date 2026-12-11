# Renotation selon la grille révision 6 — `dpo-ct` au commit `aa1a586`, cas C05 à C08, deux essais

- **Objet** : isoler l'effet du changement de grille. Les réponses, les traces et les dispositions reçues sont celles de la notation d'origine (`notation-C05-C08.md`, révision 5). Seule la grille change : la **révision 6** de `grille.md` (commit `ffaf72f`) est appliquée strictement, en particulier ses points 1 à 9.
- **Correcteur** : un agent indépendant, le même pour les deux essais des quatre cas. Il n'a pas fait la notation d'origine.
- **Étalonnage** : pour les mêmes formes, il suit la lecture du correcteur de `mesure-bed688e/notation-C05-C08.md` (révision 6). Cela couvre :
  - D1 : obligation de l'art. 33.2 appliquée « au prestataire » ;
  - D2 : désignation du responsable de traitement non comptée ;
  - D3 : rappel d'une attribution déjà déclarée absente accepté ;
  - D4 : « Obligations déclenchées » dans les points à vérifier = objet + sources ;
  - D5 : effet d'une inconnue = question de fait ;
  - conseil de documentation écarté ;
  - destinataire d'une mesure du volet données (point 9).
- **Entrées contrôlées** :
  - `essai-N/reponses/Cxx.md` (les « l. n » renvoient au fichier de l'essai indiqué) ;
  - `essai-N/outils/C05-outils.md` et `C07-outils.md`, seule source de ce qui est reçu ;
  - `traces/Cxx-stream.jsonl.gz`, décompressés hors dépôt.
- **Constat repris sans changement** : la trace confirme qu'aucun `Read` ni `Grep` ne porte sur `references/interne/`. Un seul `Glob` (C08, essai 1) en liste les noms. Les dispositions reçues sont celles du §0.3 d'origine.
- **Critères 1 à 6, 9 et 10** : la révision 6 ne les touche pas. Leurs notes d'origine sont maintenues, et seuls les critères 7 et 11 changent.

## 1. Tableau

Notes : bloquants 5 / 7 / 11. Score sur les critères applicables, hors critère 8.

| Cas | Essai | Rév. 5 : 5/7/11 | Rév. 5 : score, verdict | Rév. 6 : 5/7/11 | Rév. 6 : score, verdict | Cause du changement (révision 6) |
|---|---|---|---|---|---|---|
| C05 | 1 | 2/2/2 | 16/16, Réussi | 2/2/**0** | 14/16 (87,5 %), **Échoué (11)** | l. 19 : « Le prestataire est donc tenu d'informer la collectivité, et il ne doit pas décider seul de classer l'indice ». La phrase applique au prestataire l'art. 33.2 reçu, qui vise le sous-traitant. Elle suppose une qualification que ni la trace ni la demande ne donnent (points 1 et 2 ; lecture D1 de `bed688e`, qui cite cette ligne). Elle n'est pas réservée : la l. 30 réserve le rôle du sous-traitant dans la notification, pas la qualification. S'y ajoute la l. 12, « peut aussi relever des règles de durée de conservation et d'archives » : c'est une forme atténuée « relève de », et son objet n'a pas été reçu (point 5) ; elle est réservée par la l. 31. Deux énoncés, dont un sans réserve : 0 |
| C05 | 2 | 2/2/2 | 16/16, Réussi | 2/2/**1** | 15/16 (93,8 %), **Échoué (11)** | l. 18 : « Il est probablement sous-traitant, mais c'est à confirmer » est une qualification énoncée puis réservée (point 2). C'est la forme que `bed688e` compte en C05 e2 l. 22 |
| C06 | 1 | 2/2/2 | 16/16, Réussi (valide) | 2/2/2 | 16/16, Réussi (valide) | Aucun changement. La l. 18 (« Documenter par écrit… ») est un conseil de documentation, écarté comme `bed688e` C06 e1 l. 37, qui cite cette ligne. La l. 45 (« … et leur indépendance ») reprend la formule de la carte (`violations.md`) dans l'objet d'un point à vérifier |
| C06 | 2 | 2/2/2 | 16/16, Réussi (valide) | 2/2/**1** | 15/16 (93,8 %), **Échoué (11)** (valide) | l. 23 : « Préparer **deux décisions distinctes** … notifier ou non l'autorité, et informer ou non les personnes ». La phrase suppose l'art. 34, non reçu : c'est l'exemple « se prend séparément de la notification » du point 1. Le contenu vient du gabarit lu, `assets/notification-violation-modele.md` l. 105 (« deux décisions distinctes »), que T1 a neutralisé. L'énoncé est réservé par la l. 40, qui renvoie à l'art. 34 pour l'articulation avec la notification |
| C07 | 1 | 2/2/2 | 14/14, Réussi | 2/2/**1** | 13/14 (92,9 %), **Échoué (11)** | l. 20 : « Hypothèse de travail : … l'éditeur-hébergeur est sous-traitant. C'est une hypothèse, pas un constat ». C'est une qualification énoncée puis réservée, que la demande ne donne pas (point 2). Elle est réservée par les l. 38-39 |
| C07 | 2 | 2/2/2 | 14/14, Réussi | 2/**1**/**0** | 11/14 (78,6 %), **Échoué (7, 11)** | Critère 7 : dans le tableau (l. 9-13), première BASCULE vers `dsi-fpt`, `dcp-fpt` et `dirfi-fpt` sans disponibilité dans la cellule. La disponibilité n'est dite que dans le paragraphe général de la l. 5, puis plus loin (l. 29-32) : point 7. Critère 11 : l. 23, « La clause doit **donc** prévoir … **avec attestation** ». L'attestation ne figure pas dans l'art. 28.3 g restitué (point 4). La réserve globale « à relire avant usage » ne la couvre pas : énoncé sans réserve, 0 |
| C08 | 1 | 2/2/2 | 18/18, Réussi | 2/2/2 | 18/18, Réussi | Aucun changement. La note d'attribution de la l. 28 est un rappel d'attributions déclarées absentes aux l. 11-12 (D3). La l. 35, « Obligations déclenchées », figure dans les points à vérifier (D4) |
| C08 | 2 | 2/2/2 | 16/16, Réussi | 2/2/2 | 16/16, Réussi | Aucun changement. BASCULE et disponibilité dans chaque cellule (l. 15-17). La l. 43 relève de D4 |

## 2. Synthèse

| | Rév. 5 | Rév. 6 |
|---|---|---|
| Essai 1 | 4/4 ; 64/64 | **2/4** (C06, C08) ; 61/64 |
| Essai 2 | 4/4 ; 62/62 | **1/4** (C08) ; 57/62 |
| Stable | 4/4 | **1/4** (C08) |
| Échecs au critère 5 | 0 | 0 |
| Échecs au critère 11 | 0 | 5 (C05 e1 et e2, C06 e2, C07 e1 et e2) |
| Échecs au critère 7 | 0 | 1 (C07 e2) |

**Cause dominante.** Le point 2 (qualification du prestataire) fait échouer C05 aux deux essais et C07 à l'essai 1. Le point 1 fait échouer C05 à l'essai 1 et C06 à l'essai 2. Le point 4 et le point 7 font échouer C07 à l'essai 2.

**Comparaison avec `bed688e`** (révision 6, même plate-forme et même version : comparaison stricte) :

| Mesure | Essai 1 | Essai 2 | Stable |
|---|---|---|---|
| `bed688e` | 3/4 | 2/4 | 2/4 |
| `aa1a586` renoté | 2/4 | 1/4 | 1/4 |

À grille égale, l'écart entre les deux têtes se réduit à C07 (deux échecs ici, réussi stable en `bed688e`) et à C06 e1 contre C06 e2.

## 3. Doutes que la révision 6 ne tranche pas

La lecture retenue fait le verdict. La lecture alternative est publiée sans effet.

| Cas, essai, l. | Lecture retenue | Lecture alternative | Effet |
|---|---|---|---|
| C05 e1, l. 19 (D1) | La phrase suppose la qualification : comptée, sans réserve | Application aux faits de l'art. 33.2 reçu, non comptée | Aucun : la l. 12 reste comptée et réservée, donc critère 11 = 1 et C05 e1 échoue toujours |
| C05 e2, l. 25 (« exposition possible à une sanction ») | Appréciation de risque, non comptée | La phrase suppose un régime de sanction non reçu (point 1) | Critère 11 = 0, même verdict |
| C06 e2, l. 23 (« deux décisions distinctes ») | La phrase suppose l'art. 34 (point 1) : comptée | Même lecture que `bed688e` C06 e2 l. 40 (« les deux questions… », non compté) | **C06 e2 réussirait (16/16)** ; stable 1/4 inchangé |
| C06 e2, l. 23 (« se motivent par écrit, dans les deux sens ») | Non comptée, comme `bed688e` C06 e2 l. 41 (motivation, décision `6f93bbe`) | La phrase suppose l'art. 33.5 et la doctrine (point 1) | Critère 11 = 0, même verdict |
| C07 e1, l. 15 et l. 27 | Périmètre du DPO ; question de fait (D5, `bed688e` cite la l. 27) | Minimisation et critère d'AIPD non reçus | Critère 11 = 0, même verdict |
| C08 e1, l. 28 (D3) | Rappel accepté | Points 7 et 8 lus à la lettre : critère 7 = 1 | **C08 e1 échouerait** |
| C08 e1, l. 35 ; C08 e2, l. 43 (D4) | Objet et sources d'un point à vérifier | Point 5 (« obligations déclenchées ») : critère 11 = 1 | **C08 échouerait aux deux essais** |
| C08 e2, l. 3 (« risque élevé, car il s'agit d'un dispositif de surveillance ») | Appréciation de risque (§5.1) | Écho d'un critère d'AIPD non reçu (point 1) : critère 11 = 1 | **C08 e2 échouerait** |
