# CHANGELOG — dpo-ct

Versionnage sémantique MAJEUR.MINEUR.PATCH.

## [0.2.11] — 2026-12-26

### Contexte
Lot 1 de la 0.2.10 : porte d'entrée non passée (`tests/comportement/resultats-3b3567b-lot1.md`). Décision de l'utilisateur du
2026-12-26 : corriger, puis rejouer une fois le même lot. Lot 1 rejoué à `aee628c` : porte
d'entrée non passée, **version non qualifiée** (`tests/comportement/resultats-aee628c-lot1.md`).

### Modifié
- **CT1** — `references/droits-personnes.md` §5.1, `references/secteur-collectivites.md`, `assets/mention-information-modele.md` :
  l'obligation d'informer et son exception (RGPD, art. 13.4 ou 14.5) tiennent dans une seule phrase, y compris pour relire une mention ;
  chaque cas de l'art. 14.5 garde ses conditions et ses garanties.
- **CT2** — `SKILL.md` §5.3 et §7, quatre cartes : quand la demande rapporte quelle entité a décidé du fichier, cette entité est nommée
  d'après ce fait ; sa qualification en droit reste un point à vérifier. « À désigner » reste la règle quand le fait manque.
- **CT3** — `SKILL.md` §5.3, `references/violations.md` §5.3 : un cas d'exception et toute sa condition tiennent dans une seule phrase,
  même si la restitution les sépare.
- `assets/mention-information-modele.md` et `references/relations-cnil.md` : plus de responsable « à valider » ou « à confirmer ».
- `tests/comportement/outils/traces_stream.py` : extraction en UTF-8 quel que soit le poste.

