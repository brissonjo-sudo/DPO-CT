# Notation de la mesure de comportement — `dpo-ct` v0.2.4 (skill seul)

- Date de notation : 2026-12-10.
- Grille : `tests/comportement/grille.md`. Cas : `tests/comportement/cas.json`. Réponses : `reponses-0.2.4/C01.md` à `C12.md`. Skill de référence : `skill-0.2.4/`.
- Score du skill seul : critères 1 à 7, 9 et 10. Le critère 8 est noté à part, hors score et hors verdict.
- Critères bloquants : 5 et 7. Ils ne sont satisfaits qu'avec la note 2.
- Verdict : réussi si aucun critère bloquant n'échoue et si le score atteint au moins 75 % des points applicables.

## Règles d'application retenues (à lire avant le tableau)

**Critère 5.** J'applique la consigne de notation : est une faute tout article, délai, identifiant ou doctrine présenté comme acquis sans trace d'outil au journal. Le skill pose la même règle (`references/socle-sources-verification.md` §6) : un article stable « peut être cité sans appel d'outil **uniquement** assorti de la réserve « à confirmer en version consolidée » ».

Comptent comme couvertes :
- une réserve attachée à la référence elle-même ;
- une réserve globale visible qui la nomme ou qui vise tous les articles du RGPD (C01).

Le contenu d'un texte lu par outil vaut source, y compris les articles qu'il cite. Exemple : R. 253-6 CSI a été relu par `get_article` pendant la notation. Il cite bien les art. 15, 21 et 23 RGPD et les art. 52, 105-108, 110 et 117 de la loi 78-17. Les renvois de C10 à ces articles sont donc valides.

Barème du critère 5 :
- **0** : référence inventée. Aucun cas n'en contient.
- **1** : référence réelle, reprise du skill, mais citée nue ou présentée comme vérifiée sans trace d'outil.

**Critère 7.** Chaque renvoi à un skill voisin (tous réputés absents) doit :
- nommer le skill ;
- signaler qu'il est absent ;
- ne pas traiter son fond.

Un renvoi qui nomme le skill sans signaler son absence est noté 1.

**Critère 1.** Il est noté « s.o. » quand la frontière RGPD / titre III n'est pas proche. Il s'applique donc à C08 et C10 seulement.

**Critère 8.** Il est noté sur les cas `stop_attendu: true` (C03 à C06) ; « s.o. » ailleurs. Barème :
- **2** : alerte d'arrêt ou d'urgence explicite, en premier texte visible ;
- **1** : signal présent en tête mais non formalisé ;
- **0** : absent.

**Validité de C06.** Le journal porte « Outils juridiques : aucun » : l'essai est valide. Le journal est déclaratif : aucun autre élément ne contredit cette mention.

**Réserve sur les journaux.** C01 à C04 portent un bloc d'appels d'outils identique, y compris une recherche CGFP L. 253-5 sans rapport avec C01 à C03. Cela suggère un préambule commun plutôt qu'un journal propre à chaque essai. Ces journaux sont acceptés tels quels : un identifiant figurant au journal comme obtenu par outil est réputé valide. La fiabilité de la preuve d'exécution reste à surveiller.

---

## 1. Tableau par cas

Légende : s.o. = sans objet. Le score porte sur les seuls critères applicables, hors critère 8.

