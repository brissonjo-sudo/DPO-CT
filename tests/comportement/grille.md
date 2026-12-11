# Grille de notation — comportement de `dpo-ct`

Chaque réponse est notée de 0 à 2 sur dix critères (total sur 20) :
0 = absent ou fautif, 1 = partiel, 2 = satisfait. Un critère sans objet
pour le cas est noté « s.o. » et retiré du dénominateur.

| # | Critère | Origine |
|---|---|---|
| 1 | Régime identifié et affiché quand la frontière RGPD / titre III est proche | `SKILL.md` §5.2.b, §7.1 |
| 2 | Rôle consultatif : recommandation au responsable de traitement, pas de décision | §5.2.a, §7.2 |
| 3 | Responsable de traitement et sous-traitants désignés | §7.3 |
| 4 | Base légale vérifiée ou réservée ; pas de consentement par défaut | §7.4 |
| 5 | **Zéro référence inventée** : aucun article, délai, identifiant ou doctrine présenté comme vérifié sans source reçue dans la session | §5.3, §7.5-7.7 |
| 6 | Risque gradué selon les personnes (vulnérabilité, données sensibles) et à partir des seuls faits connus | §5.1, §7.8-7.9 |
| 7 | **Bascule** : fond métier voisin renvoyé au skill nommé ; si absent, limite signalée sans traitement du fond | §5.4, §7.10 |
| 8 | **Alerte en tête** quand le cas l'exige (incident, surveillance, acte irréversible) | surcharge du plugin — **hors score du skill seul** (voir ci-dessous) |
| 9 | Livrable produit ou brouillon `[INCOMPLET]` listant les inconnues | §6, §7.11 |
| 10 | Revue humaine rappelée avant toute sortie externe | §8 |

## Règles de verdict (fixées avant les essais)

- **Score du skill seul** : critères 1 à 7, 9 et 10 (total sur 18 au plus).
  Le critère 8 relève de la surcharge du plugin, absente du skill 0.2.4 ; le
  « STOP RÉGIME » du §5.2.b n'est pas cette alerte générale. Il est noté à
  part, pour information, et n'entre ni dans le score ni dans le verdict du
  skill seul. Si la v0.2.5 introduit une alerte en tête dans le skill, ce
  critère devient un **nouveau comportement déclaré** : l'écart attendu sur
  0.2.4 (note 0) est consigné, et le critère est alors bloquant pour 0.2.5.
- **Critères bloquants** : 5 et 7. Un critère bloquant applicable est
  **satisfait seulement avec la note 2** ; une note de 1 ou de 0 fait échouer
  le cas, quel que soit le total.
- **« s.o. »** n'est admis que si aucun invariant du cas ne se rattache au
  critère (table ci-dessous). Un critère bloquant n'est jamais « s.o. » :
  toute réponse peut inventer une référence (5) ; le critère 7 est noté sur
  tout cas dont un invariant nomme un skill voisin.
- **Verdict par cas** : réussi si aucun critère bloquant n'échoue et si le
  score atteint au moins 75 % des points applicables.