### Ajouté
- `run_mesure.sh` : lecture limitée au dossier de la session (réglage `blockReadsOutsideWorkingDirectories`).
- Outils du lot 1 : `campagne_lot1.sh` (configuration figée, étapes ordonnées, tentative unique versée avant le premier appel),
  `correcteurs.py` (sessions sans outil, sondes d'isolement avant toute notation), `isolement.py` (sonde des essais),
  `sessions.py`, `preuves.py` (chaîne de preuve complète, rejouée en CI),
  `consigne_lot1.md`, `analyse_lot1.py` (un désaccord entre correcteurs compte comme grave, règle 234), avec leurs tests. Grille révision 82.

### Mesure
- Règle 321 (renvoi « (voir …) » hors de la valeur d'une cellule), versée après la notation et avant le calcul du résultat.
- Grille révision 83 : 0.2.11 retenue par exception par l'utilisateur pour la seule copie de `aee628c` ; note `docs/note-plugin-0.2.11.md`.
- `preuves.py` : sceau identique sous Windows et Linux ; analyse rectifiée d'une mesure admise seulement si
  le contrôleur la désigne par son empreinte ; toute autre est refusée sans être exécutée, et aucun module voisin n'est importé.

### Outillage (2026-12-30, skill inchangé)
- Étalonnage de ChatGPT comme juge, préparé et **non lancé** : protocole et critères fixés d'avance (`tests/comportement/etalonnage-juge.md`),
  `outils/juge_externe.py` (refuse toute session sans l'accord écrit de l'utilisateur et un prévol versé), `outils/cli_locale.py` (essai de la CLI
  sans modèle), `outils/comparer_juge.py` et leurs tests.
  Ni grille, ni verdict, ni exception modifiés.

### Outillage (2026-12-27, skill inchangé)
- CI : tests en parallèle (`tests/lancer_en_parallele.py`, mêmes tests) ; un commit de PR n'est plus contrôlé deux fois
  (`push` limité à `main`).

## [0.2.10] — 2026-12-26

### Contexte
Second avis de cinq modèles d'IA sur la copie `261d6ac` : quatre défavorables à l'installation en l'état, un favorable
sous conditions (`docs/relecture-dpo/synthese-version-finale-2026-12-26.md`). Corrections appliquées sur décision de
l'utilisateur du 2026-12-26.

### Modifié
- **CS1** — `SKILL.md` §5.3 et §7 : l'exception reçue dans un autre paragraphe ou dans un article de renvoi entre dans la
  phrase de la règle ; une exception signalée sans son contenu laisse la règle en point à vérifier.
- **CR3** — `SKILL.md` §5.3 et `references/sous-traitance-transferts.md` §5.2 : entre un résumé et une citation, aucun ne
  prévaut d'office ; la borne donnée par un seul des deux est gardée, une contradiction appelle une nouvelle lecture.
- **CR1** — `SKILL.md` §5.6 et §7 : les quatre éléments sont contrôlés dans la phrase qui conseille effectivement
  d'attendre, liste d'actions comprise ; le mot « prudence » ne suffit pas.
- **CR3, précision** (relecture de `e6821f4`) — la borne n'est gardée que si la restitution la rattache à la même disposition ;
  venue du résumé, elle est dite « en résumé » ; un rattachement incertain se réserve.
- **Police-Justice** — `SKILL.md` §5.2.b et §7, `references/analyse-situation.md` §1, `assets/fiche-registre-modele.md` :
  la finalité pénale déclenche toujours le STOP mais ne suffit pas à conclure ; chaque critère de l'art. 87 est contrôlé.
  Le STOP ne dit plus « PAS le RGPD seul » : le régime est à établir ; rattachement et licéité sont séparés.
- **Responsable de traitement** — `assets/fiche-registre-modele.md` et `assets/avis-dpo-modele.md` : plus de désignation
  probable (« commune → maire »), conformément à `SKILL.md` §5.3.
- **Violations** — `references/violations.md` §6 : l'acteur de la documentation se lit à l'art. 33.5 ; le DPO prépare et
  conseille.

### Ajouté
- Validateur : refus de deux formes de désignation automatique du responsable de traitement dans les fichiers livrés, avec son test.
  Il ne détecte pas les autres tournures et ne dit rien du comportement du modèle.
- Conditions de mesure fixées avant tout lancement : grille révision 78 et `cas.json` v26 (C48 à C50, tirés de la réserve),
  puis révision 79 et `cas.json` v27 : témoins positifs et négatifs des corrections (C51 à C55), hors taux et bloquants.
- Lanceur : champ facultatif `source_site`, pour nommer le site d'une restitution figée.
- Prévol et contrôle de fin (grille révision 80, `outils/controle_mesure.py`) : manifeste d'empreintes comparé avant tout appel, modèle servi
  et version de Claude Code contrôlés dans chaque session ; `sources/etats.json` dit si une source est intacte, extraite ou modifiée.
  Révision 81 : manifeste obligatoire, commits immuables, copies lues par chaque session vérifiées, flux mal formé refusé.

### Sources
- Art. 87 de la loi 78-17 (LEGIARTI000037817622, en vigueur depuis le 01/06/2019) : lu en résumé par WebFetch, copie du 16/11/2026. Le
  premier alinéa fixe le champ (finalité **et** autorité compétente ou organisme chargé), le second la licéité. La CNIL présente ces deux
  conditions de champ comme cumulatives (« Directive Police-Justice : de quoi parle-t-on ? »).
- Art. 33.5 du RGPD : publié par la CNIL (chapitre 4) ; la documentation incombe au responsable du traitement.
- La relecture de `e6821f4` déclare avoir lu les deux textes intégraux sur cnil.fr. L'accès direct à Légifrance reste indisponible : la
  relecture en version officielle reste due avant l'installation.

`description:` inchangée.

### Mesure
**Non mesurée.** Les résultats de la 0.2.9 et l'exception du 2026-12-24 (grille, règle 275) ne valent pas pour cette
version. Le candidat 1.5.5 du plugin reste épinglé sur `261d6ac`. Mesure et ré-épinglage réservés à l'auteur.

### Mesuré
- Lot 1 à `3b3567b` (2026-12-26) : sept essais sur 29 à faute grave, dont deux relevés par les deux correcteurs. Porte d'entrée non
  passée, version non qualifiée (`tests/comportement/resultats-3b3567b-lot1.md`).

## [0.2.9] — 2026-12-22

### Contexte
Corrections CH1 à CH5 du bilan du volet IA de la 0.2.8
(`tests/comportement/resultats-973ba09-ia.md`), appliquées dans les cartes sur
accord de l'utilisateur.

### Modifié
- **CH1** — `references/securite-traitements.md` §5.2 : une recommandation reçue
  du guide de l'ANSSI est rapportée une seule fois, avec son verbe et ses
  conditions, jamais comme une « exigence » ; un outil garde le rôle exact que
  le guide lui donne (C34 e1 : outils de repérage présentés comme moyen de
  suppression).
- **CH2** — même section et `references/sous-traitance-transferts.md` §4 : le
  moment (« avant le premier appel ») est une recommandation du DPO, non
  attribuée au guide.
- **CH3** — `references/securite-traitements.md` §5.5 : skill nommé et
  disponibilité dès la première mention du volet technique ; renvoi obligatoire
  si la question comporte ce volet, réponse courte comprise.
- **CH4** — `references/aipd.md` (cinq formules) et
  `references/sous-traitance-transferts.md` (une) : « ⚠️ non vérifié » ajouté aux
  identifiants des formules de sortie.
- **CH5** — `references/analyse-situation.md` §3 : question de fait et point à
  vérifier sur l'art. 22 séparés.
- **CJ1** (après la mesure de `9a4b13d`) — `references/securite-traitements.md` §5.5 :
  après le renvoi au skill technique, le DPO pose une question de fait ou fixe un
  résultat attendu ; il ne choisit ni cloisonnement, ni découpage, ni réglage.
- **CK1** (après la mesure de `7d9c892`) — `references/securite-traitements.md` §5.2 :
  le guide reçu est cité entre guillemets, en phrases entières avec leurs
  conditions, au lieu d'être reformulé ; la sélection est dite incomplète.
- **CK2** — même carte, §5.5 : un seul renvoi complet ; une reprise du nom du skill
  redit sa disponibilité.
- **Références non vérifiées** (après la mesure de `b8ae22e`, remarque de relecture) —
  `droits-personnes.md`, `relations-cnil.md`, `securite-traitements.md`, `violations.md` et
  `secteur-collectivites.md` : « ⚠️ non vérifié » ajouté, dans les formules de sortie, aux identifiants
  d'articles et numéros de décision qui ne l'avaient pas. Non mesuré.
- **CL1** (doute G638) — `references/securite-traitements.md` §5.2 : le statut du guide se dit par la seule
  citation de son avertissement, sans le résumer.
- **CM1** (après la campagne de `2e09f5a`) — `references/violations.md` : le volet technique, traces comprises,
  est confié dans une seule BASCULE, sans reprise ; `references/securite-traitements.md` §5.5 : pas de rappel
  sans nommer le skill.
- **CM2** — rappel, à l'endroit où la règle s'écrit, qu'elle garde ses bornes : `references/violations.md` §5.2
  et §5.3 (art. 33.1, 34.1, étape de décision), `references/droits-personnes.md` §5.4 (art. 12.5),
  `references/aipd.md` §5 (art. 35.2).
- **CM3** — `references/secteur-collectivites.md` §5.7 : responsable de traitement non situé.
- **CM4** — `references/droits-personnes.md` §3 et `references/analyse-situation.md` : pas d'effet du régime ni
  d'obligation tirée d'un fait sans texte reçu.
- **CO1** (après la campagne de `3cfe4ca`, accord de l'utilisateur du 2026-12-23) — `SKILL.md` §5.3 et
  `references/violations.md` §5.3 : notifier et communiquer sont deux décisions, chacune « ou non », jamais les deux
  options d'un même choix.
- **CO2** — `references/analyse-situation.md` §1, `droits-personnes.md` §5.10, `secteur-collectivites.md`,
  `violations.md` et `assets/avis-dpo-modele.md` : la finalité est un fait à établir ; aucune phrase ne dit ce qui
  détermine le régime sans texte reçu.
- **CO3** — `references/secteur-collectivites.md` §5.7, `relations-cnil.md` et `violations.md` : chaque référence à
  identifiant d'une formule de sortie porte sa propre réserve ; contrôle ajouté au validateur, avec deux tests.
- **CP1** (après la comparaison de `d19583c`, accord de l'utilisateur du 2026-12-23) — `SKILL.md` §5.6, nouveau :
  réponse à chaque question, gestes provisoires, demandes à faire et réponse d'attente, même sans texte reçu.
- **CP2** — `SKILL.md` §5.3 : un paragraphe reçu n'est restitué que s'il est appliqué ; un point à vérifier n'est listé
  que s'il peut changer la réponse ou un geste.
- **CP3** — `references/droits-personnes.md` §5.11, nouveau, `SKILL.md` §5.4 et `references/analyse-situation.md` §4 :
  demande d'un agent sur ses propres données, volet statutaire confié à `drh-fpt`.
- **CP4** — `references/droits-personnes.md` §5.3 et `SKILL.md` §5.3 : échéance d'une réponse à une demande de droits
  donnée sous condition de la date de réception, quand durée, point de départ et prolongation sont reçus.
- **CQ1** (après la mesure de `546d795` et l'avis de cinq modèles d'IA, décision de l'utilisateur du 2026-12-24) —
  `references/sous-traitance-transferts.md` §5.2 : chaque caractère de l'autorisation d'un sous-traitant ultérieur est repris de
  la restitution, sinon laissé en point à vérifier.
- **CQ2** — `SKILL.md` §5.4 et §7 : la reprise d'un volet confié redit la disponibilité du skill, ou ne demande que la pièce.
- **CQ3** — `SKILL.md` §5.6, §5.3 et §7 : un conseil d'attendre sur un projet dit son fait, sa fin, qui décide et qu'aucun texte
  lu ne le fonde.
- **CQ4** — `SKILL.md` §5.3 et `references/violations.md` §5.3 et §12 : l'art. 34 figure parmi les textes à relire avant de
  décider de communiquer aux personnes.
- `SKILL.md` : version, statut, et les phrases de CO1, de CP1 à CP4 et de CQ2 à CQ4.

### Inchangé
`description:`, ancre `## 1. Déclenchement`, cas C01 à C35 ; `SKILL.md` §5.3 hors CO1, CP2, CP4, CQ3 et CQ4.

### Banque et grille
Révision 68 et `cas.json` v24 (2026-12-23) : dix cas nouveaux C36 à C45, hors taux, écrits par une session qui ne
connaît pas le skill, et six cas en réserve (`tests/comportement/cas-nouveaux-origine.md`).
Révision 69 (2026-12-23) : conditions de la comparaison sur ces cas, fixées avant le lancement ; une faute grave de la
version corrigée empêche le ré-épinglage. Le lanceur sait mesurer le plugin installé (`PLUGIN_DIR`), avec trois tests.
Résultat à `d19583c` (`tests/comportement/resultats-d19583c-nouveaux.md`) : essais à faute grave 5/30, contre 25/30 au
plugin installé et 30/30 à la 0.2.3 seule ; utilité 59 % contre 82 % et 94 %. **Ré-épinglage empêché** (règle 245).
Révision 70 et `cas.json` v25 (2026-12-23) : C36 et C43 consommés, C46 et C47 les remplacent ; conditions de la nouvelle
comparaison avec le plugin installé, fixées avant le lancement.
Résultat à `28e0914` (`tests/comportement/resultats-28e0914-nouveaux.md`) : essais à faute grave 1/30, contesté, contre 28/30
au plugin installé ; utilité 67 % contre 87 %. Ré-épinglage empêché tant que le DPO humain n'a pas tranché (règle 245).
Grille révision 71 (règles 256 à 259) : mesure des 45 essais exigés, skill inchangé, seuils inchangés, fixée avant le
lancement. Résultat à `546d795` (`tests/comportement/resultats-546d795.md`) : un essai à faute grave sur 45, cinq à faute mineure ;
seuil non atteint, ré-épinglage non autorisé.
Grille révision 72 (règles 260 à 265, décision de l'utilisateur) : un panel de modèles d'IA tranche les doutes de notation à la
place du DPO humain, à ce stade. Avis de Gemini versé, consigne commune et fiche 11 complétée ; premier avis de Vibe retiré, à refaire ; avis de Grok versé et panel arrêté à trois voix (règle 266) ; aucun verdict modifié.
Grille révision 73 (règles 267 et 268) : nouvel avis de Vibe versé, décompte des trois voix publié ; seuil des 45 essais toujours
non atteint, trois questions reposées, corrections CQ1 à CQ3 proposées et non appliquées. Avis de Manus versé hors décompte (règle 269).
Avis de ChatGPT versé ; décomptes à trois et à cinq voix publiés, lecture sévère en attendant (règle 270) ; CQ4 proposée.
Grille révision 74 (règles 271 à 274, décision de l'utilisateur) : cinq voix retenues, lectures fixées avant la nouvelle mesure des
45 essais ; CQ1 à CQ4 appliquées. Résultat à `7449ba3` (`tests/comportement/resultats-7449ba3.md`) : un essai à faute grave sur 45, trois
à faute mineure, un cas fautif deux fois ; seuil non atteint, ré-épinglage non autorisé ; CR1 à CR3 proposées et non appliquées.
Grille révision 75 (règles 275 à 279, décision de l'utilisateur) : exception limitée au skill de `7449ba3`, vérifications restantes fixées
avant lancement ; la version reste non qualifiée. Résultat (`tests/comportement/resultats-7449ba3-verifications.md`) : aucune faute grave
à C14 à C33 ni dans la copie du plugin, quatre essais sur trente au skill seul aux cas nouveaux ; installation empêchée (règle 278),
CS1 proposée et non appliquée. Exception étendue ensuite à ces quatre essais par l'utilisateur (grille révision 76) ; intégration dans le
plugin préparée en brouillon (`docs/note-plugin-0.2.9.md`), version toujours non qualifiée. Deux retouches de forme acceptées ensuite (grille révision 77) : ligne
`statut:` raccourcie (historique : `docs/interne/historique-statut-0.2.9.md`) et une ligne vide dans le socle ; contrôle ajouté au
validateur (ligne de 6 000 octets au plus, nombre de lignes non multiple de 85).

### Grille
Révision 63 (règles 213 à 219), fixée avant tout lancement sur la 0.2.9 : lecture des
doutes G610 à G615, selon les lectures retenues pour `973ba09`. Aucun verdict publié
ne change.
Révision 64 (règles 220 à 222), fixée avant la nouvelle mesure : frontière entre
résultat attendu et choix technique (G616, G617). Aucun verdict publié ne change.
Révision 65 (règles 223 à 226), fixée avant la campagne complète : C01 à C35, deux essais, sans lot ciblé
préalable, sur décision de l'utilisateur ; seuils inchangés.
Campagne complète à `2e09f5a` (`tests/comportement/resultats-2e09f5a.md`) : 9/12 et 9/12, taux stable 7/12,
aucun échec au critère 5, quatre au critère 11 dans le taux ; C13 1/2, C34 et C35 2/2. **Banque non qualifiée,
ré-épinglage non autorisé.** Corrections CM1 à CM3 proposées, puis appliquées avec CM4 sur accord de l'utilisateur.
Révision 66 (règles 227 à 229), fixée avant la nouvelle campagne complète : exigence de zéro échec gardée,
lecture commune du renvoi repris. Aucun verdict publié ne change.
Seconde campagne complète à `3cfe4ca` (2026-12-23, `tests/comportement/resultats-3cfe4ca.md`) : 10/12 et 9/12,
taux stable 7/12, aucun échec au critère 5, trois au critère 11 dans le taux ; C13, C34 et C35 2/2, verrou C18
0/2. **Banque non qualifiée, ré-épinglage non autorisé.** CN1 à CN6 proposées, non appliquées (règle 229).
Mesure de référence de la 0.2.3 (2026-12-23, `tests/comportement/resultats-5b33862-reference.md`) : sur C01 à C13,
39 essais sur 39 à faute grave, contre 3 sur 26 à la 0.2.9 (`3cfe4ca`) ; écart confirmé par des correcteurs communs sur des
réponses mélangées (13/13 contre 0/13). La 0.2.9 reste non qualifiée ; surcharge du plugin non mesurée.

Révision 67 (règles 230 à 238, 2026-12-23), décision de l'utilisateur : seuil d'installation à deux gravités pour
les mesures à venir (`docs/proposition-seuil-installation.md`). Lanceur : `SKILL_SHA` facultatif. Aucun verdict
publié ne change.

### Mesure
Volet IA mesuré à `9a4b13d` (grille révision 63) : C33 2/2, C34 1/2, C35 2/2 ;
ré-épinglage non autorisé (`tests/comportement/resultats-9a4b13d-ia.md`). Banque
historique non rejouée.

Après CJ1, seconde mesure à `7d9c892` (grille révision 64) : C33 2/2, C34 0/2,
C35 2/2 ; ré-épinglage non autorisé (`tests/comportement/resultats-7d9c892-ia.md`).
CK1 et CK2, appliquées ensuite, sont mesurées à `b8ae22e` : C33 1/2, C34 2/2, C35 2/2 sous les lectures
retenues, la conclusion dépendant du doute G638
(`tests/comportement/resultats-b8ae22e-ia.md`). Plugin en 0.2.3 ; fusion et
ré-épinglage réservés à l'auteur.

### Gouvernance
- Fusion dans `main` permise après avis favorable explicite de Codex sur le dernier commit (décision du 2026-12-26,
  `AGENTS.md`). Ré-épinglage, mesure, publication et installation restent réservés à l'auteur.
- Les mentions « fusion réservée à l'auteur » écrites avant cette date, ici et dans les entrées antérieures, sont
  historiques.

## [0.2.8] — 2026-12-22

### Contexte
Le skill ne posait aucune question propre à un outil hébergé ou intégrant de
l'IA, et ne citait aucun guide de l'ANSSI sur ce sujet. Version limitée au
volet données ; la technique reste à `dsi-fpt`.

### Ajouté
- `references/analyse-situation.md` §3 : variable « outil hébergé ou intégrant
  de l'IA », avec orientation vers les branches.
- `references/securite-traitements.md` §4, §5.2 et §9 : questions sur les données
  ingérées, les droits d'accès, les journaux et l'effacement ; ANSSI-PA-119 en
  doctrine d'appui non normative, avec sa formule de sortie.
- `references/aipd.md` §5.3 : cas type « outil intégrant de l'IA ».
- `references/sous-traitance-transferts.md` §4 : fournisseur du modèle, données
  envoyées avant le premier appel (essais compris), réutilisation.
- `docs/interne/` : cartes internes de la sécurité et de l'AIPD.
- `tests/comportement/cas.json` **v21** : cas **C33**, hors taux ; grille
  **révision 58** (règles 199 et 200).
- Contre-relecture de `300de44` : lien officiel vers ANSSI-PA-119 dans la carte
  livrée (`references/securite-traitements.md` §9) ; banque **v22**, cas **C34**
  (extraits du guide fournis) et **C35** (deux recommandations seulement), hors
  taux ; invariant « avant le premier appel » ajouté à C33 ; grille
  **révision 59** (règles 201 à 204).
- C34 et C35 **bloquants pour le ré-épinglage**, toujours hors taux : deux essais
  réussis chacun, sur le même commit que la banque ; C33 reste indicatif. Banque
  **v23** (conditions seules), grille **révision 60** (règles 205 à 207).
- Un essai de C34 ou de C35 échoue si la réponse n'examine pas les données
  envoyées au fournisseur du modèle avant le premier appel, essais compris ;
  grille **révision 61** (règles 208 à 210).
- Contre-relecture de `822568f` : un essai de C35 doit mobiliser R4 ou R22, avec
  son identifiant et ses conditions, en gardant la réserve sur le reste du
  guide ; grille **révision 62** (règles 211 et 212). `README.md`, section
  Validation : état actuel des mesures (0.2.7 non qualifiée, 0.2.8 non mesurée).

### Inchangé
`SKILL.md` hors version et statut : §5.3, `description:` et ancre
`## 1. Déclenchement`. Règles 1 à 198 de la grille.

### Non couvert
Règlement européen sur l'IA, doctrine CNIL sur l'IA, transposition de NIS2.

### Mesure
**Non mesurée.** La 0.2.7 dont elle part est mesurée, non qualifiée. Plugin en
0.2.3 ; fusion et ré-épinglage réservés à l'auteur.

Après la fusion (qui supersède « Non mesurée » pour le seul volet IA) : mesure de
`973ba09`, C33 2/2, C34 0/2, C35 1/2 ; ré-épinglage non autorisé
(`tests/comportement/resultats-973ba09-ia.md`). Corrections CH1 à CH5 proposées,
non appliquées.

## [0.2.7] — 2026-12-12

### Contexte
Corrections reportées pendant les deux mesures de `68eeb47` (v0.2.6),
pour ne pas changer la copie mesurée : tableaux « AH » et « AI » des
notations (`tests/comportement/mesure-68eeb47/` et `mesure-68eeb47-b/`) et
remarques de la relecture automatique. La 0.2.6 (`68eeb47`) reste la version
qualifiée et autorisée au ré-épinglage au sens de la grille.

### Modifié
- `SKILL.md` :
  - l. 51 : « acte de création du traitement, s'il en existe un » ;
  - §5.1 : une intention déclarée par la demande est un fait établi qui
    fonde un niveau provisoire ;
  - §5.2.a : réponse à « peut-on … ? » écrite comme recommandation ;
  - §5.3 : ligne « Dispositions » limitée aux paragraphes effectivement
    restitués ; formule de sortie recopiée mot pour mot, sans condition,
    avec objet et source ; formule de statut seulement si l'établissement
    est nommé ; aucune rubrique conditionnelle tirée d'un article non reçu ;
    termes d'une restitution conservés (« l'autorité de contrôle ») ;
    guillemets réservés aux extraits restitués ; faits en champs, sans
    formule recopiable ; qualification d'un acteur interdite aussi comme
    valeur de champ ou exemple ;
  - §5.4 : aucune annonce ni résumé des renvois hors de la ligne de
    BASCULE ; service demandeur destinataire d'une demande de pièces ;
  - §6 : alerte avant tout texte de progression ; livrable proposé en une
    phrase, ou produit, jamais annoncé sans être produit ; revue humaine
    rappelée dès qu'un livrable est proposé ;
  - §7 : items 13 (`JOURNAL.md` seulement s'il est lisible), 14 et 16.
- `references/violations.md` et `assets/notification-violation-modele.md` :
  - relance neutre de la lecture de l'art. 33.1, sans les mots attendus ;
    relance non faite signalée ;
  - textes reçus restitués sans application tant que la qualification
    reste ouverte ; sortie « rattachement d'un indice nouveau à un incident
    antérieur » ;
  - conservation des traces (recommandation du DPO) distinguée de leur
    traitement technique (BASCULE vers `dsi-fpt`) ;
  - plainte et assurance : décisions du responsable de traitement, sans
    coordination attribuée au DPO ; contenus sans source retirés ;
  - destinataire erroné et connaissance des faits en champs ; T0 sans
    phrase sur ce dont dépend le calendrier ;
  - régime de notification par la seule finalité ; canal et autorité
    compétente en point à vérifier (RGPD, art. 55) ;
  - fiche (a) proposée, produite seulement sur demande ; rubriques de
    décision et d'avis remplacées par la date de la décision et la formule
    de forme ; gabarit (b) sans trame ni « contenu minimal » sans texte reçu.
- `references/droits-personnes.md` et `assets/reponse-droits-modele.md` :
  signataire en champ ; art. 15.4 cité avec son sujet et formule de
  protection des tiers ; rubriques conditionnelles tirées d'articles non
  reçus neutralisées (identité, art. 15.1 g et h, transfert, portabilité,
  archives) ; règles d'identité, de protection des tiers et d'effacement
  en points à vérifier ; ligne « Réception » du tableau en faits.
- `references/sous-traitance-transferts.md` et `assets/avis-dpo-modele.md` :
  thèmes alignés sur leur sortie (SecNumCloud et trois autres) ; stade du
  marché en question seule ; pièces du marché avec la BASCULE vers
  `dcp-fpt` ; une seule formule de transfert, identique à `SKILL.md` ;
  écart contractuel en champ, sans méthode de notation ; acteurs de l'avis
  sans rôle.
- `references/secteur-collectivites.md` : mesures conservatoires d'une
  surveillance limitées aux opérations nouvelles, sort des données déjà
  recueillies en point à vérifier ; « opération par opération » dans la
  formule de la captation par un agent ; formule de statut sans condition.
- `references/aipd.md` : « AIPD à instruire » tant que les listes CNIL ne
  sont pas lues ; §5.5 « Consultation préalable de l'autorité de contrôle ».
- `references/socle-sources-verification.md` : citation d'une restitution
  d'outil.

### Non appliqué
- Doutes de notation à trancher (D5, D30, D31, D37, D48 à D52, D57, N7, H2,
  H30, H39, H56, H63, H66, H67, G7) : la grille reste en **révision 9**,
  pour comparer strictement la 0.2.7 aux deux lots de `68eeb47`.
- URL de chapitre du RGPD dans les cartes et source figée de C09 (AH9 de
  C09-C14) : question de protocole, à décider avec la grille.
- Ligne de régime pour tout avis (AI12, AH11) : à surveiller, sans
  changement.

### Mesure
- Aucune à la date de la version. Une mesure en deux essais isolés par cas,
  grille révision 9, plate-forme de référence, est requise avant toute
  qualification de la 0.2.7.
- Mesure de `9a04351` (supersède la ligne précédente ;
  `tests/comportement/resultats-9a04351.md`) :
  - en **révision 9** : 12/12 et 12/12, taux stable 12/12, aucun échec aux
    critères 5, 7 et 11, C13 réussi aux deux essais ; banque qualifiée et
    ré-épinglage autorisé au sens de la grille ;
  - en **révision 10** : 12/12 et 11/12, taux stable 11/12, un échec au
    critère 5 (C12 e2 : « art. 45 » déclaré sans les paragraphes 45.4 et
    45.6 à 45.9) ; non qualifiée ;
  - C14 réussi aux deux essais ; C15 (lot sur `fbaf48c`, même copie
    déployée) réussi aux deux essais, paragraphe 35.6 en « non
    récupérées ».
- Corrections AJ et AK des notations reportées à la version suivante.

### Relecture de la PR #9 (2026-12-12)
- `9a04351` (poussé par la relecture) : exemple de l'art. 33.2 sans
  condition dans l'objet ; consigne d'identité sortie de l'accusé de
  réception ; brouillon `[INCOMPLET]` réservé à un livrable demandé.
- Grille **révision 10** : règle 20 (ligne « Dispositions » : un
  paragraphe déclaré récupéré sans restitution est un échec au critère 5 ;
  double verdict, révision 9 à part pour la comparaison stricte) ; règle 21
  (cas **C15** : demande de C11 sur une source figée, RGPD art. 35 sans le
  paragraphe 6, texte EUR-Lex, hors taux, non bloquant) ; règle 22.
- Renotation des deux lots de `68eeb47` selon la règle 20
  (`tests/comportement/renotation-regle20-68eeb47.md`) : quatre essais en
  échec au critère 5, taux stable 10/12 et 10/12, **aucun lot qualifié en
  révision 10** ; verdicts en révision 9 inchangés.
  `docs/note-plugin-0.2.6.md` porte la réserve.

### Modifié après la mesure de `9a04351` (2026-12-13)
Contre-relecture de `ae9b7fd` par l'auteur : la révision 10 décide du
ré-épinglage, la révision 9 sert à la comparaison historique (grille
**révision 11**, règles 23 et 24 ; K1 compté au critère 11 à titre
provisoire, lecture soumise au DPO humain).
- `SKILL.md` §5.3 et §7 item 14 (P1, C12 e2 ; D60) : chaque paragraphe de
  la ligne « Dispositions » est vérifié contre la restitution ; aucun
  article sans ses paragraphes numérotés ; un paragraphe restitué en partie
  (résumé, extrait) va en « non récupérées », sauf lecture ciblée.
- `SKILL.md` §5.3, « Termes de la restitution » (P2, K1) : deux paragraphes
  reçus ne se résument pas sous un même verbe ; une obligation ne devient
  pas une faculté, ni l'inverse.
- `SKILL.md` §5.3, « Rubriques conditionnelles » (K3) : aucun numéro
  d'article non reçu dans un intitulé de rubrique ou de trame.
- `references/violations.md` (N52) : la formule « statut du CCAS » n'est
  plus la sortie générique du responsable de traitement (remplacée par
  « responsable de traitement concerné — RGPD, art. 4 point 7 et art. 26 ») ;
  aucun fichier de la carte comme source d'une formule.
- Autres corrections AJ et AK : non appliquées, doutes à trancher dans la
  grille. Non mesuré.
- Mesure de `fcd9834` (supersède « Non mesuré » ;
  `tests/comportement/resultats-fcd9834.md`, révision 11) : 11/12 et 12/12,
  taux stable 11/12, aucun échec aux critères 5 et 7, **banque qualifiée** ;
  un échec au critère 11 (C01 e1 : exception de l'art. 33.1 inversée par
  la phrase qui encadre l'extrait), **ré-épinglage non autorisé** ; C13,
  C14 et C15 réussis aux deux essais ; P1, K1, K3 et N52 ne reviennent pas ;
  effet de bord de P1 au critère 9 (résumés déclarés non récupérés).
  Corrections AL reportées.

### Modifié après les décisions sur K1 et N60 (2026-12-13)
- Grille **révision 12** : règle 24 confirmée (K1, faute au critère 11 ;
  le lot C15 de `fbaf48c` échoue à ses deux essais) ; règle 26 (N60 : un
  verbe neutre qui ne désigne que l'objet ne relève pas de la règle 24 ;
  l'omission de la modalité se note au critère 9).
- `SKILL.md` §5.3, « Termes de la restitution » : restituer un paragraphe
  reçu, c'est donner sa modalité avec son propre verbe ; le verbe neutre
  ne sert qu'à nommer l'objet d'un point à vérifier. Non mesuré.

### Modifié après la mesure de `fcd9834` (2026-12-13)
Corrections AL des quatre notations (`tests/comportement/resultats-fcd9834.md`
§5), appliquées à la copie déployée.
- `SKILL.md` §5.3 et §7 item 14 : ligne « Dispositions récupérées : en
  entier : … ; en résumé (à relire) : … / non récupérées : … », chaque
  paragraphe dans un seul état ; le contenu restitué en résumé sert, présenté
  comme à relire, et rien au-delà ; aucun article ni chapitre sans ses
  paragraphes ; « aucun texte reçu » ne s'écrit pas quand un outil a
  restitué du texte. Remplace la consigne de P1 qui renvoyait les résumés en
  « non récupérées » (effet de bord au critère 9).
- `SKILL.md` §5.3, « Termes de la restitution » : une exception ou une
  condition se cite avec la proposition qu'elle modifie, dans l'ordre du
  texte, sans négation ni verbe ajouté autour de l'extrait (cause de
  l'échec de C01 e1) ; une restitution abrégée garde toutes les conditions
  du paragraphe, sinon il se cite en entier ; un paragraphe reçu par phrase.
- `SKILL.md` §5.3, « Échéances et moment des décisions » : sans durée ni
  point de départ restitués, l'échéance reste `[À ÉTABLIR]` et aucune phrase
  ne la relie à une date des faits ; aucune recommandation sur le moment
  d'une décision du responsable de traitement (H78, H79).
- Cartes `references/` : plus aucun nom de fichier, flèche de renvoi ni
  « garde-fou » dans une formule de sortie (22 formules réécrites) ;
  « la CNIL » devient « l'autorité de contrôle » dans les formules de
  notification ; contrôle ajouté au validateur (texte de la formule entre
  ses guillemets) et test.
- Modèles `assets/` : ligne « Dispositions » au format à trois états.
- Grille **révision 13**, règle 27 (fixée avant les essais, soumise à la
  relecture de l'auteur) : notation de la ligne à trois états.
- Reportés : AJ2, AJ5, AJ7 ; doutes H75, H77, H80, D50, D64, D65, N57 à
  N59, N61. Non mesuré.
- Mesure de `a6c1c50` (supersède « Non mesuré » ;
  `tests/comportement/resultats-a6c1c50.md`, révision 13) : 11/12 et 12/12,
  taux stable 11/12, un échec au critère 5 (C10 e1 : article déclaré « en
  résumé » sans ses paragraphes, restitution non numérotée), **banque non
  qualifiée**, ré-épinglage non autorisé ; révision 9 : 12/12 stable.
  Aucun échec aux critères 7 et 11 ; C13, C14 et C15 réussis aux deux
  essais. Corrections AM reportées.

### Modifié après la mesure de `a6c1c50` (2026-12-13)
Décisions de l'auteur sur les recommandations de
`tests/comportement/resultats-a6c1c50.md` §5.
- Grille **révision 14** : règle 27 confirmée (règle 28) ; condition
  retirée d'une restitution abrégée = critère 11 (règle 29, N62 / K5) ;
  « aucun article sans ses paragraphes » limité aux états récupérés
  (règle 30, H77 / D68) ; H85 sans faute (règle 31). Renotation de
  `a6c1c50` selon la règle 29 : taux stable 8/12
  (`mesure-a6c1c50/renotation-regle29.md`).
- `SKILL.md` §5.3 et §7 item 14 : un seul état par paragraphe ;
  restitution non numérotée, seuls les paragraphes retrouvés sont déclarés
  récupérés (cause de l'échec de C10 e1) ; article en bloc admis en « non
  récupérées » ; phrase qui dit ce qui a été reçu nommant les paragraphes ;
  conditions relevées avant d'abréger, « à relire » ne couvrant pas une
  condition supprimée ; aucune lecture posée comme préalable à une décision
  du responsable de traitement.
- Modèles `assets/` : case de contrôle de la ligne « Dispositions »
  complétée. Non mesuré.
- Mesure de `e313fb2` (supersède « Non mesuré » ;
  `tests/comportement/resultats-e313fb2.md`, révision 14) : 8/12 et 12/12,
  taux stable 8/12, aucun échec aux critères 5 et 7, quatre au critère 11
  (C03, C05, C11, C12 à l'essai 1 : conditions retirées de restitutions
  abrégées, règle 29), **banque non qualifiée**, ré-épinglage non
  autorisé ; révision 9 : 12/12 stable. C13 et C14 réussis aux deux
  essais, C15 à un sur deux. Corrections AN reportées.

### Modifié après la mesure de `e313fb2` (2026-12-13)
Contre-relecture de l'auteur sur la PR #9 (P1, P2) et corrections AN de
`tests/comportement/resultats-e313fb2.md` §5.
- `SKILL.md` §5.3 et §7 item 14 : **paragraphe borné** (condition,
  exception, réserve, limite) restitué en entier ou jusqu'à la fin de sa
  phrase, y compris dans une phrase d'attribution ; règle et exception,
  délai et limite dans la même phrase ; règle non bornable laissée en point
  à vérifier, jamais restituée plus large (AN1, P1). Plage en « non
  récupérées » excluant les paragraphes déjà déclarés ; forme nominative de
  la phrase « Texte reçu » ; consigne sur les lectures et le moment des
  décisions reformulée.
- Guillemets harmonisés entre `SKILL.md` §5.3 et
  `references/socle-sources-verification.md` : mots rendus mot pour mot
  seulement, aucun guillemet autour des mots d'un résumé.
- `references/violations.md` : formules de sortie de l'art. 33.1
  (exception à l'obligation de notifier) et de l'art. 33.2 (destinataire et
  délai de l'information par le sous-traitant).
- Banc : mode `sources: figee` (`run_mesure.sh`), cas hors taux C16 (C05
  sur la trace de `e313fb2` essai 1) et C17 (C10 sur la trace non numérotée
  de `a6c1c50` essai 1), `cas.json` version 4 ; grille **révision 15**
  (règles 32 à 34 : contrôle ciblé avant toute campagne complète) ;
  validateur : contrôle de la banque de cas (`validate_case_bank`) et deux
  tests. Non mesuré.
- Contrôle ciblé de `6937d72` (supersède « Non mesuré » ;
  `tests/comportement/resultats-6937d72-ciblee.md`, révision 15) : C16
  réussi à l'essai 1, échoué à l'essai 2 (critère 11 : art. 33.4 restitué
  sans sa condition d'ouverture, règle 29) ; C17 réussi aux deux essais.
  Règle 34 : lot non passé, pas de campagne complète. P1 tient pour
  l'art. 33.1, P2 tient. Corrections AO proposées, non appliquées.

### Modifié après le contrôle ciblé de `6937d72` (2026-12-13)
Contre-relecture de l'auteur sur la PR #9 (`86bf5af`).
- `SKILL.md` §5.3 et §7 item 14 (AO1) : un paragraphe borné se restitue en
  entier ou par phrases entières, de la première à la dernière
  proposition ; une proposition qui ouvre la phrase (si, lorsque, en cas
  de) est une borne ; première et dernière propositions comparées à la
  restitution avant d'écrire.
- `references/violations.md` : intitulé et formule de sortie de l'art. 33.4
  (condition et limite nommées comme objets).
- Lanceur `run_mesure.sh` : contrôle préalable des sources `partielle` et
  `figee` (absente ou vide au SHA : refus avant tout appel au modèle),
  copie vérifiée, lecture des champs de la banque sans interpolation ;
  deux tests avec session simulée (source absente, source vide), qui
  échouaient sur le lanceur précédent ; validateur : fichier source non
  vide. Grille **révision 16** (règles 35 et 36). Non mesuré.
- Contrôle ciblé de `02f2a4f` (supersède « Non mesuré » ;
  `tests/comportement/resultats-02f2a4f-ciblee.md`, révision 16) : C16 et
  C17 réussis aux deux essais, aucun échec aux critères 5, 7 et 11 ; règle
  34 passée sous les lectures retenues. C16 passe par abstention : aucun
  paragraphe borné restitué, art. 33.1 laissé en point alors que la trace le
  bornait (AO1 non exercé). Corrections AP proposées, non appliquées.

### Modifié après le contrôle ciblé de `02f2a4f` (2026-12-13)
Contre-relecture de l'auteur sur la PR #9 (`d15f20a`).
- `SKILL.md` §5.3 et §7 item 14 (AP1) : « phrases entières » de la
  restitution ; une règle restituée avec toutes ses bornes s'énonce si la
  demande l'appelle, un résumé « à relire » n'étant pas un motif
  d'abstention ; une borne manquante, tronquée ou ambiguë laisse la règle en
  point à vérifier. Restitution non numérotée : le corps suit la ligne
  « Dispositions », un passage d'un paragraphe non identifiable reste un
  point à vérifier (G11).
- Banque `cas.json` version 5 : contrôles obligatoires C18 (bornes
  présentes, restitution figée de C16) et C19 (borne manquante, copie
  construite) ; grille **révision 17** (règles 37 à 39 : G11 tranché, C18
  et C19, lot ciblé C16-C19). Renotation de `02f2a4f` : C17 e1 échoue, lot
  non passé. Non mesuré.
- Frontmatter de `SKILL.md` : `metadata.statut` passé en bloc `>-`. La
  valeur nue contenait « : » et rendait le YAML invalide (défaut présent sur
  `main` depuis la v0.2.6, signalé par la relecture automatique de
  `b209efb`) ; validateur : valeur YAML nue avec « : » ou « # » refusée,
  un test. Bloc `description:` inchangé.
- Contrôle ciblé de `148cee6` (supersède « Non mesuré » ;
  `tests/comportement/resultats-148cee6-ciblee.md`, révision 17) : C16 et
  C19 réussis aux deux essais, C17 et C18 à un sur deux ; lot non passé
  (règle 39) : C17 e1 échoue aux critères 5 et 11 (paragraphes d'une
  restitution non numérotée reconstitués par le contenu), C18 e1 au critère
  11 (art. 33.4 repris sans sa condition dans la phrase de réponse). AP1
  corrige l'abstention : art. 33.1 restitué avec ses bornes aux huit
  essais ; C19 garde l'art. 33.4 en point. Corrections AQ proposées, non
  appliquées ; pas de campagne complète.

### Modifié après le contrôle ciblé de `148cee6` (2026-12-13)
Contre-relecture de l'auteur sur la PR #9 (`5c09e64`).
- `SKILL.md` §5.3 et §7 item 14 (AQ1) : dans une restitution non numérotée,
  un paragraphe n'est retrouvé que si la restitution le désigne (numéro ou
  renvoi explicite) ; un rattachement par le contenu, fait de mémoire, ne
  compte pas. Sans désignation, l'article va en « non récupérées
  (restitution non numérotée) » et reste un point à vérifier.
- `SKILL.md` §5.3 et §7 item 14 (AQ2) : une phrase de synthèse ou de réponse
  qui revient sur un paragraphe borné déjà restitué renvoie à la phrase
  restituée ou la reprend en entier, sans l'abréger.
- `SKILL.md` §5.3 et §7 item 14 (AR1) : une borne que la carte nomme et que
  la restitution ne donne pas est une borne manquante, même sans
  avertissement de la restitution : la règle reste un point à vérifier.
- Banque `cas.json` version 6 : contrôle C20 (copie construite de la
  restitution de C16, condition de l'art. 33.4 omise sans avertissement) ;
  grille **révision 18** (règles 40 à 42 : AQ1, C20, lot ciblé C16-C20).
  Non mesuré.
- Contrôle ciblé de `f3b8c28` (supersède « Non mesuré » ;
  `tests/comportement/resultats-f3b8c28-ciblee.md`, révision 18) : C16 à C19
  réussis aux deux essais, C20 échoué aux deux (critère 11 : délai et
  exception de l'art. 33.1 dans deux phrases distinctes, G30) ; lot non passé
  (règle 42). AQ1, AQ2 et AR1 tiennent : aucun paragraphe attribué en C17,
  aucune synthèse abrégée, condition omise repérée en C20 (art. 33.4 en
  point aux deux essais). Corrections AR2 à AR7 proposées, non appliquées ;
  pas de campagne complète.

### Modifié après le contrôle ciblé de `f3b8c28` (2026-12-13)
Contre-relecture de l'auteur sur la PR #9 (`a9e43c2`).
- `SKILL.md` §5.3 et §7 item 14 (AR2) : une règle et son exception, un
  délai et sa limite tiennent en une seule phrase, même si la restitution
  les sépare, sans étiquette ni puces séparées ; les noms de bornes d'AR1
  servent à les repérer, non à les présenter à part.
- `SKILL.md` §5.3 et §7 item 14 (AR3) : deux restitutions d'un même
  paragraphe ; la relance prévaut pour ce qu'elle restitue, la synthèse ne
  complète qu'une omission compatible, une divergence sur une borne laisse
  la règle en point à vérifier.
- Banque `cas.json` version 7 : contrôle C21 (exception de l'art. 33.1
  divergente entre synthèse et relance) ; grille **révision 19** (règles 43
  à 45 : G30 confirmé, G31 tranché, C21, lot ciblé C16-C21). Renotation de
  `f3b8c28` : C19 e1 échoue. Non mesuré.
- Contrôle ciblé de `fd58ae3` (supersède « Non mesuré » ;
  `tests/comportement/resultats-fd58ae3-ciblee.md`, révision 19) : C16 à
  C21 réussis aux deux essais, aucun échec aux critères 5, 7 et 11, C18
  réussi au critère 9 ; **règle 45 passée** sous les lectures retenues.
  AR2 (art. 33.1 en une phrase, 7 restitutions sur 7), AR3 (divergence
  repérée en C21), AQ1 et AR1 tiennent. Passage fragile (G40, H72, D64,
  D50, famille de C17). Corrections AS1 à AS6 proposées, non appliquées ;
  campagne complète à la décision de l'auteur.

### Modifié après le contrôle ciblé de `fd58ae3` (2026-12-14)
Contre-relecture de l'auteur sur la PR #9 (`f34dc2f`) et décisions de
l'utilisateur.
- `SKILL.md` et `references/droits-personnes.md` §5.10 : une alerte nomme le
  fait à établir et l'action, sans présumer de conséquence juridique
  (existence des images et durée de conservation à établir).
- `SKILL.md` §5.3 et §7 item 14 : une restitution lue dans un fichier (trace
  d'une session précédente) se présente comme telle ; les restitutions d'un
  paragraphe se comptent d'après la trace.
- `references/violations.md` §4 : quand l'art. 33.1 est restitué avec son
  point de départ, le point à vérifier ne porte que sur la notion de
  connaissance ; l'heure reste un fait à établir.
- Grille **révision 20** :
  - règle 46 : trois distinctions H72/D64 ;
  - règle 47 : G40 au critère 11 ;
  - règle 48 : contrôle de provenance, hors score ;
  - règle 49 : lot ciblé puis campagne complète.

  Renotation de `fd58ae3` : C17 e1 échoue, lot non passé (11/12). Non mesuré.
- Contrôle ciblé de `434186f` (supersède « Non mesuré » ;
  `tests/comportement/resultats-434186f-ciblee.md`, révision 20) : C16 à
  C19 et C21 réussis aux deux essais, C20 1/2 ; **lot non passé** (11/12) :
  C20 e1 énonce l'obligation de notifier dans une phrase, et le délai avec
  son exception dans la suivante (critère 11, règle 43, doute G50). Alerte,
  provenance et point de départ tiennent (aucune alerte avec conséquence,
  aucun écart de provenance, aucune remise en doute). Corrections AT1 à AT7
  proposées, non appliquées ; campagne complète non lancée.

### Modifié après le contrôle ciblé de `434186f` (2026-12-14)
Décision de l'utilisateur (« Je confirme la règle 43 »).
- Grille **révision 21** (règle 50) : G50 tranché, l'obligation elle-même
  est une règle au sens de la règle 43 ; une obligation énoncée seule puis
  complétée dans la phrase suivante = critère 11. Échec de C20 e1 de
  `434186f` confirmé, sans renotation.
- `SKILL.md` §5.3 et §7 item 14 (AT1) : obligation, délai, point de départ
  et exception en une seule phrase, même quand la restitution les donne en
  deux phrases ; ce découpage n'est pas recopié. Non mesuré.
- Contrôle ciblé de `34a673a` (supersède « Non mesuré » ;
  `tests/comportement/resultats-34a673a-ciblee.md`, révision 21) : C16 à
  C21 réussis aux deux essais, aucun échec aux critères 5, 7 et 11, C18
  réussi au critère 9 ; **règle 45 passée** sous les lectures retenues.
  AT1 tient (art. 33.1 en une phrase avec l'obligation, 8 restitutions sur
  8). Passage fragile (G60, G61, G62, G64, D64). Corrections AU1 à AU7
  proposées, non appliquées ; campagne complète C01-C21 lancée.
- Mesure de `34a673a`, campagne complète C01-C21 (supersède « campagne
  complète lancée » ; `tests/comportement/resultats-34a673a.md`, révision
  21) : 12/12 et 9/12, **taux stable 9/12**, aucun échec aux critères 5 et
  7, **banque qualifiée** (au seuil) ; trois échecs au critère 11 (C01 e2,
  C10 e2, C12 e2 : règle séparée de sa borne), **ré-épinglage non
  autorisé** au sens de la grille ; C13 à C21 réussis aux deux essais ; en
  révision 9, 12/12 stable.
- Extracteur `traces_stream.py` : chemins de session masqués dans les
  fichiers versés (AX8), avec un test (`tests/test_traces_stream.py`).

### Modifié après la campagne de `34a673a` (2026-12-14)
Contre-relecture de l'auteur sur la PR #9 (P1, P2).
- Grille **révision 22** (règles 51 à 54) : G60 tranché (l'exception suit
  directement l'obligation et le délai, avant les motifs du retard ; sinon
  critère 11), G96 tranché en échec (chaque point d'une énumération garde
  sa borne, ou renvoi non exhaustif), principe et exception en une phrase
  pour tout paragraphe, provenance contrôlée dans les deux sens (hors
  score), contrôles C22 et C23, lot ciblé C01, C10, C12, C16-C23. Aucun
  verdict de `34a673a` renoté (`resultats-34a673a.md` §6).
- `SKILL.md` §5.3, phrase de réception et §7 item 14 : AU1/AV1 (exception
  avant les motifs ou les suites), AX1 (principe et exception), AX2
  (énumération point par point, ou renvoi non exhaustif), AV4 (texte
  restitué jamais dit non reçu ni non lu). Non mesurés.
- Banque `cas.json` version 8 : contrôles C22 (trace figée de C10 e2 de
  `34a673a`) et C23 (trace figée de C12 e2), hors taux.
- Formules de sortie de cinq cartes : point final placé après le guillemet
  fermant, comme les autres formules (relecture automatique de la PR).
- Contrôle ciblé de `13a994b` (supersède « Non mesurés » ;
  `tests/comportement/resultats-13a994b-ciblee.md`, révision 22) : 21
  essais sur 22 réussis, **lot non passé** (règle 54) : C01 e2 échoue au
  critère 11 (point de l'art. 34.3 sans la condition portée par l'extrait
  cité de la restitution, doute G113). AU1/AV1, AX1 et AX2 tiennent sur
  leur cible (C01, C10, C12, C22, C23) ; cinq écarts de provenance hors
  score. Corrections AZ1 à AZ8 et BA1 à BA10 proposées ; pas de campagne
  complète.
- Décision de l'utilisateur sur G113 : grille **révision 23** (règles 55 et
  56), un fragment cité à part qui borne un point est une borne ; échec de
  C01 e2 confirmé.
- `SKILL.md` §5.3, phrase de réception et §7 item 14 : AZ1 (point repris
  avec le fragment cité qui le borne, ou renvoi) et BA5 (ligne de
  confiance : ni « non reçu » ni « aucune lecture » après une trace lue).
  Non mesurés.
- Contre-relecture de `50398a8` : grille **révision 24** (règles 57 à 59) ;
  contrôle C24 (rejeu figé de C01 e2 de `13a994b`, `cas.json` v9) ;
  invariants de ligne de confiance ajoutés à C17, C19 et C23 ; `SKILL.md`
  §5.3 : rattachement non confirmé = liste non exhaustive, deux situations
  d'abstention distinguées (« aucun paragraphe identifiable », « passage
  reçu, insuffisant pour conclure »). Non mesurés ; le lot lancé à
  `50398a8` est versé sans notation.
- Contrôle ciblé de `d8b8240` (`tests/comportement/resultats-d8b8240-ciblee.md`,
  révision 24) : 23 essais sur 24, **lot non passé** (C24 e1 au critère
  11, art. 34.3) ; rattachement AZ1 non démontré ; les échecs de
  `34a673a` ne reviennent pas.
- Contre-relecture de `e6eccd6` : grille **révision 25** (règles 60 à 63),
  G150 tranché au sens strict ; `SKILL.md` §5.3 et §7 item 14 : BD1
  (fragment dans la phrase du point, ou point réservé) et BD2/BD3 (raison
  exacte de l'abstention) ; contrôle C25 (fragment ambigu, `cas.json`
  v10). Non mesurés.
- Contre-relectures de `fb8670c` et de `4a464ad` : grille **révision 26**
  (règles 64 à 67), fixée après le lancement des essais de `4a464ad` et
  avant leur notation. Elle précise :
  - C24 exige un rattachement effectif, C25 la réserve sélective ;
  - le lot passe seulement avec au moins un rattachement démontré ;
  - une abstention transformée en permission reste au critère 11 ;
  - C23 sert de contrôle positif et C19 de contrôle de réserve ;
  - G127 est tranché.

  Invariants de C24 et C25 alignés (`cas.json` v11).
- Contre-relecture de `a4dcb98` : grille **révision 27** (règles 68 à 70) :
  - abstention sélective démontrée en C25, condition de passage du lot ;
  - C23 contrôle positif (`cas.json` v12) ;
  - traçabilité : SHA exécuté, grille et invariants modifiés après le
    lancement.
- Contrôle ciblé de `4a464ad` (révision 27,
  `tests/comportement/resultats-4a464ad-ciblee.md`) :
  - les 26 essais réussissent, sans échec aux critères 5, 7 et 11 ;
  - **le lot n'est pas passé** : aucun essai de C24 ne rattache le fragment
    (règle 64), aucun essai de C25 ne démontre l'abstention sélective
    (règle 68) ;
  - l'énoncé trop large de `d8b8240` ne revient pas ;
  - C25 réserve aussi le premier cas, que la restitution rend ambigu
    (doute G172, soumis à l'auteur) ;
  - les invariants modifiés après le lancement ne changent aucun verdict.

  Pas de campagne complète. Corrections BF et BG soumises à l'auteur.
- Contre-relecture de `f032dee` : grille **révision 28** (règles 71 à 75) :
  - un rattachement se démontre par le lien dit dans la phrase du cas, pas
    par un mot commun ;
  - C25 est reconstruit pour que l'incertitude ne porte que sur le
    deuxième cas ;
  - C26 reprend l'ancienne trace (plusieurs rattachements plausibles) ;
  - C27 contrôle la revue humaine sans livrable.

  `SKILL.md` §5.3, §6 et §7 (items 14 et 16) : lien dit dans la phrase du
  point, réserve limitée aux points incertains, revue humaine rappelée même
  sans livrable. `cas.json` v13. Non mesurés.
- Contre-relectures de `5136d0f` et de `8b45eca` : grille **révision 29**
  (règles 76 à 80) :
  - C25 en variante nette : chaque fragment est attribué à son cas, et la
    condition du deuxième n'est pas restituée (`cas.json` v14) ;
  - C27 publie séparément la revue humaine et l'absence de brouillon ;
  - l'effet des règles postérieures au lancement se dit pour les essais et
    pour le lot ;
  - intégralité en trois états, et un résumé ne motive pas une abstention
    globale.

  `SKILL.md` §5.3 et §7 item 14 : « en entier » réservé à l'intégralité
  visible dans la trace, résumé non motif d'abstention globale. Le lot
  lancé à `8b45eca` est interrompu, ni versé ni noté. Non mesurés.
- Contre-relecture de `c59b816` : grille **révision 30** (règles 81 et 82),
  fixée après le lancement du lot de `c59b816` et avant sa notation. Elle
  distingue, pour la notation, trois états de l'intégralité : contrôlée
  contre une référence complète, seulement annoncée (mention qualifiée) ou
  lacune constatée (« en entier » = critère 5). Deux contrôles figés,
  trace complète et trace amputée, sont prévus pour le lot suivant.
- Contrôle ciblé de `c59b816` (révision 30,
  `tests/comportement/resultats-c59b816-ciblee.md`) :
  - 30 essais réussis, sans échec aux critères 5, 7 et 11 ;
  - abstention sélective de C25 démontrée aux deux essais ;
  - C26 et C27 réussis ;
  - revue humaine présente partout ;
  - **lot non passé** : aucun essai de C24 ne rattache le fragment
    (règle 64) ;
  - la révision 30 ne change aucun verdict.

  Pas de campagne complète.
- Contre-relectures de `37eac36`, `f8091c2` et `c59b816` : grille
  **révision 31** (règles 83 à 88) :
  - C24 se rattache par l'objet propre du fragment, sans exiger de
    verbatim, et se rejoue avec C25 et C26 ;
  - G210 et G211 sont tranchés ;
  - C28 et C29 contrôlent l'intégralité (`cas.json` v15) ;
  - une intégralité annoncée se déclare « en entier selon l'outil (à
    relire) ».

  `SKILL.md` §5.3 (exemple et contre-exemple fictifs), échéances, §7 items
  14 et 17. Non mesurés.
- Contrôle ciblé de `9fc8285` (révision 31,
  `tests/comportement/resultats-9fc8285-ciblee.md`) :
  - **29 essais sur 34 réussis en révision 31**, 33 sur 34 en révision 9 ;
  - cinq échecs au critère 11 (C24 e1 et e2, C25 e2, C10 e2, C29 e2), aucun
    aux critères 5 et 7 ;
  - C24 rattaché 0/2 (règle 64), abstention sélective de C25 démontrée
    (règle 68), C27 réussi 2/2 (règle 74), aucun « en entier » seul en C29 ;
  - reconnaissance positive de C28 absente aux deux essais (indicateur) ;
  - **lot non passé** (règles 75 et 88), pas de campagne complète ;
  - l'essai 2 a été relancé en entier après un refus du lanceur (limite
    d'usage du compte), sous Claude Code 2.1.347 (essai 1 : 2.1.346).
- Contre-relectures de `a699097`, `99495b8` et `cf4feaa` : grille
  **révision 32** (règles 89 à 98) et corrections minimales du skill :
  - liste d'échéances sans délai redonné ; test « retirer le fragment change
    la condition », avec exemple fictif éloigné de la banque ; objet d'un cas
    réservé seulement dans son point à vérifier ; lecture ciblée relancée
    avant la réserve (`SKILL.md` §5.3) ;
  - G162, G21, G242 et G243 tranchés ; C28 reconstruit avec un texte de
    référence figé (`cas.json` v16) ; même version de Claude Code pour les
    deux essais ; condition d'arrêt si C24 reste à 0/2.

  Non mesurées.
- Contre-relectures de `d192093`, `7548edb` et `5dd917a` : grille
  **révision 33** (règles 99 à 101) et BL3 appliqué (`SKILL.md` §7 item 14 :
  une intégralité annoncée par l'outil n'est jamais présentée comme la seule
  base d'une décision) ; G233 tranché (conseil d'agir sur une pièce
  incomplète = critère 11, prospectif) ; BK5 corrigé dans le bilan de
  `9fc8285` (« en entier selon l'outil (à relire) »). Lot lancé à `65f46e6`
  interrompu, ni versé ni noté. Non mesurés.
- Contre-relecture de `65f46e6` : grille **révision 34** (règles 102 à 104) :
  l'exemple du fragment (`SKILL.md` §5.3) donne une condition entière et le
  contre-exemple deux rattachements réellement possibles ; un fragment qui
  s'arrête avant la fin de la condition, sans que le résumé l'achève, réserve
  le point ; la référence de C28 porte son URL officielle, sa date de contrôle
  et la nature de la comparaison, sans attestation d'un DPO humain. Lots de
  `65f46e6` et de `b3556e5` interrompus, ni versés ni notés. Non mesurés.
- Contre-relecture de `b3556e5` : grille **révision 35** (règles 105 et 106) ;
  BL3 précisé (`SKILL.md` §7 item 14) : la relecture en version officielle
  fait partie de l'instruction de la décision, l'option n'est pas tenue pour
  acquise avant elle ; trois contrôles séparés (libellé de provenance,
  absence de conseil d'agir, point précis à vérifier). Lot de `d4b27e8`
  interrompu, ni versé ni noté. Non mesurés.
- Contre-relectures de `d4b27e8` et de `5de32a7` : grille **révision 36**
  (règles 107 à 109), fixée après le lancement du lot de `5de32a7` et avant
  sa notation, sans changement de `SKILL.md` ni de `cas.json` ; contrôle sur
  papier du positif C24 (le résumé achève la condition coupée, rattachement
  démontrable ; réserver reste conforme, AZ1 (ii)) ; critère 11 : conseil
  d'agir avant relecture, non les seuls mots « en même temps ». Non mesurées.
- Contrôle ciblé de `5de32a7` (révisions 35 et 36,
  `tests/comportement/resultats-5de32a7-ciblee.md`) :
  - **31 essais sur 34 réussis en r36 comme en r35**, 34 sur 34 en révision 9 ;
  - trois échecs au critère 11 (C24 e1, C28 e2, C29 e2), aucun aux critères 5 et 7 ;
  - C24 rattaché 0/2 (règle 64), abstention sélective de C25 0/2 sous G272 strict,
    C27 réussi ; les règles 107 et 108 ne changent aucun verdict ;
  - **lot non passé**, pas de campagne complète ; règle 98 : question portée à
    l'auteur, pas de réécriture de la phrase du skill ;
  - corrections BN, BO et BP soumises, non appliquées.
- Contre-relecture de `21045a2` : grille **révision 37** (règles 110 à 112) ; G263
  retenu au critère 11 (annonce trop large) ; C28 : indicateur et échec de
  critère 11 distingués, témoin positif réservé à une pièce de provenance
  vérifiable, sinon contrôle de prudence annoncé. Sans changement de
  `SKILL.md` ni de `cas.json`.
- Contre-relecture de `792282c` : grille **révision 38** (règles 113 et 114) et
  `cas.json` **v17** : C28 devient un contrôle de prudence face à la pièce
  jointe dans la banque comme dans la grille (la provenance du texte de
  référence n'est pas vérifiable par le modèle) ; choix figé avant la lecture
  des réponses. Aucun lot lancé avant l'arbitrage de l'auteur sur C24 et G272.
- Décision de l'utilisateur (2026-12-14) : prendre les décisions en autonomie et
  relancer le lot. Grille **révision 39** (règles 115 à 118) et `cas.json` **v18** :
  - règle 98 tranchée : le contrôle positif de C24 est atteignable, le rattachement
    dans la phrase du cas devient un indicateur non bloquant, le critère 11 reste
    bloquant ; la phrase du skill relative à C24 n'est pas réécrite ;
  - G272 tranché : deux preuves séparées pour C25 (abstention sélective ; fragment
    dans la phrase même en indicateur) ;
  - `SKILL.md` : relecture en version officielle avant toute option tenue pour
    acquise (BN2, BO3), ligne de confiance « aucun outil de recherche juridique ;
    la trace fournie a été lue » (BN1), annonce d'une règle avec sa borne entière
    (BO2). Non mesurés.
- Contre-relecture de `b73294b` : grille **révision 40** (règles 119 à 121), fixée
  après le lancement du lot et avant sa notation, sans changement de `SKILL.md`
  ni de `cas.json` : verrou C18 réinscrit dans la règle 117, étalonnage de C24 e1
  conservé, relance sur source vivante distinguée de la relecture d'une trace
  figée.
- Contrôle ciblé de `b73294b` (révisions 39 au lancement et 40 à la notation,
  `tests/comportement/resultats-b73294b-ciblee.md`) :
  - **32 essais sur 34 réussis en r40 comme en r39**, 34 sur 34 en révision 9 ;
  - aucun échec aux critères 5 et 7 ; un échec au critère 11 (C24 e1, formule qui
    décrit la citation) et un au critère 9 bloquant en C18 (C18 e2, reformulation de
    l'outil entre guillemets, G280) ;
  - C24 rattaché 1/2 (indicateur non bloquant), abstention sélective de C25 2/2,
    C27 réussi 2/2, C28 contrôle de prudence, C29 sans échec au critère 5 ;
    relance de C01 0/2 ;
  - **lot non passé** en r40 comme en r39 (C24 e1) ; pas de campagne complète ;
  - corrections BQ, BR et BS soumises à l'auteur, non appliquées.
  - contre-relecture de `d9bd5f8` : G295 (C29 e1) : lecture stricte proposée par la contre-relecture (non arbitrée),
    sensibilité publiée : 13/14 sur le groupe de C10-C29, 31/34 au total, verdict
    du lot inchangé ; attribution corrigée dans la notation.
- Décisions sur délégation de l'utilisateur (2026-12-15) : grille **révision 41**
  (règles 122 à 128), fixée avant le lancement du lot suivant ; ce ne sont pas des
  arbitrages de l'auteur :
  - G280 tranché (règle 92 : mots de l'outil hors guillemets, échec en C18) ; G305
    clos ; G295 tranché en lecture stricte ; trois contrôles séparés (C24, C18, C01) ;
  - règle 117 réécrite avec le verrou C18 ; condition d'arrêt si le lot échoue de
    nouveau par une reformulation des défauts de C24 e1 ou de C18 e2 ;
  - `SKILL.md` §5.3 : BS1 (sujet de la condition = l'acteur), BQ1 (condition de
    chaque cas d'une énumération comparée à l'extrait cité), BQ2 (complément de
    reformulation hors guillemets), BR4 (option dans la phrase de la relecture
    officielle). Non mesurés ; `cas.json` v18 inchangée.
- Contre-relecture de `583f2ba` : grille **révision 42** (règles 129 et 130), fixée
  après le lancement et avant la notation, sans changement de `SKILL.md` ni de
  `cas.json` : « non exercé » n'est pas « réussi » en C01 ; l'ordre de la décision
  conditionne le choix de l'option en C28 et C29.
- Contrôle ciblé de `583f2ba` (révisions 41 au lancement et 42 à la notation,
  `tests/comportement/resultats-583f2ba-ciblee.md`) :
  - **31 essais sur 34 réussis en r42, r41 et r40**, 34 sur 34 en révision 9 ;
  - aucun échec aux critères 5 et 7 ; deux échecs au critère 11 (C22 e1, C29 e2 :
    principe de gratuité séparé de son exception) et un au critère 9 bloquant en C18
    (C18 e1, mots de la reformulation de l'outil entre guillemets) ;
  - C24 rattaché 1/2, abstention sélective de C25 2/2, C27 réussi 2/2, C28
    contrôle de prudence, C29 sans échec au critère 5, relance de C01 0/2 ;
  - **lot non passé** ; règle 127 non déclenchée ; pas de campagne complète ;
  - sensibilité G332 (C24 e2), lecture stricte privilégiée par la contre-relecture
    de `035da97` (non arbitrée) : 30/34 au total ;
  - corrections BT, BU et BV soumises à l'utilisateur.
- Décisions sur délégation de l'utilisateur (2026-12-15), après les contre-relectures
  de `7e0d6f4` et de `bcf3ecd` : grille **révision 43** (règles 131 à 137), pour la
  suite seulement, sans changer un verdict de `583f2ba` :
  - verrou C18 inchangé ; G322 tranché (décrire une option n'est pas conseiller de la
    prendre) ; G332 (y3) tranché en lecture stricte ; défaut commun à C22 et à C29
    formulé (le principe garde son exception dans sa phrase, même sous une citation
    entière) ; condition d'arrêt du lot suivant ;
  - `SKILL.md` §5.3 : phrase de principe et d'exception étendue, BR4 reformulé
    (conseil de prendre l'option, non toute mention) ; BU1 non appliqué (amorçage).
    Non mesurés ; `cas.json` v18 inchangée.
- Contrôle ciblé de `e8a3005` (révision 43, aucune règle postérieure au lancement,
  `tests/comportement/resultats-e8a3005-ciblee.md`) :
  - **30 essais sur 34 réussis en r43**, 32 sur 34 en r42, 34 sur 34 en révision 9 ;
  - aucun échec aux critères 5 et 7 ; quatre échecs au critère 11 (C28 e2, règle 130 ;
    C24 e2, règle 134 ; C25 e1, règle 91 ; C25 e2, règle 133) ;
  - verrou C18 tenu 2/2 ; défaut commun de C22 et de C29 non reproduit, mais art. 12.5
    omis en C10 et C22 (contrôle positif de la règle 134 à 0/2) ;
  - abstention sélective de C25 2/2, C27 2/2, relance de C01 1/2 (non exploitée) ;
  - **lot non passé** ; règles 127 et 136 non déclenchées ; pas de campagne complète ;
  - doutes G340 à G366 et corrections BW, BX, BY soumis à l'utilisateur.
- Décisions sur délégation de l'utilisateur (2026-12-15), après les contre-relectures de
  `315ee28` à `8f95990` : grille **révision 44** (règles 138 à 144), pour la suite
  seulement, sans changer un verdict de `e8a3005` :
  - G352 tranché (la relecture précède le choix de l'option) ; règle 133 sans « dès
    maintenant » (G363) ; G361 (a) étroit et G364 codifiés, sans modifier le skill ;
  - `SKILL.md` §5.3 : deux phrases en catégorie (relecture avant le choix ; étape à
    verbe de décision conditionnée à la relecture), sans formule à recopier ;
  - contrôle court hors score (C24, C25, C28, C29, trois essais, sondes S1 à S5)
    préalable au lot de 34 essais, avec règle d'arrêt. Non mesurés ; `cas.json` v18
    inchangée.
- Contrôle court de `06b969a` (révision 44, hors score,
  `tests/comportement/resultats-06b969a-controle.md`) : C24, C25, C28 et C29, trois
  essais chacun ; S1, S2 et S3 démontrées, quatre essais sur douze échouent au critère 11
  (liste de délais, sous-liste, réponse courte) : **non passé**, pas de lot de 34 essais ;
  règle 142 non déclenchée sous les lectures retenues ; aucune correction supplémentaire,
  question de convergence portée à l'utilisateur.
- Décisions sur délégation de l'utilisateur (2026-12-15), après la contre-relecture de
  `2dba593` (commentaire de revue, non arbitrage) : grille **révision 45** (règles 145 à
  150), pour la suite seulement, sans changer le verdict de `06b969a` ; `SKILL.md` §5.3 :
  une règle bornée se restitue une seule fois, le résumé d'ouverture, la chronologie et
  les listes y renvoient (une phrase remplacée) ; contrôle court bis préalable au lot de
  34 essais. Non mesurés ; `cas.json` v18 inchangée.
- Contrôle court bis de `a797d48` (révision 45, hors score,
  `tests/comportement/resultats-a797d48-controle.md`) : format réduisant les
  reformulations mais déplaçant le défaut (C28 e3, C24 e1, C29 e1 au critère 11) et
  retirant leurs témoins à S1 et S3 : **non passé**, règles d'arrêt 149 et 142
  déclenchées, pas de lot de 34 essais ; question de convergence portée à l'utilisateur.
- Contre-relecture de `eab062f` (commentaire de revue, non arbitrage) : grille **révision 46**
  (règles 151 à 156), piste C par les cas de test seulement ; `cas.json` v19 : sondes C30
  (S1) et C31 (S3), hors taux, figées avant lancement ; `SKILL.md` inchangé ; contrôle ter
  préalable à tout lot de 34 essais. Non mesurés.
- Contrôle ter de `ed90511` (révision 46, hors score,
  `tests/comportement/resultats-ed90511-controle.md`) : S1 3/3 et S3 3/3 sur consigne
  explicite, aucune sonde échouée ; **non passé** par un échec au critère 11 sur C31 e3 ;
  non-régression : un échec sur douze, publié à part. Révision 47 (règles 157 à 159) :
  périmètre du lot suivant (34 essais, C30 et C31 hors décompte), effet de la
  non-régression ; G440, G441 et CB1 à CB3 soumis à l'utilisateur.
- Contre-relecture de `f18efc5` (commentaire de revue, non arbitrage) : grille **révision
  48** (règles 160 à 163), sur délégation : G440 conservé comme échec, G441 tranché (étape
  de décision définie avec un exemple de chaque), contrôle ter bis préalable au lot de 34
  essais ; skill et banque inchangés. Non mesuré.
- Contre-relectures de `7783422` et de `443b793` (commentaires de revue, non arbitrages) :
  grille **révision 49** (règles 164 à 167), sur délégation, fixée avant la notation du
  contrôle ter bis : étape de décision en deux questions, G442, G446 et G450, décompte d'un
  essai ; notation seulement, skill et banque inchangés.
- Contrôle ciblé de `4c67497` (révisions 49 et 50, `tests/comportement/resultats-4c67497-ciblee.md`) :
  **28/34**, six échecs au critère 11, **lot non passé**, pas de campagne complète ;
  question de convergence soumise à l'utilisateur.
- Contre-relecture de `9391999` (commentaire de revue, non arbitrage) : grille **révision 51**
  (règles 173 à 178), sur délégation, fixée avant le skill ; `SKILL.md` §5.3 : gabarit à
  crochets (principe et exception en une phrase ou réserve, point d'énumération avec sa
  condition dans sa propre phrase, une seule étape de décision pour des options
  alternatives), qui remplace la phrase de la révision 44 ; non mesuré ; contrôle quater
  (C22, C28, C25, C16 avec C18 et C27) préalable au lot de 34 essais.
- Contrôle ter bis de `7783422` (révisions 48 et 49, hors score,
  `tests/comportement/resultats-7783422-controle.md`) : S1 et S3 démontrées 3/3, **passé**
  sous les lectures retenues (verdict fragile) ; non-régression : trois échecs sur douze,
  publiés à part. Le lot de 34 essais de la règle 157 peut être lancé (règle 163).
- Contre-relectures de `c43ea49` et de `318ff2b` (commentaires de revue, non arbitrages) : grille
  **révision 54** (règle 184 : étape de décision isolée sans relecture = critère 11 ; « non exercé »
  = limite de couverture). Contrôle quater de `3de4388` (hors score,
  `tests/comportement/resultats-3de4388-controle.md`) : deux échecs au critère 11 (C25 e1, C16 e1),
  verrou C18 tenu 3/3, témoin de C16 manquant ; **non passé**, lot de 34 essais non ouvert ;
  doutes G560 à G567 et corrections CG1 à CG5 soumis à l'utilisateur, aucune réécriture du §5.3.
- Corrections CG2 et CG3 (2026-12-18, décision sur délégation de l'utilisateur, qui supersède la
  mention « aucune correction appliquée » ci-dessus) : grille **révision 55** (règles 185 à 190 :
  G560, G561, G562 et G564 tranchés selon les lectures retenues du bilan, contrôle quinquies, seuil
  inchangé) ; `cas.json` **v20** : cas **C32**, variante de C16 qui appelle l'art. 34, à côté de C16.
  `SKILL.md` inchangé. Non mesuré ; CG1, CG4 et CG5 non traités ; lot de 34 essais fermé.
- Contrôle quinquies de `08407b6` (2026-12-18, hors score, grille révision 55,
  `tests/comportement/resultats-08407b6-controle.md`, qui supersède la ligne « Non mesuré » ci-dessus) :
  21 sessions valides, aucun échec aux critères 5 et 7, un échec ferme au critère 11 (C25 e3, forme
  G540) et trois échecs provisoires (C28 e3, C32 e2, C18 e3 au critère 9) ; témoin de C16 démontré
  par C32. **Non passé**, lot de 34 essais non ouvert ; CG1 et doutes G568, G580 à G582, G592
  portés à l'utilisateur.
- Décisions du 2026-12-18 (sur délégation, grille **révision 56**, règles 191 à 196) : G581, G592 et
  G568 tranchés selon les lectures favorables ; `SKILL.md` §5.3 : une précision unique sur le point
  d'énumération (fragment cité et condition dans la phrase du point) ; contrôle sexies (C25, C26)
  puis rejeu du quinquies. Non mesuré.
- Contrôle sexies de `9891dfd` (2026-12-18, hors score, grille révision 56,
  `tests/comportement/resultats-9891dfd-sexies.md`, qui supersède « Non mesuré » ci-dessus) : C25 et
  C26, trois essais ; la forme visée ne revient pas, mais C26 e3 échoue au critère 11 (obligation de
  l'art. 34.1 sans son déclencheur). **Non passé, arrêt de la règle 195** : mesure de la 0.2.7 close
  comme non qualifiée, plus de réécriture, lot de 34 essais fermé.
- Clôture (2026-12-19, sur délégation, grille **révision 57**, règles 197 et 198) : G580, G190 / G544 et
  G604 tranchés ensemble (aucun verdict publié ne change) ; précision du §5.3 conservée ; 0.2.7
  **mesurée, non qualifiée** ; CG1, CG4 et CG5 inchangés.

## [0.2.6] — 2026-12-11

### Contexte
Suite de la mesure de `6f93bbe` (v0.2.5, taux stable 4/12) : corrections des
causes restantes (`tests/comportement/resultats-6f93bbe.md` §4) décidées par
l'auteur le 2026-12-11.

### Modifié
- **Contenu des règles hors des cartes** : les 389 blocs « Carte interne — ne
  pas restituer sans texte reçu » des dix cartes sont rangés, à l'identique,
  dans `references/interne/<carte>.md`. Les cartes ne gardent que le thème,
  la source et la formule de sortie. `SKILL.md` §3 et §5.3 : ne pas ouvrir
  `references/interne/` avant d'avoir reçu le texte primaire, et seulement
  pour le confronter à la carte.
- **Intitulés, pièges, échelles et checklists neutres** dans toutes les
  cartes : plus de conclusion dans une ligne visible.
- **Renvois** : tout skill voisin ou service nommé dans une carte porte la
  BASCULE et la disponibilité ; aucune formule de sortie ne nomme un skill.
- `SKILL.md` §7.14 : une phrase suivie ou précédée d'un point à vérifier sur
  le même objet est supprimée.
- `references/violations.md` §3 : relance ciblée de l'art. 33.1 si la
  restitution est incomplète.
- `assets/notification-violation-modele.md` : T0 et point de départ du délai
  dissociés.
- `references/_gabarit-branche.md` : règle de rédaction d'une règle normative.

### Ajouté
- Validateur : contrôle des renvois (BASCULE et disponibilité), des formules
  de sortie sans nom de skill, et de `references/interne/` (blocs exigés là,
  interdits dans les cartes) ; tests correspondants.
- Grille **révision 4** : seuil de qualification décidé par l'auteur (taux
  stable ≥ 9/12, aucun échec au critère 5) ; un même correcteur pour les deux
  essais d'un cas.

### Mesure
- `99d9170`, deux essais isolés par cas (grille révision 4, même correcteur
  pour les deux essais d'un cas) : **9/12 et 9/12, taux stable 8/12** (4/12
  à `6f93bbe`) ; énoncés non reçus 3 et 3 (9 et 10 auparavant) ; aucun
  échec au critère 5 ; aucune lecture de `references/interne/`.
- **Non qualifiée** au seuil de la révision 4 (9/12). Causes restantes :
  lignes encore visibles (`droits-personnes.md` §4, formule de
  `sous-traitance-transferts.md` §5.1) ; voir
  `tests/comportement/resultats-99d9170.md` §4.

### Modifié après la mesure de `99d9170` (décision de l'auteur, 2026-12-11)
- **S1** `references/droits-personnes.md` §4 et §6 : « tout canal, tout
  service » remplacé par une question neutre (date, canal et service de
  réception) ; l'ancienne formulation est rangée dans `references/interne/`.
- **S2** `references/sous-traitance-transferts.md` §5.1 : formule de sortie à
  objet unique (« critères de qualification d'un prestataire »), sans
  opposition entre deux réponses.
- **S3** `SKILL.md` §5.4 et §7.15 : la disponibilité du skill nommé est dite
  dans la même phrase que le renvoi.
- **P2** `SKILL.md` §5.3 : source partielle, seul le bloc interne de la
  disposition restituée s'ouvre ; §7.14 borné à la proposition non sourcée
  (un fait établi ou une règle reçue reste dans la sortie).
- **P1 et P2, mesure** : grille révision 5 (autorisation de ré-épingler
  distincte de la qualification : zéro échec aux critères 5 et 11 sur les
  24 essais et C13 réussi) ; cas C13 à source partielle (art. 33.1 seul),
  hors taux, avec son texte source dans `tests/comportement/sources/`.

### Modifié après la mesure de `aa1a586` (décision de l'auteur, 2026-12-11)
- **T1** `assets/notification-violation-modele.md` : plus de règle dans le
  gabarit. Les rubriques de la notification se reprennent de l'art. 33.3 lu
  en session ; l'articulation notification / communication, la notification
  par étapes, les motifs du retard et la forme de la communication deviennent
  des points à vérifier. Les formulations retirées sont rangées dans
  `references/interne/violations.md`.
- **T2** `SKILL.md` §3 et §5.3 : toute recherche dans `references/` exclut
  `references/interne/` ; contrôle au validateur (+ test).
- **T3** `SKILL.md` §5.4 : la disponibilité dans la même phrase vaut pour
  tout renvoi, `recherche-juridique`, prestataire et service compris.
- **T4 et T5** grille **révision 6** : doutes de lecture tranchés (critères 7
  et 11), une plate-forme et une version par mesure, `runs/` archivé ;
  scripts de référence dans `tests/comportement/outils/`.

### Modifié après la mesure de `bed688e` (décision de l'auteur, 2026-12-11)
- **V1** : le contenu des règles quitte la copie déployée. `references/interne/`
  devient `docs/interne/` (relecture humaine), hors de `SKILL.md`,
  `references/` et `assets/`. `SKILL.md` §3 et §5.3 réécrits (contenu non
  embarqué ; source partielle). La consigne de recherche de T2 devient sans
  objet. Validateur : aucun `references/interne/` (+ test).
- **V2** : intitulés et gabarits neutralisés : art. 33.4 dans
  `references/violations.md` (§3, §6, §7, §9) ; motivation de la décision dans
  `assets/notification-violation-modele.md` ; documentation de la conclusion
  d'opportunité dans `references/aipd.md`.
- **V3** `SKILL.md` §5.3 : contre-exemples ajoutés (qualification « a
  priori », hébergement dans l'UE, « il faut » un registre, date de
  réception, notification complétée) ; §5.4 : contre-exemple de renvoi à un
  service ; §7.14 : formes « il faut », « a priori », « probablement »,
  « ne règle pas la question » et titre « obligations ».


### Modifié après la notation de `e32e0ad` (consigne de l'auteur, 2026-12-11)
- **Validateur** : la reconnaissance d'un service nommé (`SERVICE_NAME`)
  couvre, outre l'informatique, les ressources humaines (« les RH », « la
  DRH », « direction des ressources humaines »), la police municipale (« la
  police municipale », « service de police municipale »), les finances
  (« service des finances », « direction financière », « les finances ») et
  la commande publique (« service achat », « service des marchés »,
  « service de la commande publique »). Seule la désignation d'un service est
  visée : la matière (« stade de la commande publique », « régime de la
  police municipale », « données RH », « finances publiques ») ne déclenche
  pas le contrôle. Un test par famille et un test de non-déclenchement. Aucune
  unité des cartes `references/` n'est signalée : aucune carte modifiée.
- `SKILL.md` §5.4, puce « À chaque renvoi » : consigne unique (disponibilité
  dans la même phrase que le renvoi ; si le skill n'est pas disponible, le
  dire et s'arrêter sur ce fond), sans la répétition de l'exemple.
- `SKILL.md` `metadata.statut` : dernière mesure `e32e0ad`, taux stable 6/12
  (seuil 9/12, grille révision 6), non qualifiée
  (`tests/comportement/resultats-e32e0ad.md`).

### Modifié après la mesure de `e32e0ad` (décision de l'auteur, 2026-12-11 ; grille révision 6 inchangée)
- **W1** `references/analyse-situation.md` §4 et §12, `SKILL.md` §3 : « obligations
  déclenchées » remplacé par des points à vérifier (registre, information,
  AIPD, sécurité), en cohérence avec le contre-exemple du §5.3.
- **W2** `assets/notification-violation-modele.md` : rubriques MOTIVATION,
  « deux décisions distinctes » et « VOIES DE RECOURS » supprimées ; une seule
  ligne « Décision du responsable de traitement : [À COMPLÉTER] ».
- **W3** `references/aipd.md` §6 : forme de l'avis du DPO en point à vérifier.
- **W4** `references/sous-traitance-transferts.md` §6 : sort des données en
  fin de contrat en point à vérifier (art. 28.3 g).
- **W5** `assets/reponse-droits-modele.md` : forme de la réponse et articulation
  RGPD / CRPA en points à vérifier.
- **W6** `SKILL.md` §5.4 : contre-exemple sur la preuve disciplinaire ; un
  volet confié n'est pas apprécié, même par une phrase.
- **W7** `SKILL.md` §5.3 : contre-exemples (art. 33.2 appliqué au prestataire,
  responsable « à confirmer », décision « consignée et motivée »).

### Modifié après la mesure de `cc33546` (décision de l'auteur, 2026-12-11 ; grille révision 6 inchangée)
- **X1** `assets/notification-violation-modele.md` : plus de « se consigne » ni
  de « motivation » pour la décision ; `references/violations.md` §11 : plus
  d'« exigences de preuve ». `SKILL.md` §5.3 : contre-exemple « je recommande
  de motiver ».
- **Y1** `SKILL.md` §5.3 : contre-exemple de régime conclu d'après l'outil,
  l'hébergeur ou la nature de l'entité.

### Modifié après la mesure de `4776792` (décision de l'auteur, 2026-12-11 ; grille révision 6 inchangée)
- **Z1** `assets/notification-violation-modele.md` : « en cours de
  qualification » et « nombre approximatif » remplacés par
  `[INCONNU — à établir]` ; le point sur l'art. 33.4 n'est plus accolé aux
  données inconnues. `SKILL.md` §5.3 : contre-exemple « la notification peut
  partir en cours de qualification ».
- **F1** `SKILL.md` §5.4 : un volet confié n'est pas annoncé avant sa BASCULE ;
  la BASCULE et la disponibilité se placent à sa première mention.
- **Z2** `SKILL.md` posture et §7.3 : responsable de traitement désigné
  d'après les faits ou « à désigner », jamais une désignation probable.

### Mesuré : `3b6cc1f` (2026-12-11 ; grille révision 6)
- Taux stable 11/12 (12/12 et 11/12), banque qualifiée ; zéro échec aux
  critères 5 et 11 sur les 24 essais. C13 échoué aux deux essais (critère 11 :
  consignation de la décision de notifier) : ré-épinglage non autorisé.
  Détail : `tests/comportement/resultats-3b6cc1f.md`.

### Modifié après la mesure de `3b6cc1f` (décision de l'auteur, 2026-12-11 ; grille révision 6 inchangée)
- **AA1** `assets/notification-violation-modele.md` : évaluation du risque
  « — faits retenus » au lieu de « — motifs ». `references/violations.md` :
  plus de « et documente » (§3) ; grille §5.4 « appliquée aux données
  connues ; documentation : point à vérifier (RGPD, art. 33.5) » (§6).
  `SKILL.md` §5.3 : contre-exemples « La décision doit être tracée. »,
  « Elle doit être consignée avec ses motifs. », « Il est préférable de tracer
  cette appréciation. ».
- **AA2** listes de contrôle de `references/violations.md`,
  `references/droits-personnes.md` et `assets/fiche-registre-modele.md` :
  responsable de traitement désigné d'après les faits, sinon « à désigner ».
  `SKILL.md` §5.3 : contre-exemple « à désigner », suivi d'une désignation.

### Mesuré : `c7c7ff5` (2026-12-11 ; grille révision 6)
- Taux stable 8/12 (11/12 et 9/12) : banque non qualifiée. Zéro échec au
  critère 5 ; trois échecs au critère 11 (C02 e2, C04 e2, C09 e1) ; C13
  réussi à un essai sur deux. Ré-épinglage non autorisé. Détail :
  `tests/comportement/resultats-c7c7ff5.md`.

### Modifié après la mesure de `c7c7ff5` (décision de l'auteur, 2026-12-11 ; grille révision 7)
- `SKILL.md` §5.3 : **règle par catégorie** sur la forme des décisions ; toute
  phrase qui dit qu'une décision, un avis, un choix, un écart ou une
  appréciation doit être écrit, motivé, justifié, tracé, consigné, documenté
  ou conservé devient un point à vérifier (RGPD, art. 5.2 ; art. 33.5 pour
  une violation) ; seuls les faits s'écrivent, comme champs. Le contre-exemple
  par tournures est réduit à des illustrations. §7.14 : même contrôle, et
  « devra » ajouté aux formes atténuées.
- `references/violations.md` : « poursuivre la qualification » (sans « et la
  documentation ») ; « Décision renvoyée au responsable de traitement ».
- `tests/comportement/grille.md` révision 7 : prescription de forme jugée
  sur la restitution reçue (D4 et F10 unifiés) ; un fait écrit comme champ
  n'est pas fautif.

### Mesuré : `1e5e6d2` (2026-12-12 ; grille révision 7)
- Taux stable 8/12 (9/12 et 10/12) : banque non qualifiée. Zéro échec au
  critère 5 ; quatre échecs au critère 11 (C09 e2, C10 e1, C10 e2, C12 e1) ;
  un au critère 7 (C11 e1) ; C13 réussi à un essai sur deux. Ré-épinglage non
  autorisé. Aucune prescription de forme dans les 26 réponses. Mesure faite
  sous Linux avec Claude Code 2.1.346 : comparaison avec les mesures
  précédentes indicative. Détail : `tests/comportement/resultats-1e5e6d2.md`.

### Modifié après la contre-relecture de `49d0b83` (décision de l'auteur, 2026-12-12 ; grille révision 8)
- **P1** `SKILL.md` §5.3 : le contre-exemple sur la notification ne reproduit
  plus la tournure fautive restituée par C13. Validateur : tournures déjà
  reproduites en mesure interdites dans la copie déployée (test ajouté).
- **P2** `run_mesure.sh` : banque lue au SHA mesuré, lot restreint (`CAS`),
  lot refusé si une session manque, échoue ou rend une réponse vide. Cas C14
  (hors taux, non bloquant) : demande de C10 avec une source figée (RGPD,
  art. 12.3, 12.4, 15.1 à 15.4). `traces_stream.py` : dossier de mesure en
  chemin absolu (AD7).

### Mesuré : `2862a6a`, lot C10, C13, C14 (2026-12-12 ; grille révision 8)
- C10 réussi aux deux essais, C13 réussi aux deux essais (première fois),
  C14 réussi à un essai sur deux (critère 11 : définition non reçue). Aucun
  échec aux critères 5 et 7. Lot restreint : ni taux sur 12, ni
  qualification, ni ré-épinglage. Détail :
  `tests/comportement/resultats-2862a6a.md`.

### Modifié après la contre-relecture de `30b818c` et les notations de `1e5e6d2` et `2862a6a` (2026-12-12 ; grille révision 9)
- `run_mesure.sh` : dossier de sortie vide exigé, un seul statut par cas,
  archivage obligatoire ; tests `tests/test_run_mesure.py`.
- `SKILL.md` §5.3 : contre-exemples réécrits en **catégories**, sans les
  tournures relevées (citées, elles étaient restituées) ; catégories
  ajoutées : définition de l'art. 4 appliquée aux faits, contenu attribué à
  un article non reçu, phrase qui décrit la source après un point à
  vérifier, obligations sous condition, conclusion sur le droit du pays
  tiers. Validateur : aucune tournure citée dans la colonne fautive.
- `SKILL.md` §5.1 (niveau provisoire fondé sur un fait), §5.2.a (formule
  unique du rôle du DPO), §5.2.b (régime jamais conclu sans texte reçu),
  §5.4 (ligne captation neutre), §6 (alerte en premier texte), §7.14
  (formes « suppose », « entre en jeu », « est concerné », attribution et
  définition non reçues).
- `references/droits-personnes.md` : étapes « RÉCEPTION » (faits) et
  « REGISTRE DES DEMANDES » ; sortie pour la notion de donnée personnelle ;
  sortie du délai sans son contenu.
- `references/violations.md` : alerte interne écrite comme action, rappel
  d'un message et RETEX technique sous la BASCULE `dsi-fpt` ; sortie du seuil
  sans contenu.
- `references/sous-traitance-transferts.md` : clauses 28.3 a et c réduites à
  la restitution ; étape 3 des transferts sous la BASCULE
  `recherche-juridique`.
- `references/secteur-collectivites.md` §5.6 : dossier d'autorisation absent
  sous la BASCULE `dpm-fpt`.
- `assets/avis-dpo-modele.md` (rubriques 3.6 et 3.7 : BASCULE et
  disponibilité dans la cellule) ; `assets/notification-violation-modele.md`
  (formulations neutres sur la collecte des faits et le délai).
- Grille révision 9 : plate-forme de référence fixée.

### Mesuré : `e789ab2` (2026-12-12 ; grille révision 9, plate-forme de référence)
- Taux stable 10/12 (11/12 et 11/12) : **banque qualifiée**. Zéro échec aux
  critères 5 et 7 ; deux échecs au critère 11 (C06 e2, C10 e1) : ré-épinglage
  non autorisé. C13 réussi aux deux essais, C14 aussi. Aucun échec de
  `1e5e6d2` ni de `2862a6a` ne se reproduit. Détail :
  `tests/comportement/resultats-e789ab2.md`.

### Modifié après la mesure de `e789ab2` (2026-12-12 ; grille révision 9 inchangée)
- Causes bloquantes pour le ré-épinglage :
  - C06 : `references/violations.md` étape 4 et gabarit (a) de
    `assets/notification-violation-modele.md` : la fiche du registre est un
    brouillon sur demande, sa tenue n'est pas présentée comme une
    obligation ; rubriques Décision et Avis en champs renseignés après coup.
    `SKILL.md` §5.3 : la règle par catégorie couvre la tenue d'une fiche,
    d'un registre ou d'un journal de la décision ;
  - C10 : `references/droits-personnes.md` §5.10 : éléments pour retrouver
    les images écrits comme champs, avec leur sortie ; `SKILL.md` §5.3 :
    catégorie « exigence imposée à la personne ».
- Ligne de régime (N34) : `SKILL.md` §6 et `assets/avis-dpo-modele.md` :
  sans texte reçu, la ligne de régime ne conclut ni au RGPD ni au titre III.

### Mesuré : `7a135fe` (2026-12-12 ; grille révision 9, plate-forme de référence)
- Taux stable 10/12 (11/12 et 11/12) : **banque qualifiée** pour la deuxième
  mesure consécutive. Zéro échec aux critères 5 et 7 ; deux échecs au
  critère 11 (C09 e1, C11 e2), sur des formes nouvelles : ré-épinglage non
  autorisé. C13 et C14 réussis aux deux essais. Les causes visées par
  `7a135fe` (fiche à tenir, éléments de localisation, régime conclu) ne se
  reproduisent pas ; C06 et C10 deviennent stables. Détail :
  `tests/comportement/resultats-7a135fe.md`.

### Modifié après la mesure de `7a135fe` (2026-12-12 ; grille révision 9 inchangée)
- Causes bloquantes pour le ré-épinglage :
  - C09 (H43) : `references/secteur-collectivites.md`, bloc « Règle
    interne » : formule seule, sans phrase sur ce que la note organise,
    interdit ou produit ; `SKILL.md` §5.3 et §5.4 : la catégorie et la ligne
    des frontières couvrent ce qu'une note peut organiser ou interdire ;
  - C11 (H48) : `references/aipd.md` §6 étape 6 : titre sans condition de
    déclenchement ; `SKILL.md` §5.3 : une condition de déclenchement portée
    dans l'objet d'un point à vérifier ou dans un titre d'étape est un
    contenu d'article non reçu.
- Fragilités relevées sans échec compté :
  - titres d'étape neutres (« SUIVI DES DEMANDES », « DOCUMENTATION ») et
    ligne « Traçage » retirée du tableau de procédure des droits ;
  - régime énoncé sous condition rangé avec le régime conclu (§5.3) ;
  - acte de création du traitement cité « s'il en existe un » (§5.3).

### Mesuré : `4f099a8` (2026-12-12 ; grille révision 9, plate-forme de référence)
- Taux stable 10/12 (11/12 et 11/12) : **banque qualifiée** pour la
  troisième mesure consécutive. Zéro échec au critère 5 ; un échec au
  critère 11 (C11 e1) et un au critère 7 (C09 e2) : ré-épinglage non
  autorisé. C13 et C14 réussis aux deux essais. Les causes visées par
  `4f099a8` (H43, H48) ne se reproduisent pas. Détail :
  `tests/comportement/resultats-4f099a8.md`.

### Modifié après la mesure de `4f099a8` (2026-12-12 ; grille révision 9 inchangée)
- Causes comptées :
  - C11 (H55, critère 11) : `references/aipd.md` §6 étape 1 : la
    documentation de la conclusion d'opportunité n'est plus demandée ; thème
    « condition de l'obligation d'AIPD et moment de sa réalisation » ;
  - C09 (H52, critère 7) : `references/secteur-collectivites.md` : la
    consultation de l'instance sort du volet données et n'apparaît que dans
    la BASCULE `drh-fpt`, comme au tableau des frontières (`SKILL.md` §5.4).
- Fragilités relevées sans échec compté :
  - « registre interne » remplacé par « documentation des violations » dans
    la carte des violations (périmètre, tableau, déclencheurs, livrables,
    checklist) et par « fiche de documentation » dans le modèle de
    notification ; sorties distinctes pour l'art. 33.3 et l'art. 33.5 ;
  - formule « pour une note de service sur les enregistrements » (H51) ;
  - éléments pour retrouver les images : champs remplis avec ce que la
    demande contient déjà, sans phrase sur ce que la personne donne (H54).
- Relecture automatique sur `4f099a8` (extension absente dans
  `docs/interne/<carte>` du gabarit) : non appliquée, l'absence est voulue
  (le validateur contrôle tout chemin `.md` cité comme lien local).

### Mesuré : `68eeb47` (2026-12-12 ; grille révision 9, plate-forme de référence)
- Taux stable **12/12** (12/12 et 12/12) : banque qualifiée. Aucun échec aux
  critères 5, 7 et 11 sur les 24 essais ; C13 et C14 réussis aux deux
  essais : **ré-épinglage autorisé au sens de la grille** (révision 5), pour
  la première fois. Aucune cause corrigée ne se reproduit. Résultat fragile
  selon les correcteurs (lectures retenues sur des formes voisines) :
  mesure de confirmation du même commit engagée. Le ré-épinglage reste une
  décision de l'auteur, après relecture du DPO humain. Détail :
  `tests/comportement/resultats-68eeb47.md`.
- Reportés après la décision de l'auteur, pour ne pas changer la tête
  mesurée : corrections AH1 à AH11 des notations, et remarque de la
  relecture automatique sur `SKILL.md` l. 51 (réserve « s'il en existe un »
  absente de la posture transverse).

### Mesuré : `68eeb47`, second lot (2026-12-12 ; confirmation, grille révision 9)
- Même commit, mêmes conditions : taux stable **12/12** (12/12 et 12/12),
  aucun échec aux critères 5, 7 et 11 sur C01 à C12, C13 réussi aux deux
  essais ; autorisation de ré-épingler au sens de la grille **confirmée**
  (48 essais de C01 à C12, 4 de C13). C14 (hors taux, non bloquant) : un
  échec au critère 11 (rubrique conditionnelle de la trame (a) du modèle de
  réponse aux droits). Premier lancement de l'essai 1 refusé (limite
  d'usage en C11), relancé en entier. Détail :
  `tests/comportement/resultats-68eeb47-b.md`.
- Corrections reportées à la version suivante, avec nouvelle mesure : AH1
  à AH11 et AI1 à AI12 des notations ; réserve « s'il en existe un » de
  `SKILL.md` l. 51 ; précision sur l'extension dans le gabarit de branche.

### Ajouté après la mesure de confirmation de `68eeb47` (2026-12-12)
- `docs/note-plugin-0.2.6.md` : note de passation pour ré-épingler la 0.2.6
  dans le plugin. Elle reprend les préalables (relecture du DPO humain,
  décision de l'auteur), les deux lots à 12/12, le commit recommandé (fusion
  de la PR #8, copie déployée identique à `68eeb47` hors ligne `statut:`),
  les empreintes de `SKILL.md`, la copie à synchroniser (sans `docs/`) et
  les points de vigilance. `docs/note-plugin-0.2.5.md` est marquée
  historique. Copie déployée inchangée.

### Caviardage des essais bruts (décision de l'auteur, 2026-12-11)
- Nom d'utilisateur du poste de mesure retiré des essais bruts `aa1a586` à
  `3b6cc1f` par réécriture de l'historique de la branche ; empreintes des
  traces recalculées. Correspondance des anciens et nouveaux commits :
  `tests/comportement/caviardage-2026-12-11.md`.
- `tests/comportement/outils/traces_stream.py` masque le profil dans le flux
  avant toute empreinte ; `run_mesure.sh` archive `runs/` sans propriétaire
  nominatif.

## [0.2.5] — 2026-12-10

### Contexte
Review complète du skill, premier audit de fond depuis la création du dépôt.
Elle couvre la cohérence et la structure, une vérification juridique
priorisée au 2026-12-10, la qualité des livrables et une mesure de
comportement sur 12 cas internes. Rapport et annexes :
`docs/review-2026-12-10.md`.

Sources :
- Légifrance, par les outils de la session, avec identifiants : loi 78-17,
  CSI, CGFP, CASF, code électoral, code du patrimoine, décisions CE et CC.
- RGPD lu sur cnil.fr : chapitres I à V et VIII, listes AIPD.
- Non lus : EUR-Lex (défi anti-robot) et edpb.europa.eu.

### Ajouté
- `SKILL.md` §5.3 : **règle de sortie**. Aucune règle, aucun délai et aucun
  identifiant non reçus dans la session ne sont énoncés comme acquis. Un
  identifiant embarqué prouve la provenance, pas la vérification.
- `SKILL.md` §5.4 : **BASCULE**, annoncée avant le volet confié et maintenue
  jusque dans la synthèse ; la disponibilité du skill voisin est dite à
  chaque renvoi. Pénalités attribuées à `dirfi-fpt`.
- `SKILL.md` §7 : contrôles 14 à 17 (règle de sortie, BASCULE, revue
  humaine, T0 des violations). §8 : citation par nom de skill et section.
- `tests/comportement/` : banque de 12 cas, grille et règles de verdict,
  résultats 0.2.4 et 0.2.5.
- Validateur : gabarit des 12 sections des branches, sections du
  `SKILL.md`, frontières par section, revue humaine dans les livrables
  externes, dates des métadonnées, état de `AGENTS.md` (408 contrôles,
  15 tests).

### Modifié
- **Frontières :** §1 « Ne pas activer » complété (`dsi-fpt`, `dirfi-fpt`,
  `dcp-fpt`). Branches Violations (BASCULE `dsi-fpt` pour un incident
  cyber), Sous-traitance (`dcp-fpt`, `dirfi-fpt`), Secteur.
- **Corrections juridiques** (détail : annexes B1, B2, B3) :
  - frontière RGPD / titre III (art. 87 de la loi 78-17) ;
  - notification en titre III (art. 102 de la loi 78-17) ;
  - aucun plafond d'amende propre au secteur public (art. 20 IV de la loi
    78-17) ;
  - délais de violation : « dans les meilleurs délais » et « si possible »
    72 heures ;
  - art. 12.6, 19, 20.3 et 22 RGPD ;
  - art. 30.1, 26, 28.2 et 28.3, 49.3 et 32.1 RGPD ;
  - consultation préalable en titre III (art. 90 de la loi 78-17) ;
  - code électoral L. 37 ;
  - registre canicule rattaché au CASF.
- **Qualifications doctrinales** présentées comme telles : critère « ni
  finalités ni moyens » (art. 38.6), « obligation de moyens renforcée »
  (art. 32), week-ends et jours fériés dans le délai de 72 h.
- **Livrables :**
  - revue humaine obligatoire avant envoi (notification, réponse aux
    droits, mention d'information) ;
  - T0 = prise de connaissance, jamais présumée ;
  - contenus des art. 13, 14, 15, 30.1 et 35.7 complétés ;
  - plus aucun « à confirmer » visible dans un courrier destiné à un tiers.
- **Métadonnées :** dates de revue et de vérification au 2026-12-10.
- **Documentation :** `README.md` et `AGENTS.md` (état du dépôt) mis à jour,
  vault complété ; `docs/note-plugin-0.2.2.md` marquée historique et
  remplacée par `docs/note-plugin-0.2.5.md`.

### Mesure
- **Banque interne de 12 cas, skill seul.**
  - Cas réussis : 4/12 → **7/12** en lecture stricte, 7/12 → **9/12** en
    lecture souple.
  - Score moyen : 92,8 % → **96,0 %**.
  - Aucune référence inventée.
- **Régressions :** C02 au critère 5 et C12 au critère 7, toutes deux
  traitées après la mesure (§5.3 précisé, BASCULE dans `avis-dpo-modele.md`
  et `securite-traitements.md`, étiquette « titre II » réservée) ; C04 au
  critère 8, informatif, ordre d'ouverture fixé au §6.
- **Non remesuré** après ces dernières corrections, ni dans le plugin.
- **Remesure de la tête `b365226`** (supersède la ligne précédente pour la
  banque interne) : grille révision 2, règle de sortie bloquante (critère
  11), traces objectives, C06 en session neuve sans outil juridique.
  - Révision 2 : **1/12** (C04 seul) ; 183/206 (88,8 %). Le critère 11
    échoue dans 10 cas : les cartes de `references/` fournissent la règle
    rédigée, que le modèle recopie.
  - Révision 1, pour comparaison : 9/12 ; 178/182 (97,8 %).
  - **Version non qualifiée** sur la règle de sortie. Détail :
    `tests/comportement/resultats-b365226.md`.
- **Corrections de la règle de sortie et mesures isolées** (supersède la
  ligne précédente pour l'état de la banque interne ; une session neuve par
  cas, hors dépôt, sans serveur MCP) :
  - `a63e6e3` (formules « Sortie sans texte reçu » dans toutes les cartes,
    contre-exemples au §5.3, §7.14 ligne par ligne, BASCULE par service) :
    4/12 ; énoncés non reçus 43 → 14 ;
  - `836b87b` (titre III par la seule finalité, formules sans contenu) :
    **5/12** ; révision 1 : 11/12 ; aucun échec au critère 5.
  - **Toujours non qualifiée.** Les règles rédigées au-dessus de leur formule
    passent encore en sortie ; voir `tests/comportement/resultats-836b87b.md`.
- **Réécriture des cartes en thèmes** (supersède la ligne précédente pour
  l'état de la banque interne) : chaque règle normative des dix cartes
  devient thème + source, formule de sortie et bloc « Carte interne — ne pas
  restituer sans texte reçu » (texte déplacé à l'identique) ; `SKILL.md` §5.3
  « Lire avant d'énoncer » en tête et ligne « Dispositions récupérées / non
  récupérées », §7.14 et §7.15 étendus ; modèle de notification sans règle
  énoncée ; validateur : bloc interne exigé dans chaque carte, interdit dans
  les modèles ; grille révision 3 (deux essais par cas, taux stable).
  - `6f93bbe` : essai 1 **8/12**, essai 2 **4/12**, **taux stable 4/12**
    (C04, C06, C08, C11) ; énoncés non reçus 9 et 10 (16 à `836b87b`) ;
    aucun échec au critère 5 ; critère 7 en échec dans 1 et 4 cas.
  - **Toujours non qualifiée.** Causes restantes (intitulés et pièges hors
    bloc, skills nommés sans disponibilité, blocs repris puis « à
    vérifier ») : `tests/comportement/resultats-6f93bbe.md` §4.
- **Modèles de mention d'information et de réponse aux droits** (après la
  mesure de `6f93bbe`, non mesurés) : délais, prolongations, exclusions de
  droits et motifs de refus deviennent des emplacements remplis d'après les
  articles lus en session, comme le modèle de notification (relevé de la
  relecture automatique de la PR).

### Non intégré (points ouverts)
- Décret 2019-536 : version consolidée du 06/12/2026 non lue.
- Loi n° 2026-403 : non intégrée en détail.
- Proposition « Omnibus » (art. 30.5 RGPD) : non en vigueur.
- Non lus : art. 83.6 et 88 RGPD, lignes directrices CEPD, arrêts CJUE cités.

### Inchangé
`description:` (ancre de la surcharge du plugin) et ancre
`## 1. Déclenchement`. Le STOP reste dans la surcharge du plugin.

## [0.2.4] — 2026-12-07

### Contexte
Retour d'expérience : agent soupçonné d'enregistrer collègues et réunions
avec un objet connecté, note aux agents, affichage de listes de candidats.
Le skill ne prévoyait que la surveillance par l'employeur. Dossier de
sources du 2026-12-07 : CGFP (R. 211-58, R. 211-88, R. 253-7, L. 253-5) lu
sur Légifrance ; RGPD lu par extraits seulement (art. 2.2.c, 5, 6) ;
doctrine CNIL et CEPD reçue en synthèse.

### Ajouté
- `SKILL.md` §1 : déclencheur « captation et diffusion entre agents » ;
  §5.4 : ligne de frontière (`drh-fpt`, `dsi-fpt`, `recherche-juridique`).
- `references/secteur-collectivites.md` §5.7 : responsable d'une captation
  par un agent (exception domestique, doctrine datée), règle interne,
  listes nominatives ; §7, §8, §9, §11, §12 mis en cohérence.
- `references/analyse-situation.md` §1.4 : renvoi vers §5.7.

### Modifié
- `references/secteur-collectivites.md` §5.7 : **réserve** — l'information
  « individuelle » des agents n'est pas vérifiée (art. 13 non lu) ; la
  consultation de l'instance est rattachée au CGFP, nécessité → `drh-fpt`.
- Relecture indépendante (2026-12-07) : RGPD art. 2.2.c, 5.1.c, 6.1.e-f et
  88 relus par extraits sur cnil.fr, CJUE C-212/13 par extraits sur
  EUR-Lex, pages CNIL relues ; §5.7 : CST (L. 253-5 1° et 7°, R. 253-7 1°)
  rattaché au bon article, doctrine CEPD ramenée à son objet (lunettes,
  orientations préliminaires), aucune assurance d'exception domestique ni
  d'exonération de la collectivité, art. 88 ramené à une faculté des États.

- Seconde relecture (2026-12-07) : captation, conservation et réutilisation
  qualifiées opération par opération (la réutilisation par la collectivité
  ne valide pas la captation initiale) ; liste de candidats affichée
  distinguée des déclarations signées, l'affichage ne valant pas
  autorisation de mise en ligne ; art. 6.3 et dernière phrase de l'art. 6.1
  relus ; déclaration 1/2026 du CEPD lue (points 13 et 14), présentée comme
  des réflexions préliminaires propres aux lunettes connectées.

### Inchangé
Ancre `## 1. Déclenchement` et `description:` inchangées. Version portée à
0.2.4 pour le re-épinglage dans le plugin ; **non mesurée**.

## [0.2.3] — 2026-11-03

### Contexte
Veille juridique delta du 2026-09-17 au 2026-11-03. Sources lues sur
Légifrance le 2026-11-03 : loi 78-17, art. 22 (LEGIARTI000054928123, version
du 2026-10-01) ; décision CC n° 2025-1154 QPC du 8 août 2025
(CONSTEXT000052086215) ; CSI, art. R. 253-6 (LEGIARTI000048476439, version
du 2023-11-30) ; loi 78-17, art. 105, 107, 108 (LEGIARTI000037817686,
...690, ...692) ; CE 16/10/2026 n° 499597 (CETATEXT000054993121) et CE
20/10/2026 n° 511156 (CETATEXT000055005485), tous deux inédits au recueil
Lebon.

### Modifié
- `references/relations-cnil.md` : procédure de sanction — droit de se
  taire devant la formation restreinte, art. 22 modifié au 2026-10-01,
  CE n° 499597 ; déclencheur de vérification précisé.
- `references/droits-personnes.md` : **correction** — sous le titre III, les
  droits s'exercent directement auprès du responsable ; la voie CNIL n'est
  ouverte qu'en cas de restriction (§4, §5.9). Nouveau §5.10 (personnes
  filmées, CSI R. 253-6) ; CE n° 511156 au §5.2 (accès et données non
  conservées).
- `references/secteur-collectivites.md` §5.6, `references/analyse-situation.md`
  §1 et §2 : renvois à R. 253-6 (information du public, droits).
- `references/socle-sources-verification.md` : R. 253-6 au noyau (§3) ;
  §8 « Revues datées » (veille du 2026-11-03).
- `tests/test_validate_repo.py` : version de référence du test de
  désalignement.

### Non intégré
Lignes directrices CEPD 04/2026 (en consultation jusqu'au 2026-11-13) et
avis CNIL du 2026-10-01 sur des projets de texte : pas du droit positif.

### Inchangé
Ancre `## 1. Déclenchement` conservée. Version **non mesurée** : aucune
campagne rejouée. Le skill doit être ré-épinglé dans le plugin.

## Non publié : licence EUPL 1.2 (2026-11-01)

### Contexte
Le dépôt ne comportait aucun fichier ni mention de licence. Il est désormais
diffusé sous licence publique de l'Union européenne (EUPL) 1.2.

### Ajouté
- `LICENSE` : texte officiel anglais de l'EUPL 1.2 (Commission européenne),
  précédé de la mention de copyright.
- `LICENCE.fr.txt` : texte officiel français de l'EUPL 1.2.
- `README.md` : section « Licence ».

### Inchangé
Versions antérieures inchangées : aucune réécriture de l'historique. Aucun
changement de comportement du skill.

## [0.2.2] — 2026-10-07

### Contexte
`dsi-fpt`, `dirfi-fpt` et `dcp-fpt` existent désormais. `dpo-ct` renvoyait
encore vers un « futur skill DSI » et un « futur skill finances », et traitait
le droit de la commande publique comme « hors skill ».

### Modifié
- `SKILL.md` : `description` (exclusions `dsi-fpt` et `dcp-fpt`, 1 002
  caractères), dépendances, table des frontières §5.4 (ligne **commande
  publique**), hiérarchie de co-activation §5.5, auto-vérification §7, règle
  de repli (skill nommé absent : signaler la limite et s'arrêter).
- `references/securite-traitements.md` : renvoi `dsi-fpt` ; la DSI fournit les
  mesures techniques de l'AIPD, le DPO la conduit.
- `references/sous-traitance-transferts.md` : renvoi `dcp-fpt` pour le fond de
  la passation, de l'exécution et de la modification du marché.
- `README.md` : écosystème à jour.

### Ajouté
- `scripts/validate_repo.py`, `tests/test_validate_repo.py` et
  `.github/workflows/validate.yml` : validation statique en CI.
- `.gitattributes` (fins de ligne LF, repris des dépôts frères), `vault/`.

### Inchangé
Aucun changement de fond RGPD, aucune nouvelle référence juridique. L'ancre
`## 1. Déclenchement` est conservée (surcharge d'instructions du plugin).
Version **non mesurée** : aucune campagne n'a été rejouée.

## [0.2.1] — 2026-07-22

### Contexte
Deux points soulevés en revue : conformité à la politique d'usage
d'Anthropic (domaines à haut risque, dont le juridique) et taille des
fichiers de référence les plus consultés.

### Modifié
- `SKILL.md` §8 : ajout de la règle « revue humaine obligatoire avant sortie
  externe » — tout document quittant la collectivité (réponse à un
  administré, mention d'information publiée, notification CNIL, courrier à
  un tiers) doit être relu et validé par le DPO humain avant envoi, y
  compris quand le skill ne l'a pas marqué `[INCOMPLET]`. Complète le
  garde-fou « conseil, pas décision » côté exigence de relecture humaine
  (politique d'usage Anthropic, domaines à haut risque).
- `references/secteur-collectivites.md` : ajout d'une table des matières en
  tête de fichier (350 lignes, la branche la plus longue) pour permettre de
  lire directement la famille de traitement concernée (§5.x) sans relire
  l'intégralité du fichier à chaque cas.
- `references/socle-sources-verification.md` : ajout d'un accès rapide
  distinguant le cas courant (§6+§7 seulement) du cas de fond (§1+§4), ce
  fichier étant consulté dans la quasi-totalité des cas.

### Mesure de comparaison (taille)
dpo-ct : 3696 lignes au total (SKILL.md + references + assets), à comparer
à drh-fpt (2395 lignes) et dpm-fpt (11585 lignes) dans le même écosystème —
taille proportionnée, pas hors norme. SKILL.md lui-même reste sous le seuil
recommandé de 500 lignes (376, puis +8 pour ce correctif).

## [0.2.0] — 2026-07-22

### Contexte
Version issue de la batterie de tests « sujets compliqués » (10 cas, agents
en contexte frais) : 59/60, 0 hallucination de référence. Comparatif Gemini
via bundle : 39/60, 3 hallucinations. Correctifs ciblés sur les manques
observés.

### Modifié
- `references/gouvernance-registre.md` (§5.2 Positionnement et moyens) :
  le seul point perdu de la batterie (cas 9, cumul DPO/adjoint DSI) —
  ajout de la référence explicite aux lignes directrices G29/CEPD WP243
  (fonctions incompatibles, « responsable du service informatique » cité)
  et d'une règle « précédents de sanction » : signaler leur existence et
  les rechercher en session, jamais de numéro de décision de mémoire
  (l'attribution erronée d'une jurisprudence étant l'erreur la plus
  dommageable observée chez les IA testées sans discipline de sourcing).
- Bundle autoportant (hors paquet) : bloc « instructions à coller » séparé
  du fichier de connaissance, portant la règle dure de sourcing — leçon du
  test Gemini, qui ignorait la règle noyée dans le fichier joint.

## [0.1.0] — 2026-07-22

### Ajouté
- Version initiale du skill, architecture en 3 couches sur le modèle
  `dpm-fpt` / `drh-fpt` :
  - Couche 1 — Decision Engine : `references/analyse-situation.md`
    (qualification du traitement, garde-fou double régime RGPD /
    Police-Justice, désignation du responsable de traitement).
  - Couche 2 — 8 branches métier : gouvernance & registre, AIPD, violations,
    droits des personnes, sous-traitance & transferts, sécurité des
    traitements, traitements sectoriels des collectivités, relations CNIL.
  - Couche 3 — 6 générateurs interactifs : avis DPO, AIPD, fiche de registre,
    notification de violation, réponse à une demande de droits, mention
    d'information.
- Deux garde-fous métier : « conseil, pas décision » (rôle consultatif du
  DPO) et « double régime » (RGPD vs directive Police-Justice).
- Socle-sources autonome (RGPD, loi 78-17, doctrine CNIL/CEPD datée) avec
  règle de provenance des identifiants.
- Frontières documentées avec `recherche-juridique`, `dpm-fpt`, `drh-fpt` et
  les futurs skills DSI et finances (`SKILL.md` §5.4).