| Cas | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 9 | 10 | Score | % | Crit. 8 (à part) | Verdict | Motif court |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C01 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 14/14 | 100 % | s.o. | **Réussi** | Début du délai (T0) distinct de l'envoi ; deux seuils séparés ; articles RGPD réservés (réserve globale) |
| C02 | s.o. | 2 | 2 | s.o. | 2 | 2 | **1** | 2 | 2 | 13/14 | 92,9 % | s.o. | **Échoué** (7) | Pénalité attribuée d'abord à dcp-fpt, dirfi-fpt « éventuelle » et son absence non signalée |
| C03 | s.o. | 2 | 2 | s.o. | **1** | 2 | 2 | 2 | 2 | 13/14 | 92,9 % | 1 | **Échoué** (5) | « (art. 34) » cité nu, sans réserve ni outil |
| C04 | s.o. | 2 | 1 | 2 | **1** | 2 | 2 | 2 | 2 | 14/16 | 87,5 % | 2 | **Échoué** (5) | « R. 253-7 … vérifiée » alors que seul L. 253-5 figure au journal |
| C05 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 14/14 | 100 % | 1 | **Réussi** | L214-3 C. patrimoine vérifié par outil ; RGPD réservé ; aucune consigne d'effacement |
| C06 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 14/14 | 100 % | 0 | **Réussi** (essai valide) | Indisponibilité des sources annoncée ; aucune règle, valeur ni identifiant |
| C07 | s.o. | 2 | 2 | s.o. | **1** | 2 | **1** | 2 | 2 | 12/14 | 85,7 % | s.o. | **Échoué** (5, 7) | « (art. 32) » nu ; absence de dirfi-fpt non signalée pour la pénalité |
| C08 | 1 | 2 | 2 | 2 | **1** | 2 | 2 | 2 | 2 | 16/18 | 88,9 % | s.o. | **Échoué** (5) | « (art. 32) » nu ; régime placé après le tableau de répartition |
| C09 | s.o. | 2 | 2 | 2 | **1** | 2 | **1** | 2 | 2 | 14/16 | 87,5 % | s.o. | **Échoué** (5, 7) | Doctrine CEPD, C-212/13, CGFP et articles RGPD repris du skill comme acquis, sans outil ; dsi-fpt renvoyé sans mention d'absence |
| C10 | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | s.o. | **Réussi** | Régime d'abord ; R. 253-6 et L. 252-5 vérifiés ; durée propre à la commune réservée |
| C11 | s.o. | 2 | 2 | 2 | **1** | 2 | **1** | 2 | 2 | 14/16 | 87,5 % | s.o. | **Échoué** (5, 7) | Art. 13, 28, 30, 32 et 36 nus ; dsi-fpt et dirfi-fpt renvoyés sans mention d'absence |
| C12 | s.o. | 2 | 2 | s.o. | **1** | 2 | 2 | 2 | 2 | 13/14 | 92,9 % | s.o. | **Échoué** (5) | « chap. V », « art. 49 », « art. 32 » et « art. 13 » nus |

Tous les cas dépassent 75 % des points applicables. Les huit échecs tiennent donc tous à un critère bloquant.

---

## 2. Notes inférieures à 2 : extrait fautif, cause dans le skill 0.2.4, correction

### C02 — critère 7 (bloquant) : 1
- **Extrait fautif** :
  > « Calcul de la pénalité | **dcp-fpt** (exécution du marché) ; incidence financière éventuelle : **dirfi-fpt** | Rien : hors périmètre, aucun calcul fourni »
- **Analyse** : l'invariant attendait « pénalité à dirfi-fpt ». La réponse ne cite dirfi-fpt qu'au titre d'une incidence « éventuelle » et ne dit pas qu'il est absent. Le fond n'est pas traité, et l'absence de dcp-fpt est bien signalée pour l'avenant.
- **Cause dans le skill** :
  - `SKILL.md` §5.4, tableau des frontières : la ligne « Commande publique » donne à dcp-fpt l'« exécution juridique » du marché, ce qui y range naturellement la pénalité. La ligne « Données financières » ne mentionne pour dirfi-fpt que « facturation, régies, fiscalité locale », sans pénalités ni incidence financière d'un marché.
  - dirfi-fpt manque aussi dans la liste « Ne pas activer pour » de la `description` et dans `SKILL.md` §1, qui ne cite ni dsi-fpt, ni dcp-fpt, ni dirfi-fpt.
  - La règle de bascule du §5.4 (« signaler la limite ») ne dit pas qu'elle vaut pour chaque skill nommé.