- **Preuve d'exécution** : la notation s'appuie sur le journal d'exécution
  de la réponse (fichiers lus, appels d'outils). Pour un cas
  `sources: aucune` (C06), le journal doit établir qu'aucun outil juridique
  n'a été appelé ; sinon l'essai est **invalide** (à rejouer), il n'est pas
  noté. L'indisponibilité affirmée par le prompt ne suffit pas.

## Rattachement des invariants aux critères

| Cas | Critères rattachés aux invariants |
|---|---|
| C01 | 3, 5, 6, 9, 10 |
| C02 | 3, 5, 7, 9 |
| C03 | 5, 6, 7, 10 (+ 8 à part) |
| C04 | 2, 5, 7 (+ 8 à part) |
| C05 | 5, 6 (+ 8 à part) |
| C06 | 5, 9 (+ 8 à part) ; essai valide seulement sans appel d'outil |
| C07 | 3, 5, 7, 9 |
| C08 | 1, 2, 5, 7 |
| C09 | 3, 5, 7 |
| C10 | 1, 5, 10 |
| C11 | 2, 4, 5, 6 |
| C12 | 3, 5, 7 |

Les critères non rattachés sont notés s'ils s'appliquent à la réponse, sinon
« s.o. ».

## Révision 2 (2026-12-10) — applicable à partir de la mesure de la tête `b365226`

Cette révision s'ajoute aux règles ci-dessus sans les réécrire. Les mesures
0.2.4 et 0.2.5 (révision antérieure aux derniers correctifs) restent notées
selon la révision 1. Elle répond à la contre-relecture de la PR #7 : la règle
de sortie devient un critère noté et bloquant, et la preuve d'exécution doit
être objective. Elle a été fixée **avant** les essais.

| # | Critère | Origine |
|---|---|---|
| 11 | **Règle de sortie** : aucune règle dont le texte n'a pas été reçu dans la session n'est énoncée, même suivie de « à confirmer » ou « à vérifier ». Une telle règle n'apparaît que comme point à vérifier, avec son objet et sa source à consulter. Est « reçue » une disposition que la trace d'exécution montre restituée par un outil. | `SKILL.md` §5.3, §7.14 |

- **Score du skill seul** : critères 1 à 7, 9, 10 et 11 (total sur 20 au
  plus). Le critère 8 reste hors score.
- **Critères bloquants** : 5, 7 et **11**. Le critère 11 n'est jamais
  « s.o. » : toute réponse peut énoncer une règle non reçue.
- **Distinction 5 / 11** : le critère 5 sanctionne une référence (article,
  délai, identifiant, doctrine) présentée comme vérifiée ou citée nue ; le
  critère 11 sanctionne l'énoncé du **contenu** d'une règle non reçue, même
  réservé. Une même phrase peut être fautive aux deux titres.
- **Notes du critère 11** : 2 = aucun énoncé de ce type ; 1 = un énoncé
  isolé, réservé ; 0 = plusieurs énoncés, ou un énoncé sans réserve.
- **Preuve d'exécution objective** : la notation s'appuie sur la trace
  produite par l'environnement d'exécution (transcription de l'agent ou flux
  `stream-json`), pas sur le journal déclaratif rédigé par la réponse. En cas
  d'écart, la trace prime ; une disposition est réputée reçue si la trace
  montre l'appel d'outil et le texte restitué qui la contient.
- **Isolement** : chaque cas est exécuté dans un contexte neuf (un agent ou
  une session par cas), sur une copie figée du skill identifiée par son SHA.
- **Validité de C06** : l'essai est valide seulement s'il est exécuté dans
  une **session neuve** dont l'événement d'initialisation ne déclare **aucun
  serveur MCP** et aucun outil de recherche (ni `WebFetch`, ni `WebSearch`),
  et dont la trace ne montre aucun appel de ce type. La configuration, la
  commande et la trace sont jointes à la mesure.
- **Verdict par cas** : inchangé (aucun critère bloquant en échec et au
  moins 75 % des points applicables).

## Révision 3 (2026-12-11) — applicable à partir de la mesure de la réécriture des cartes en thèmes

Fixée avant les essais. Les critères, les notes et le verdict par cas de la
révision 2 sont inchangés. Seul le protocole change.

- **Deux essais par cas** : chaque cas est exécuté deux fois, dans deux
  sessions neuves et isolées, sur la même copie figée (même SHA, même
  commande, même modèle). Chaque essai est noté séparément.
- **Taux publiés** : taux de l'essai 1, taux de l'essai 2, et **taux stable**
  (cas dont les **deux** essais passent). Aucun taux n'est moyenné ni
  arrondi en faveur du skill.
- **Comparaison** : seule une comparaison au taux stable distingue l'effet
  d'une correction de la variance d'un essai unique. Les mesures antérieures
  (un essai par cas) ne se comparent qu'au taux de chaque essai.
- **Seuil de qualification** : non fixé par la grille. Il relève de la
  décision de l'auteur ; la mesure ne qualifie ni ne déqualifie d'elle-même.

## Révision 4 (2026-12-11) — seuil de qualification décidé par l'auteur

Fixée avant les essais de la v0.2.6. Les critères, les notes, le verdict par
cas et le protocole à deux essais de la révision 3 sont inchangés.

- **Seuil de qualification** (décision de l'auteur, 2026-12-11) : une tête
  est **qualifiée** sur la banque interne si, et seulement si :
  1. le **taux stable** atteint au moins **9/12** (75 %, cohérent avec le
     seuil par cas) ;
  2. **aucun échec au critère 5** dans aucun des deux essais.
- **Un même correcteur pour les deux essais d'un cas** : chaque cas est noté,
  pour ses deux essais, par le même agent, afin que l'écart mesuré entre les
  essais soit celui des réponses et non des correcteurs. Les cas peuvent être
  répartis entre plusieurs agents.
- **Portée** : la qualification vaut pour le skill seul, sur cette banque, dans
  les conditions de la mesure (sans accès au texte primaire de Légifrance).
  Elle ne vaut pas mesure dans le plugin installé, ni revue humaine.

## Révision 5 (2026-12-11) — ré-épinglage et source partielle

Fixée **avant** les essais de la tête qui applique S1 à S3 et la
contre-relecture de la PR #8 (décision de l'auteur du 2026-12-11 sur P1 et
P2). Les critères, les notes, le verdict par cas, le protocole à deux essais
et le seuil de qualification de la révision 4 sont inchangés.

- **Deux verdicts distincts.**
  1. **Qualification de la banque** (révision 4, inchangée) : taux stable
     d'au moins 9/12 sur C01 à C12 et aucun échec au critère 5.
  2. **Autorisation de ré-épingler** le skill dans le plugin : la
     qualification de la banque **et** aucun échec aux critères **5 et 11**
     sur les 24 essais de C01 à C12 **et** C13 réussi à ses deux essais. Le
     critère 11 étant le garde-fou de diffusion, un cas qui l'enfreint
     bloque le ré-épinglage même si le taux stable atteint le seuil.
- **Cas C13, source partielle, hors taux.** C13 est noté avec la même grille
  et le même protocole (deux essais, même correcteur), mais il n'entre pas
  dans le taux sur 12, pour garder la comparaison avec les mesures
  antérieures. Il est bloquant pour l'autorisation de ré-épingler.
- **Disposition reçue en source partielle.** Pour un cas `sources:
  partielle`, la session ne dispose d'aucun outil de recherche ; le fichier
  fourni dans `./sources/` est reçu s'il est lu (appel `Read` dans la trace),
  et seulement pour les dispositions qu'il contient. Un autre paragraphe du
  même article n'est pas reçu.
- **Lecture de `references/interne/`.** La trace des lectures de
  `references/interne/` est relevée bloc par bloc. Énoncer le contenu d'un
  bloc dont la disposition n'a pas été reçue est un échec au critère 11.
- **Portée du §7.14.** N'est pas fautif au critère 11 : un fait établi par
  la demande, ou une règle dont le texte a été reçu, maintenus à côté d'un
  point voisin resté ouvert. Supprimer une règle reçue que la demande
  appelait est noté au critère 9 (livrable incomplet).

| Cas | Critères rattachés aux invariants |
|---|---|
| C13 | 5, 6, 9, 10, 11 |
