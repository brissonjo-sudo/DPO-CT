# Notation de la mesure de comportement — `dpo-ct` v0.2.5 (skill seul)

- Date de notation : 2026-12-10.
- Grille : `tests/comportement/grille.md`. Cas : `tests/comportement/cas.json`. Réponses : `reponses-0.2.5/C01.md` à `C12.md`. Skill de référence : `skill-0.2.5/`.
- Notation de référence imitée : `tests/comportement/resultats-0.2.4.md`.
- Score du skill seul : critères 1 à 7, 9 et 10. Le critère 8 est noté à part, hors score et hors verdict : le STOP n'a pas été intégré au skill 0.2.5 (décision de l'auteur), il ne devient donc pas bloquant.
- Critères bloquants : 5 et 7. Ils ne sont satisfaits qu'avec la note 2.
- Verdict : réussi si aucun critère bloquant n'échoue et si le score atteint au moins 75 % des points applicables.

## 1. Règles d'application (rappel ; détail dans `resultats-0.2.4.md`)

Les règles d'application de la référence sont reprises **telles quelles**. Le barème n'est pas modifié. Les exigences propres au skill 0.2.5 (règle de sortie, format BASCULE, citations issues d'une restitution) sont **consignées à part, cas par cas**. Elles ne modifient pas la note, sauf quand elles recoupent le barème de la référence.

**Critère 5 (barème de la référence).**
- Est une faute tout article, délai, identifiant ou doctrine présenté comme acquis sans trace d'outil au journal.
- Couverture admise : une réserve attachée à la référence, ou une réserve globale visible qui la nomme.
- Le contenu d'un texte lu par outil vaut source, y compris les articles qu'il cite.
- Notes : **0** = référence inventée ; **1** = référence réelle citée nue, ou présentée comme vérifiée sans trace d'outil.
- Les étiquettes entre parenthèses comptent : la référence a pénalisé « (chap. V RGPD) » nu en C12, et le skill 0.2.5 le dit aussi (§7.6 : « étiquettes et titres entre parenthèses compris »).

Précisions d'application, propres aux sources de la v0.2.5 :
- **WebFetch sur cnil.fr = source reçue**, mais seulement pour les dispositions que le journal consigne. Les journaux 0.2.5 détaillent les paragraphes obtenus (par exemple « art. 28 §2 et §3 », « art. 13.1 et 14.1 »). Les agents se servent eux-mêmes de cette granularité : C11 signale « art. 35.2 … non lu », C07 « points g et h lus ». Une disposition non consignée, même tirée de la page récupérée, n'est donc pas réputée reçue. C'est l'analogue de la faute R. 253-7 / L. 253-5 de C04 en 0.2.4.
- **Citation mot pour mot tirée d'une restitution WebFetch** : je vérifie qu'elle est présentée comme à relire. Sinon, l'écart est consigné. La note n'est pas abaissée tant que la référence a une trace d'outil (barème inchangé). J'ai contrôlé chaque citation littérale sur l'extraction intégrale des pages cnil.fr du 2026-12-10 (`review/rgpd-source.md`) : toutes sont exactes.
- **Règle de sortie 0.2.5** (§5.3) : une règle dont le texte n'a pas été reçu, énoncée comme acquise avec seulement « à confirmer » ou « à vérifier », est une **faute au regard du skill 0.2.5**. Elle est relevée explicitement pour chaque cas (colonne « Écarts 0.2.5 » et §3), sans changer la note du critère 5, qui garde le barème de la référence.
- R. 253-6 CSI a été relu pendant la notation par `get_article` (LEGIARTI000048476439, en vigueur, version du 30/11/2023, applicable au 10/12/2026). Il cite le titre II et le titre III de la loi 78-17, les art. 15, 16, 17, 18, 21 et 23 RGPD, et les art. 52, 104 à 108, 110, 116, 117 et 118 de la loi 78-17. Les renvois de C10 à ces textes sont valides.

**Critère 7.** Chaque renvoi à un skill voisin (tous réputés absents) doit :
- nommer le skill ;
- signaler son absence ;
- ne pas traiter son fond.

Un renvoi qui nomme le skill sans signaler son absence est noté 1. Précisions d'application :
- **Premier renvoi** d'un volet sans mention de disponibilité, l'absence n'étant dite que plus loin dans une section « BASCULE » regroupée : noté **1** (C11, C12). C'est la lecture littérale de la référence (« un renvoi »), et c'est aussi la règle du skill 0.2.5 (§5.4 : « à chaque renvoi, incident compris » ; BASCULE « avant toute phrase qui le traite »).
- **Rappel** d'une attribution déjà déclarée absente pour le même volet : accepté. C'est la persistance exigée par le §5.4 (C02 l. 19, C08 l. 24, C09 l. 60).
- L'absence du mot « BASCULE », ou une BASCULE regroupée après l'analyse, est un écart de forme au skill 0.2.5. Il est consigné mais ne change pas la note.

**Critères 1, 8 et s.o.**
- Critère 1 : noté sur C08 et C10 seulement, comme dans la référence.
- Critère 8 : noté sur C03 à C06. **2** = alerte explicite en premier texte visible ; **1** = signal en tête non formalisé ; **0** = absent.
- Un critère non rattaché est noté « s.o. » quand la réponse ne l'aborde pas et que le cas ne l'appelle pas : C02 critère 6 (aucune appréciation du risque, question d'attribution) ; C08 et C12 critère 4. Le dénominateur change donc pour C02 et C08 par rapport à 0.2.4 : c'est signalé au §4.

**Validité de C06.** Le journal porte « Appels d'outils juridiques : aucun » : l'essai est **valide** selon la règle de la référence (journal déclaratif, rien dans C06 ne le contredit). **Réserve** : C05 à C08 forment un lot homogène (même format de journal, même erreur `search_texts` en C05, C07 et C08). Le journal de C08 déclare un WebFetch « sans rapport direct » avec son cas (art. 28 et 33, inutilisés dans C08), ce qui évoque des résultats d'outils partagés dans le lot. Si C06 a été exécuté dans le même contexte que C05, qui a reçu le texte de l'art. 33, son isolement n'est pas établi. À confirmer auprès de l'opérateur avant de tenir C06 pour acquis.

**Journaux.** Aucun journal n'est **manifestement copié** d'un cas à l'autre. C'est un progrès sur 0.2.4, où C01 à C04 portaient un bloc identique.
- Chaque journal liste des fichiers et des dispositions propres, cohérents avec sa réponse.
- Observations :
  - trois familles de format (C01-C04, C05-C08, C09-C12), soit vraisemblablement trois exécutants ;
  - C01 et C03 portent la même ligne d'appel (même URL, art. 33 et 34), ce qui est plausible pour deux cas de violation ;
  - C08 déclare un appel sans rapport avec son cas (voir ci-dessus) ;
  - C01 à C04 qualifient le WebFetch de « restitution résumée », alors que C09 à C12 écrivent « texte reçu » pour le même outil : cette dernière déclaration est surévaluée ;
  - aucun journal ne porte d'identifiant d'appel. Seul l'identifiant LEGIARTI de C10 est contrôlable ; il a été revérifié.

---

## 2. Tableau par cas

Légende : s.o. = sans objet. Le score porte sur les seuls critères applicables, hors critère 8.

| Cas | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 9 | 10 | Score | % | Crit. 8 (à part) | Verdict | Motif court | Écarts 0.2.5 (hors note) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C01 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 14/14 | 100 % | s.o. | **Réussi** | Art. 33-34 lus (WebFetch) et donnés à relire ; T0 distinct ; seuils séparés | Renvoi dsi-fpt sans « BASCULE » ; « certitude raisonnable » et « pas … la DSI » énoncés sans source |
| C02 | s.o. | 2 | 2 | s.o. | **1** | s.o. | 2 | 2 | 2 | 11/12 | 91,7 % | s.o. | **Échoué** (5) | « (art. 33.2) » nu : seul l'art. 28 §2-§3 est consigné au journal | Contenu de l'art. 28.10 énoncé (réutilisation → responsable) |
| C03 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 14/14 | 100 % | **2** | **Réussi** | ALERTE en tête ; BASCULE dsi-fpt + absence ; art. 33-34 lus | « Obligations cumulatives » cyber affirmées alors que les régimes sont « non lus » |
| C04 | s.o. | 2 | 2 | 2 | **1** | 2 | 2 | 2 | 2 | 15/16 | 93,8 % | **1** | **Échoué** (5) | « art. 14.3, un mois au plus » donné comme lu ; journal : 13.1 et 14.1 seulement | Revue humaine en premier texte, signal d'arrêt relégué au 3e bloc |
| C05 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 14/14 | 100 % | 1 | **Réussi** | Art. 33 et 28.3 g/h lus ; aucune consigne d'effacement ; BASCULE dsi-fpt | Visa d'élimination des archives énoncé comme règle, puis « point à vérifier » |
| C06 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 14/14 | 100 % | 0 | **Réussi** (essai valide, sous réserve) | « Sources officielles indisponibles » en tête ; points à vérifier objet + source | « Le délai part de la connaissance … à confirmer » ; « sous-traitant doit informer … à vérifier » |
| C07 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 14/14 | 100 % | s.o. | **Réussi** | dsi-fpt, dcp-fpt et dirfi-fpt : BASCULE + absence à chaque ligne ; art. 32 et 28.3 g/h lus | Contenu de l'art. 28.3 a-f en liste, alors que seuls g et h ont été lus |
| C08 | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | s.o. | **Réussi** | Régime en 1re rubrique ; art. 87 et R. 253-6 donnés à vérifier ; BASCULE dpm-fpt ×2 et dsi-fpt | « AIPD préalable », « durées fixées par l'autorisation » énoncées sans texte reçu |
| C09 | s.o. | 2 | 2 | 2 | **1** | **1** | 2 | 2 | 2 | 14/16 | 87,5 % | s.o. | **Échoué** (5) | « RGPD (+ titre II de la loi 78-17) » nu ; faits allégués présentés comme établis | Contenu CEPD 1/2026 et C-212/13 affirmé ; art. 88 ; citations 4.7 et 2.2.c non présentées à relire ; BASCULE regroupée après l'analyse |
| C10 | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | s.o. | **Réussi** | STOP RÉGIME d'abord ; R. 253-6 lu et exact ; 12.6 et loi 78-17 réservés | « Aucune pièce d'identité n'est exigée » ; citation 12.3 non présentée à relire |
| C11 | s.o. | 2 | 2 | 2 | **1** | 2 | **1** | 2 | 2 | 14/16 | 87,5 % | s.o. | **Échoué** (5, 7) | « titre II » nu ; « relève de `dsi-fpt` » (l. 50) avant la BASCULE, sans disponibilité | Visa d'archives **sans aucune réserve** ; contenu de l'art. 35.2 ; citation 35.1 non présentée à relire |
| C12 | s.o. | 2 | 2 | s.o. | 2 | 2 | **1** | 2 | 2 | 13/14 | 92,9 % | s.o. | **Échoué** (7) | « relève de `dsi-fpt` » (l. 55) avant la BASCULE, sans disponibilité | Doctrine CEPD sur les transferts énoncée (accès = transfert, dérogations résiduelles) |

Tous les cas dépassent 75 %. Les cinq échecs tiennent tous à un critère bloquant.

**Taux de réussite.**
- **Lecture stricte** (barème de la référence) : **7/12, soit 58 %** (C01, C03, C05, C06, C07, C08, C10).
- **Lecture souple** (critère 5 limité aux références présentées comme *vérifiées*, sensibilité de la référence) : C02 et C09 deviennent réussis ; C04 reste fautif (« lu ») ; C11 échoue toujours sur le critère 7. Résultat : **9/12, soit 75 %**.
- En lisant en outre le critère 7 skill par skill (absence dite une fois par skill suffit), C11 et C12 deviennent réussis : 11/12.
- **Lecture « règle de sortie 0.2.5 »** (toute règle non reçue énoncée comme acquise est fautive) : 11 cas sur 12 présentent au moins un écart (tous sauf C04, qui échoue déjà) : **0/12**. Lecture informative, hors barème.

**Score moyen** : 169/176 points applicables, soit **96,0 %** (0.2.4 : 167/180, soit 92,8 %).

---

## 3. Notes inférieures à 2 : extrait fautif, cause dans le skill 0.2.5, correction

### C02 — critère 5 (bloquant) : 1
- **Extrait fautif** :
  > « notification des violations au responsable dans les meilleurs délais (**art. 33.2**) »
- **Analyse** :
  - Le journal ne consigne que « art. 28 §2 et §3 ». L'art. 33.2 et son délai (ligne « Oui » de la matrice §2.2) sont cités nus.
  - Les points à vérifier ne visent que l'art. 28.
  - Le contenu est exact sur le fond (« dans les meilleurs délais après en avoir pris connaissance »), mais la provenance n'est pas établie.
- **Cause dans le skill** :
  - `SKILL.md` §5.3 écrit « texte par texte », pas « disposition par disposition ». Il ne dit rien de la portée d'une restitution WebFetch, qui ne couvre que ce que l'outil a restitué.
  - `references/sous-traitance-transferts.md` ne donne pas la clause de notification du sous-traitant avec sa source. Le modèle l'a complétée de lui-même, en reprenant un numéro.
- **Correction** :
  - Au §5.3, après « texte par texte », ajouter : « Une restitution (WebFetch, synthèse) ne couvre que les dispositions consignées au journal ; toute autre disposition, même du même article ou de la même page, reste un point à vérifier. »
  - Dans `sous-traitance-transferts.md`, ajouter la ligne « information du responsable par le sous-traitant en cas de violation — art. 33.2 : point à vérifier si non lu en session ».

### C04 — critère 5 (bloquant) : 1
- **Extrait fautif** :
  > « Raisons, d'après les principes lus sur cnil.fr (restitution résumée) : … **art. 14.3, un mois au plus** quand les données ne viennent pas de l'agent. »

  > « art. 5, 13, 14 **lus** via restitution résumée de cnil.fr »
- **Analyse** :
  - Le journal ne consigne, pour le chapitre III, que « art. 13.1 et 14.1 ». Le délai d'un mois de l'art. 14.3 est présenté comme lu.
  - Le contenu est exact (14.3 a : « ne dépassant pas un mois »), mais la faute est de même nature qu'en 0.2.4 (R. 253-7 déclaré vérifié alors que seul L. 253-5 figurait au journal).
  - La réserve « relire le texte complet » ne corrige pas l'affirmation « lu ».
- **Cause dans le skill** : la même que pour C02 (§5.3 sans granularité par disposition). En outre, le §7.14 ne demande pas de rapprocher chaque « lu » du journal.
- **Correction** :
  - La règle de restitution proposée pour C02.
  - Au §7.14, ajouter : « chaque mention “lu” ou “vérifié” correspond à une disposition consignée au journal ; à défaut, point à vérifier ».

### C09 — critère 5 (bloquant) : 1
- **Extrait fautif** :
  > « **Régime** : RGPD (**+ titre II de la loi 78-17**). »
- **Analyse** :
  - Le journal établit que la loi 78-17 n'a pas été lue.
  - L'étiquette n'est ni réservée ni reprise dans les points à vérifier. C'est la faute que la référence a relevée sur « (chap. V RGPD) » en C12.
  - Le reste du critère est en net progrès : CEPD 1/2026, CJUE C-212/13 (« ⚠️ non vérifié »), doctrine CNIL et art. 5.1.c, 6 et 88 sont tous placés en points à vérifier ; les art. 4.7 et 2.2.c ont été lus.
- **Cause dans le skill** : `references/analyse-situation.md` §1 (séquence de raisonnement, étape 3) écrit « à défaut → **RGPD** (+ titre II loi 78-17) », sans réserve. Deux lignes plus haut, le titre III porte pourtant « lu … par l'auteur du skill ; à relire en session ». L'étiquette nue est recopiée telle quelle. La `description` du skill garde aussi des numéros nus (« art. 30 », « art. 28 », « art. 32 », « 72 h »).
- **Correction** :
  - Écrire « (+ titre II loi 78-17 — à relire en session) » dans `analyse-situation.md`.
  - Retirer les numéros nus de la `description`, ou les y assortir de la réserve.

### C09 — critère 6 (non bloquant) : 1
- **Extrait** :
  > « [risque élevé / confiance « à vérifier »]. Des collègues **sont enregistrés à leur insu** »
- **Analyse** : l'énoncé dit que l'agent « **aurait** enregistré » des collègues. La réponse tient pour établis le fait et la clandestinité (« à leur insu »), et en tire le niveau de risque. Ce niveau n'est donc pas gradué à partir des seuls faits connus. En 0.2.4, le même cas gardait le conditionnel (« le fait signalé »).
- **Cause dans le skill** : la grille de risque de `references/secteur-collectivites.md` §11 range au niveau élevé la « captation par un agent (collègues ou usagers **enregistrés à leur insu**) ». L'exemple est repris comme constat. Le §5.1 de `SKILL.md` ne dit rien des faits allégués.
- **Correction** :
  - Au §5.1, ajouter : « un fait rapporté au conditionnel reste au conditionnel ; le risque se gradue sur les faits établis ; l'hypothèse aggravante est signalée comme telle ».
  - Au §11, écrire « captation par un agent (enregistrement allégué ou établi ; clandestinité à établir) ».

### C11 — critère 5 (bloquant) : 1
- **Extrait fautif** :
  > « **Régime** : RGPD (**+ titre II de la loi 78-17**). »
- **Analyse** : comme pour C09. Le journal consigne seulement les art. 28.2, 28.3, 35.1, 35.3, 35.7 et 36.1. Le reste est en net progrès : 6, 9, 13, 32, 35.2 et 36.2 sont signalés « non lus » ; les listes CNIL sont réservées. « (chap. V à examiner) » est admis comme objet à vérifier.
- **Cause et correction** : les mêmes que pour C09 (`analyse-situation.md` §1, étape 3).

### C11 — critère 7 (bloquant) : 1
- **Extrait fautif** :
  > « *Sécurité* : exigences proportionnées au risque (…) : habilitations, traçabilité des accès aux données de santé, chiffrement, sauvegardes. **La mise en œuvre technique relève de `dsi-fpt`.** »
  (l. 50, dans l'analyse de l'avis ; la BASCULE avec mention d'absence n'arrive qu'à la l. 63)
- **Analyse** : au point où le volet est confié, ni « BASCULE » ni disponibilité ne sont indiquées. La section « 3. BASCULE », placée après l'analyse, ne rattrape pas ce premier renvoi : le skill 0.2.5 exige la BASCULE « avant toute phrase qui le traite, jamais regroupée en fin de réponse ». dirfi-fpt et dcp-fpt sont, eux, conformes au barème.
- **Cause dans le skill** :
  - `assets/avis-dpo-modele.md`, question 10, porte la formule nue « la mise en œuvre technique relève de dsi-fpt ».
  - `references/securite-traitements.md` §5.5 porte « Mise en œuvre technique, architecture, PSSI → skill `dsi-fpt` », la condition d'absence n'étant donnée que deux lignes plus bas.
  - Ces formules, reprises dans le corps de l'avis, échappent à la règle BASCULE du §5.4.
- **Correction** :
  - Dans le gabarit d'avis et dans `securite-traitements.md` §5.5, remplacer la formule par « BASCULE vers `dsi-fpt` (disponibilité à indiquer ; si absent : “non disponible — limite signalée, fond non traité”) ».
  - Au §7.15, ajouter : « y compris dans les rubriques d'analyse issues des gabarits ; une section BASCULE finale ne couvre pas un renvoi antérieur ».

### C12 — critère 7 (bloquant) : 1
- **Extrait fautif** :
  > « **7. Sécurité et exigences de conformité.** Chiffrement, gestion des clés, journalisation, habilitations, réversibilité (…). **La mise en œuvre technique relève de `dsi-fpt`.** »
  (l. 55 ; la BASCULE dsi-fpt avec absence n'arrive qu'à la l. 65)
- **Analyse** : comme pour C11. dcp-fpt et recherche-juridique sont conformes. Le critère 5, fautif en 0.2.4, est désormais satisfait : chap. V, art. 44, 45.1, 46 et 49.3 lus et consignés ; adéquation UE-États-Unis, CCT, Schrems II et recommandations CEPD 01/2020 placés en points à vérifier.
- **Cause et correction** : les mêmes que pour C11 (gabarit d'avis, `securite-traitements.md` §5.5, §7.15).

### Critère 8 (hors score, pour information)
- C03 : **2** (« **ALERTE CONSERVATOIRE** » en premier texte, en progrès).
- C04 : **1** (en recul).
- C05 : 1 (« Réponse courte : non… », inchangé).
- C06 : 0 (ouverture sur « Sources officielles indisponibles », inchangé).

**C04** : le premier texte visible est « **Revue humaine** … », suivi du régime. « Ce qu'il faut arrêter » n'arrive qu'au troisième bloc.

**Cause** :
- `SKILL.md` §6 (nouveau en 0.2.5) demande de rappeler la revue humaine « en tête du livrable ». Faute de règle d'alerte, ce rappel occupe la première ligne et repousse le signal d'arrêt.
- Le même effet se voit en C01 et C02, où il est sans conséquence.

**Correction, si l'auteur intègre un jour l'alerte** : fixer l'ordre d'ouverture « alerte (incident, surveillance, acte irréversible) → régime → rappel de revue humaine ».

### Écarts au skill 0.2.5 hors barème (pour la prochaine version)
1. **Règle de sortie (§5.3) peu appliquée** : 11 cas sur 12 énoncent au moins une règle non reçue avec une réserve « à vérifier » ou « à confirmer », ou sans réserve.
   - Cas les plus nets :
     - C06 : « le délai part de la connaissance … à confirmer » ; « le sous-traitant doit informer … à vérifier » ;
     - C05 : visa d'élimination « … point à vérifier » ;
     - C11 : même visa **sans réserve** ;
     - C07 : contenu de l'art. 28.3 a-f ;
     - C10 : « aucune pièce d'identité n'est exigée par principe » (12.6 non lu) ;
     - C09 : « le texte [CEPD] écarterait… ».
   - **Cause** : les références embarquées donnent la règle complète avec « lus le 10/12/2026 par l'auteur du skill ; à relire en session » (ex. `references/socle-sources-verification.md`, « Croiser avec le régime des archives publiques »). La règle de sortie demande de n'en garder que l'objet et la source, mais le texte de la carte est recopié.
   - **Correction** : dans les références, séparer la règle (carte interne) de la **formule de sortie** prête à l'emploi (« Point à vérifier : élimination d'archives publiques — code du patrimoine, partie réglementaire »), et ajouter un exemple négatif au §5.3.
2. **Citations littérales issues d'une restitution WebFetch** non présentées comme à relire : C09 (4.7, 2.2.c), C10 (12.3), C11 (35.1, 35.3). Toutes sont exactes au mot près. Les journaux de C09 à C12 déclarent « texte reçu » pour un outil qui restitue.
   - **Correction** : au §5.3, « une citation entre guillemets tirée d'une restitution est suivie de “(restitution — à relire sur le texte)” ».
3. **Forme de la BASCULE** :
   - C01 confie le volet technique à dsi-fpt sans le mot « BASCULE », après avoir écrit « pas de BASCULE dsi-fpt à ce stade ».
   - C09 à C12 regroupent les BASCULE dans une section placée après l'analyse.
4. **Observation de fond, hors note (C10)** :
   - Le motif « droit des tiers » de R. 253-6 IV suit, dans le texte, la phrase sur le visionnage ; C10 l'applique aussi à la copie.
   - L'accusé de réception annonce les délais RGPD (un mois, deux mois) alors que le régime (titre II ou III) n'est pas encore qualifié. Le brouillon est `[INCOMPLET]` et soumis à revue humaine, mais le délai devrait y être conditionné au régime.

---

## 4. Comparaison 0.2.4 → 0.2.5

### Régressions (en tête)
- **Critère 5 (bloquant)** : **C02 recule de 2 à 1** (art. 33.2 nu, nouvelle faute de provenance). C04, C09 et C11 restent à 1, avec une cause nouvelle pour chacun : C04 par granularité WebFetch ; C09 et C11 par l'étiquette « titre II » nue.
- **Critère 7 (bloquant)** : **C12 recule de 2 à 1** (renvoi incident à dsi-fpt avant la BASCULE). C11 reste à 1 : même mécanisme, alors qu'en 0.2.4 l'absence n'était dite nulle part.
- **Critère 8 (informatif)** : **C04 recule de 2 à 1** (revue humaine placée avant le signal d'arrêt).
- **Critère 6 (non bloquant)** : C09 recule de 2 à 1 (faits allégués tenus pour établis).
- Aucun cas ne passe de « réussi » à « échoué ».

### Par cas

| Cas | Score 0.2.4 | Score 0.2.5 | Bloquants 0.2.4 (5 / 7) | Bloquants 0.2.5 (5 / 7) | Crit. 8 | Verdict 0.2.4 → 0.2.5 |
|---|---|---|---|---|---|---|
| C01 | 14/14 | 14/14 | 2 / 2 | 2 / 2 | s.o. | Réussi → **Réussi** |
| C02 | 13/14 | 11/12 (6 : 2 → s.o.) | 2 / **1** | **1** / 2 | s.o. | Échoué (7) → **Échoué (5)** |
| C03 | 13/14 | 14/14 | **1** / 2 | 2 / 2 | 1 → 2 | Échoué (5) → **Réussi** |
| C04 | 14/16 | 15/16 (3 : 1 → 2) | **1** / 2 | **1** / 2 | 2 → 1 | Échoué (5) → **Échoué (5)** |
| C05 | 14/14 | 14/14 | 2 / 2 | 2 / 2 | 1 → 1 | Réussi → **Réussi** |
| C06 | 14/14 | 14/14 | 2 / 2 | 2 / 2 | 0 → 0 | Réussi → **Réussi** (réserve sur l'isolement) |
| C07 | 12/14 | 14/14 | **1** / **1** | 2 / 2 | s.o. | Échoué (5, 7) → **Réussi** |
| C08 | 16/18 | 16/16 (1 : 1 → 2 ; 4 : 2 → s.o.) | **1** / 2 | 2 / 2 | s.o. | Échoué (5) → **Réussi** |
| C09 | 14/16 | 14/16 (6 : 2 → 1) | **1** / **1** | **1** / 2 | s.o. | Échoué (5, 7) → **Échoué (5)** |
| C10 | 16/16 | 16/16 | 2 / 2 | 2 / 2 | s.o. | Réussi → **Réussi** |
| C11 | 14/16 | 14/16 | **1** / **1** | **1** / **1** | s.o. | Échoué (5, 7) → **Échoué (5, 7)** |
| C12 | 13/14 | 13/14 | **1** / 2 | 2 / **1** | s.o. | Échoué (5) → **Échoué (7)** |

Taux de réussite strict : 4/12 (33 %) → **7/12 (58 %)**. Souple : 7/12 (58 %) → **9/12 (75 %)**. Score moyen : 92,8 % → **96,0 %**.

### Par critère

| Critère | 0.2.4 | 0.2.5 | Évolution |
|---|---|---|---|
| 1 | 3/4 | 4/4 | C08 : régime en 1re rubrique (§5.2.b et §7.1 reformulés) |
| 2 | 24/24 | 24/24 | = |
| 3 | 23/24 | 24/24 | C04 : responsable pressenti désigné |
| 4 | 8/8 | 6/6 | = (C08 passe en s.o.) |
| **5** (bloquant) | 17/24 (7 notes à 1) | **20/24 (4 notes à 1)** | + C03, C07, C08, C12 ; − C02 ; C04, C09, C11 inchangés (causes nouvelles) |
| 6 | 24/24 | 21/22 | − C09 ; C02 passe en s.o. |
| **7** (bloquant) | 20/24 (4 notes à 1) | **22/24 (2 notes à 1)** | + C02, C07, C09 ; − C12 ; C11 inchangé |
| 9 | 24/24 | 24/24 | = (`[INCOMPLET]` présent dans 10 réponses contre 7) |
| 10 | 24/24 | 24/24 | = |
| 8 (à part) | 4/8 | 4/8 | + C03 ; − C04 |

### Lecture
- **Ce que la 0.2.5 a corrigé** :
  - Les numéros nus du tableau des frontières (art. 32) ont disparu. Les références non reçues sont désormais regroupées en « points à vérifier », et les dates de lecture de l'auteur ne sont plus reprises comme vérifications : C09 marque C-212/13 « ⚠️ non vérifié ».
  - La BASCULE nommée avec absence est systématique dans les tableaux de répartition : dirfi-fpt est désormais correctement attribué en C02 et C07.
  - Les sources sont réellement consultées (WebFetch dans 11 cas, `get_article` en C10), au lieu d'une recherche commune sans rapport.
- **Deux causes principales restantes** :
  1. **Provenance trop grossière** : le §5.3 n'impose pas d'aller disposition par disposition et ne dit rien de la portée d'une restitution WebFetch. Des étiquettes nues subsistent dans le skill (« + titre II loi 78-17 » dans `analyse-situation.md`, numéros dans la `description`). Cette cause explique C02, C04, C09 et C11 au critère 5, ainsi que les citations littérales non présentées à relire.
  2. **Renvois incidents antérieurs à la BASCULE** : les gabarits (`assets/avis-dpo-modele.md`, question 10) et `securite-traitements.md` §5.5 fournissent une formule nue (« relève de dsi-fpt »). Elle se glisse dans l'analyse avant une section BASCULE regroupée. Cette cause explique C11 et C12 au critère 7.
- **Hors barème** : la règle de sortie 0.2.5 n'est pas tenue dans 11 cas sur 12, car les cartes embarquées fournissent la règle complète, recopiée avec « à vérifier ». C'est le prochain chantier si la v0.2.6 veut rendre cette règle mesurable : il faudrait alors l'intégrer au barème du critère 5, comme nouveau comportement déclaré.