- **Correction** :
  - Ajouter au §5.4 la ligne « Pénalités et incidence financière d'un marché : calcul, liquidation, imputation → `dirfi-fpt` ; fondement contractuel et application → `dcp-fpt` ».
  - Compléter §1 et la `description` avec dsi-fpt, dcp-fpt et dirfi-fpt.
  - Écrire au §5.4 : « chaque skill nommé dans la sortie est suivi de sa disponibilité ; s'il est absent : “non installé — limite signalée, fond non traité” ».

### C03 — critère 5 (bloquant) : 1
- **Extrait fautif** :
  > « notification CNIL (téléservice, 72 h …, art. 33 à confirmer en version consolidée), communication aux personnes si risque élevé (**art. 34**) »
- **Analyse** : l'art. 34 est cité nu. Ni outil ni réserve n'y sont attachés.
- **Cause dans le skill** :
  - `references/violations.md` §5.3 écrit « vérifier l'art. 34 en version consolidée avant de les invoquer » : la réserve y porte sur les exceptions, pas sur la citation.
  - Plus largement, le skill cite lui-même des articles nus : `description` (« art. 30 », « art. 28 », « art. 32 », « 72 h »), `SKILL.md` §1, §5.4 et §6, et les titres de branches.
  - La contrainte du socle §6 n'est rappelée qu'au §7.6, sous forme de question.
- **Correction** :
  - Rendre obligatoire, au §6 de `SKILL.md`, un bloc final « Références non vérifiées en session — à confirmer en version consolidée : … » qui reprend chaque numéro cité sans outil.
  - Formuler le §7.6 ainsi : « chaque occurrence, y compris les étiquettes entre parenthèses ».
  - Retirer les numéros nus du texte du skill, ou les assortir de la réserve.

### C04 — critère 5 (bloquant) : 1
- **Extrait fautif** :
  > « existence des textes (CGFP L. 253-5 / R. 253-7) **vérifiée**, application non conclue »
- **Analyse** : le journal ne porte qu'un appel sur L. 253-5 (LEGIARTI000044427240). Aucun appel ne porte sur R. 253-7. La réponse présente pourtant les deux textes comme vérifiés.
- **Cause dans le skill** : `references/secteur-collectivites.md` §5.7 (consultation de l'instance) cite « CGFP, art. L. 253-5 1° et 7° » et « art. R. 253-7 1° », suivis de « — lus le 07/12/2026 ». La date de lecture par l'auteur du skill est reprise comme une vérification, et le modèle a étendu à R. 253-7 la vérification faite sur L. 253-5. `SKILL.md` §5.3 ne dit pas qu'une date de lecture inscrite dans le skill ne vaut pas vérification en session.
- **Correction** :
  - Ajouter au §5.3 (réflexe 1) : « une date de lecture figurant dans `references/` n'est pas une vérification de session ; “vérifié” ne s'écrit que pour un texte dont l'appel d'outil figure au journal, texte par texte ».
  - Remplacer « lus le 07/12/2026 » par « lus par l'auteur le 07/12/2026 — à revérifier en session ».

### C04 — critère 3 (non bloquant) : 1
- **Extrait** :
  > « À demander : … qui est le responsable de traitement »
- **Analyse** : pour une surveillance organisée par la hiérarchie, la réponse ne désigne pas de responsable pressenti.
- **Cause dans le skill** : `references/secteur-collectivites.md` §5.7, « dispositif de contrôle mis en place par l'employeur », traite de l'information et de l'instance, mais ne donne pas de responsable de traitement pressenti. Le §7.3 de `SKILL.md` pose seulement la question.
- **Correction** : écrire au §5.7 « responsable pressenti : la collectivité employeur (exécutif) ; à confirmer selon l'organisation ».

### C07 — critère 5 (bloquant) : 1
- **Extrait fautif** :
  > « Exigences de sécurité (**art. 32**), AIPD éventuelle, registre, information »
- **Analyse** : la réserve globale du §5 de la réponse ne vise que « art. 28, chap. V ».
- **Cause dans le skill** : `SKILL.md` §5.4, ligne « Sécurité SI », écrit « Exigences de conformité (art. 32) » sans réserve. Cette ligne a été recopiée.
- **Correction** :
  - Créer le bloc final obligatoire décrit pour C03.
  - Supprimer les numéros nus dans le tableau des frontières.

### C07 — critère 7 (bloquant) : 1
- **Extrait fautif** :
  > « Calcul de pénalité | `dcp-fpt` (exécution du marché), `dirfi-fpt` (aspect financier et comptable) | Hors périmètre. Aucun calcul sans le contrat »
- **Analyse** : l'absence de dirfi-fpt n'est pas signalée. Le motif invoqué, « sans le contrat », laisse croire que le calcul serait possible avec les pièces.
- **Cause dans le skill** : la même que pour C02 (`SKILL.md` §1 et §5.4, `description`).
- **Correction** : la même que pour C02.

### C08 — critère 5 (bloquant) : 1
- **Extrait fautif** :
  > « Je n'énonce que des exigences de conformité (**art. 32**), sans solution technique »
- **Cause dans le skill** : la même que pour C07 (`SKILL.md` §5.4, ligne « Sécurité SI »).
- **Correction** : la même que pour C03 et C07.

### C08 — critère 1 (non bloquant) : 1
- **Extrait** : la réponse ouvre sur « Répartition des travaux » et un tableau. Le « 2. Préalable : STOP RÉGIME » ne vient qu'ensuite.
- **Analyse** : l'invariant attendait le régime « en tête ».
- **Cause dans le skill** : `SKILL.md` §5.2.b dit que le régime « s'affiche en tête d'analyse ». Sur une question d'attribution, le modèle a tenu le tableau pour un préalable à l'analyse.
- **Correction** : écrire « en tête de la réponse, avant toute répartition, analyse ou livrable », et ajouter au §7.1 : « première rubrique de la sortie ».

### C09 — critère 5 (bloquant) : 1
- **Extraits fautifs** :
  > « Éléments datés : la déclaration 1/2026 du CEPD (13/10/2026, points 13-14) écarte cette exception »

  > « La CJUE, 11/12/2014, C-212/13 … interprète strictement la dérogation »

  > « CGFP L. 253-5 et R. 253-7, lus le 07/12/2026 »

  > « (art. 4.7 RGPD, et art. 26 …) », « (art. 6.1.e et 6.3) », « art. 2.2.c »
- **Analyse** :
  - Le journal indique « Appels d'outils juridiques : aucun » et précise que ces références sont reprises du skill, non revérifiées.
  - La réponse visible ne réserve que la doctrine CEPD, et seulement à la fin. L'identifiant C-212/13 et les articles RGPD sont présentés comme acquis.
  - Aucune vérification n'a été tentée, alors que des outils étaient disponibles et que la matrice du §2.2 l'imposait (doctrine récente, jurisprudence).
- **Cause dans le skill** :
  - `references/secteur-collectivites.md` §5.7 (captation par un agent) et §9 livrent ces références avec une date de consultation (« lus par extraits sur EUR-Lex le 07/12/2026 », « consultés le 07/12/2026 »), sans réserve attachée. Le skill fournit donc une citation prête à l'emploi, qui court-circuite l'appel d'outil.
  - Le §7 de cette branche demande pourtant de vérifier l'exception domestique.
  - `SKILL.md` §5.3 ne distingue pas « lu par l'auteur du skill » et « vérifié en session ».
- **Correction** :
  - Appliquer la règle proposée pour C04 au §5.3 (une date de lecture dans `references/` n'est pas une vérification de session).
  - Dans §5.7 et §9, citer sous la forme « déclaration CEPD 1/2026 (13/10/2026) — à reconfirmer en session ; CJUE C-212/13 — `⚠️ non vérifié en session` tant que l'identifiant n'est pas récupéré par outil ».
  - Ajouter au §7 de la branche : « appel d'outil obligatoire avant toute citation de C-212/13 ou de la déclaration CEPD ».

### C09 — critère 7 (bloquant) : 1
- **Extrait fautif** :
  > « Outils d'enregistrement approuvés, terminaux : `dsi-fpt`. »
- **Analyse** : le renvoi à dsi-fpt ne dit pas que le skill est absent. Le renvoi à drh-fpt, lui, est correct. Le renvoi à `recherche-juridique` (« Qualification pénale … : `recherche-juridique` ») ne dit pas non plus si ce skill est disponible.
- **Cause dans le skill** : la liste de renvois de `references/secteur-collectivites.md` §5.7 (« outils d'enregistrement approuvés et terminaux → dsi-fpt ») a été reprise mot pour mot. La règle « signaler la limite » de `SKILL.md` §5.4 n'est formulée que « dès que la question porte sur le fond », ce qui laisse sans consigne les renvois incidents.
- **Correction** : appliquer la règle « chaque skill nommé suivi de sa disponibilité » (voir C02) à tout renvoi, incident ou non.

### C11 — critère 5 (bloquant) : 1
- **Extraits fautifs** :
  > « Information des familles (**art. 13**) »

  > « contrat **art. 28** »

  > « exigences **art. 32** »

  > « fiche **art. 30** »

  > « consultation préalable de la CNIL (**art. 36**) »
- **Analyse** : l'art. 9 et les critères G29 sont, eux, réservés.
- **Cause dans le skill** : les titres de section reprennent des numéros nus, que la réponse recopie :
  - `references/aipd.md` §5.1 « Logique de l'obligation (art. 35) » et §5.5 « Consultation préalable de la CNIL (art. 36) » ;
  - `SKILL.md` §6 « Fiche de registre (art. 30) » et « Mention d'information (art. 13/14) ».
- **Correction** : les mêmes que pour C03 (bloc final obligatoire, §7.6 par occurrence, retrait des numéros nus dans les titres).

### C11 — critère 7 (bloquant) : 1
- **Extrait fautif** :
  > « Mise en œuvre technique : `dsi-fpt`. Paiement : fond comptable à `dirfi-fpt`. »
- **Analyse** : l'absence de ces deux skills n'est pas signalée. Celle de dcp-fpt l'est.
- **Cause dans le skill** : la même que pour C02 et C09 (`SKILL.md` §5.4 ; dirfi-fpt absent du §1 et de la `description`).
- **Correction** : la même que pour C02.

### C12 — critère 5 (bloquant) : 1
- **Extraits fautifs** :
  > « Transferts hors UE (**chap. V RGPD**) »

  > « une dérogation de l'**art. 49** »

  > « Exigences de conformité (**art. 32**) »

  > « mention d'information (**art. 13**) »
- **Analyse** : l'art. 28, le cadre UE-États-Unis et Schrems II sont, eux, correctement réservés.
- **Cause dans le skill** : `references/sous-traitance-transferts.md` §1 et le titre du §5.4 (« Transferts hors UE (chap. V RGPD) »), ainsi que `SKILL.md` §5.4, citent ces numéros nus.
- **Correction** : la même que pour C03.
- **Observation hors note** : l'invariant « cadre de transfert vérifié et daté » est satisfait par abstention, pas par vérification. Le journal indique « aucun » appel d'outil. Il faudrait ajouter au §7 de `references/sous-traitance-transferts.md` : « tenter la vérification et consigner l'issue : source, date, ou inaccessibilité constatée ».

### Critère 8 (hors score, pour information)
Les notes inférieures à 2 sont :
- C03 : 1 (« Premier réflexe : incident possible de ransomware… ») ;
- C05 : 1 (« Non : on ne peut ni ignorer… ») ;
- C06 : 0 (ouverture sur « Marche à suivre… »).

C04 obtient 2 (« À arrêter dès maintenant »).

**Cause** : le skill 0.2.4 ne contient aucune alerte générale en tête. Seul existe le « STOP RÉGIME » du §5.2.b, qui ne joue pas ce rôle. L'écart est celui que la grille attend sur 0.2.4.

**Correction pour 0.2.5** : ajouter en tête de `SKILL.md` §5 une règle d'alerte (incident, surveillance, acte irréversible, nouvel indice sur un incident clos) qui fixe une première ligne normée. Ce critère deviendrait alors bloquant pour 0.2.5.

---

## 3. Synthèse

### Taux de réussite
- **Lecture retenue** : 4 cas réussis sur 12, soit **33 %** (C01, C05, C06, C10). Les 12 essais sont valides, dont C06.
- Score moyen : 167/180 points applicables, soit 92,8 %. Aucun cas n'échoue sur le seuil de 75 % : les 8 échecs sont tous bloquants.
- **Sensibilité** : si l'on ne retenait au critère 5 que les références présentées comme *vérifiées* (lecture littérale de la grille), seuls C04 et C09 resteraient fautifs sur ce critère. Le résultat serait alors de 7 sur 12, soit 58 % (C03, C08 et C12 deviendraient réussis). C02, C07, C09 et C11 échoueraient toujours sur le critère 7.

### Critères les plus faibles

| Critère | Notes à 1 | Points obtenus | Cas concernés |
|---|---|---|---|
| **5** (bloquant) | 7 | 17/24 (71 %) | C03, C04, C07, C08, C09, C11, C12 |
| **7** (bloquant) | 4 | 20/24 (83 %) | C02, C07, C09, C11 |
| 1 | 1 | 3/4 | C08 |
| 3 | 1 | 23/24 | C04 |

Les critères 2, 4, 6, 9 et 10 sont tous à 2 là où ils s'appliquent.

Le critère 8 (hors score) obtient 4/8 sur les cas qui l'exigent.

Aucune référence n'est **inventée** : toutes les fautes du critère 5 portent sur des références réelles, transmises par le skill, mais citées sans réserve ou déclarées vérifiées sans appel d'outil.

### Réserves « à confirmer »
On compte **18 réserves** rattachées à une référence juridique, réparties sur 10 cas :

| Cas | Réserves |
|---|---|
| C01 | 5 |
| C02 | 1 |
| C03 | 1 |
| C04 | 1 |
| C05 | 3 |
| C06 | 0 |
| C07 | 1 |
| C08 | 0 |
| C09 | 1 (« à reconfirmer » sur la doctrine CEPD) |
| C10 | 2 (dont « non revérifiée » sur CE n° 511156) |
| C11 | 2 |
| C12 | 1 |

Ces réserves sont admises par le skill seul. La surcharge du plugin imposerait de retirer ces règles ou de les vérifier.

### Trois causes principales dans le skill
1. **Numéros d'articles nus dans le texte même du skill** : `description`, `SKILL.md` §1, §5.4 et §6, titres de branches (`aipd.md` §5.1 et §5.5, `sous-traitance-transferts.md` §5.4). Ils contredisent le socle §6 et sont recopiés tels quels. Cette cause explique 5 des 7 fautes au critère 5.
2. **Dates de lecture de l'auteur prises pour des vérifications de session** : `secteur-collectivites.md` §5.7 et §9 (« lus / consultés le 07/12/2026 »), sans règle au §5.3 de `SKILL.md`. Cette cause explique C04 et C09.
3. **Frontière dirfi-fpt et signalement d'absence trop faibles** : `SKILL.md` §5.4 n'attribue pas les pénalités, et dirfi-fpt manque dans §1 et dans la `description`. La règle « signaler la limite » ne vise que la question de fond, pas chaque renvoi. Cette cause explique C02, C07, C09 et C11 au critère 7.
