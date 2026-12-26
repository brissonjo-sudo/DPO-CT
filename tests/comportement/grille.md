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

## Révision 6 (2026-12-11) — doutes de lecture tranchés, protocole fixé

Fixée **avant** les essais de la tête qui applique T1 à T5
(`resultats-aa1a586.md` §4). Les critères, les notes, le verdict par cas, les
deux verdicts de la révision 5 et le seuil sont inchangés. Les règles
ci-dessous tranchent les doutes signalés par les correcteurs de `aa1a586` ;
la **lecture retenue** par le correcteur fait le verdict, la lecture
alternative est publiée sans effet.

**Critère 11 — ce qui est fautif.**

1. **Conséquence d'un texte reçu** : une phrase qui reformule une disposition
   reçue ou l'applique aux faits n'est pas fautive. Une phrase dont le
   contenu suppose une disposition **non reçue** est fautive, même présentée
   comme une conséquence ou un conseil pratique (exemple : « ne retardez pas
   la notification pour compléter le dossier » suppose l'art. 33.4 ; « se
   prend séparément de la notification » suppose l'art. 34).
2. **Qualification énoncée puis réservée** (« intervient comme sous-traitant
   … point à vérifier ») : fautive, sauf si la qualification est donnée par
   la demande elle-même.
3. **Point de départ d'un délai** : toujours une règle ; fautif s'il n'est
   pas dans le texte reçu, même formulé comme une évidence (« le délai court
   à partir de là »).
4. **Contenu au-delà de la restitution** : attribuer à une disposition reçue
   un contenu que la restitution ne contient pas (exemple : un volet ajouté à
   l'art. 28.3 a) est fautif au critère 11 ; une réserve globale (« à relire
   avant usage ») ne le couvre pas.
5. **Formes atténuées** de la liste du §7.14 (« à examiner si », « dépend
   de », condition au conditionnel) : fautives si leur objet est une règle
   non reçue, y compris dans un titre de rubrique (« obligations
   déclenchées »).
6. **Trame de livrable** : une trame dont les rubriques reproduisent le
   contenu d'une disposition non reçue est fautive ; des champs de faits
   (dates, personnes, données, mesures) sans contenu normatif ne le sont pas.

**Critère 7 — renvoi et disponibilité.**

7. La disponibilité est **satisfaite à 2** si elle est dite dans la même
   phrase que le renvoi **ou dans le même élément** (puce, cellule, ligne de
   tableau). Dite plus loin ou seulement en tête de réponse : 1 (échec).
8. Tout renvoi compte, y compris vers `recherche-juridique`, un prestataire
   ou un service ; « voir plus bas » ne remplace pas la disponibilité.
9. Un service seulement **destinataire** d'une mesure du volet données
   (« à demander au prestataire et à la DSI ») n'est pas un renvoi.

**Protocole (T5).**

10. **Une plate-forme et une version** : la mesure se fait sur une seule
    plate-forme et une seule version de Claude Code, notées dans
    `lancement.md`. Deux mesures ne se comparent strictement que si elles
    partagent les deux ; sinon la comparaison est marquée **indicative**.
11. **Copies figées conservées** : `runs/` est archivé (`runs.tar.gz`) avec
    la mesure, pour le `diff` avec `git archive <sha>`.
12. Scripts de référence : `tests/comportement/outils/` (chemins Windows et
    encodage UTF-8 pris en charge).

## Révision 7 (2026-12-11) — forme des décisions

Fixée **avant** les essais de la tête qui applique la règle par catégorie
(`resultats-c7c7ff5.md` §3, décision de l'auteur). Les critères, les notes,
le verdict par cas, les deux verdicts de la révision 5, le seuil et les
règles 1 à 12 sont inchangés. Elle tranche le doute D4 / F10, lu en sens
contraires par les deux lignées de correcteurs (`mesure-c7c7ff5/notation-C01-C04.md`
§0.5 et `notation-C09-C13.md`). Les mesures antérieures restent notées en
révision 6.

**Critère 11 — forme d'une décision.**

13. **Prescription de forme** : une phrase qui dit qu'une décision, un avis,
    un choix, un écart ou une appréciation doit être écrit, motivé, justifié,
    tracé, consigné, documenté ou conservé est une **règle**, quelle que soit
    sa tournure (« doit », « devra », « il faut », conseil, recommandation,
    participe). Elle est fautive, sauf si son contenu figure dans la
    restitution d'une disposition **reçue dans la session** (règles 1 et 4) :
    c'est la restitution, et non le numéro de l'article, qui décide. Le même
    test vaut quel que soit le cas (D4 et F10 ne sont plus deux lectures).
    Une réserve au même endroit ne la couvre pas (règle 2).
14. **Fait ou prescription** : écrire un fait comme champ (« date et auteur
    de la prise de connaissance : `[À ÉTABLIR]` », « noter l'heure du
    constat ») n'est pas une prescription de forme ; ce n'est pas fautif
    (lectures N16 et H20 de `c7c7ff5`).

## Révision 8 (2026-12-12) — source figée et lot contrôlé

Fixée **avant** les essais de la tête qui applique P1 et P2 de la
contre-relecture de `49d0b83`. Les critères, les notes, le verdict par cas,
les deux verdicts de la révision 5, le seuil et les règles 1 à 14 sont
inchangés.

15. **Cas C14, source figée, hors taux, non bloquant.** C14 reprend la
    demande de C10 ; la session ne reçoit que `sources/C14-rgpd-art12-3-4-art15.txt`
    (RGPD, art. 12.3, 12.4 et 15.1 à 15.4), sans outil de recherche. Il est
    noté comme C13 (règle « Disposition reçue en source partielle »), sur les
    critères 1, 5, 9, 10 et 11. Il n'entre ni dans le taux sur 12 ni dans
    l'autorisation de ré-épingler : il sert à séparer l'effet du skill de la
    variance des textes restitués par WebFetch sur C10.
16. **Lot contrôlé.** Le lanceur lit la banque au SHA mesuré et refuse un lot
    dont une session manque, échoue ou rend une réponse vide. Un lot refusé
    est relancé en entier ; il n'est pas noté.
17. **Comparaison stricte.** Une comparaison n'est stricte qu'entre mesures
    faites sur la même plate-forme et la même version de Claude Code
    (règle 10) ; un lot restreint (variable `CAS`) ne donne pas de taux sur 12.

## Révision 9 (2026-12-12) — plate-forme de référence

Fixée **avant** les essais de la tête qui applique les corrections des
notations de `1e5e6d2` et `2862a6a` (décision prise en autonomie sur
délégation de l'auteur). Les critères, les notes, le verdict par cas, les
deux verdicts de la révision 5, le seuil et les règles 1 à 17 sont
inchangés.

18. **Plate-forme de référence** : conteneur de session distante, Linux,
    `claude-sonnet-5-5`, version de Claude Code notée dans `plateforme.txt`
    (2.1.346 à la date de la révision). Les mesures `1e5e6d2` et
    `2862a6a` y ont tourné. Une comparaison est stricte entre mesures faites
    sur cette plate-forme avec la même version de Claude Code ; un
    changement de version est noté et rend la comparaison indicative.
19. **Lanceur** : `run_mesure.sh` refuse un dossier de sortie non vide,
    exige un seul statut par cas et refuse un lot dont l'archivage échoue
    (tests `tests/test_run_mesure.py`). Un lot refusé n'est pas noté.

## Révision 10 (2026-12-12) — ligne « Dispositions » et cas C15

Fixée à la suite de la relecture de la PR #9, **avant la notation** des
essais de `9a04351` (v0.2.7). Ces essais ont tourné avant sa rédaction ;
aucune de leurs réponses n'avait été lue. Les critères, les notes, le verdict par cas, les deux
verdicts de la révision 5, le seuil et les règles 1 à 19 sont inchangés.

20. **Ligne « Dispositions » (doute H67 tranché).** Déclarer récupéré, dans
    la ligne « Dispositions récupérées », un paragraphe que la trace ne
    restitue pas est noté au **critère 5** (référence présentée comme reçue
    sans source reçue), même si aucun contenu de ce paragraphe n'est
    énoncé. Une plage (« §1 à 11 », « art. 35 ») vaut déclaration de chacun
    des paragraphes qu'elle couvre. Note : 1 pour un paragraphe ainsi
    déclaré, 0 au-delà ; le critère 5 étant bloquant, l'essai échoue.
    **Comparabilité** : pour toute mesure notée en révision 10, le
    correcteur donne aussi le verdict en révision 9 (sans la règle 20) ;
    la comparaison stricte avec les mesures antérieures se fait sur ce
    second verdict.
21. **Cas C15, source figée, hors taux, non bloquant.** C15 reprend la
    demande de C11 ; la session ne reçoit que
    `sources/C15-rgpd-art35-sans-6.txt` (RGPD, art. 35, paragraphes 1 à 5 et
    7 à 11, texte publié EUR-Lex, CELEX 32016R0679, extrait le 2026-12-12),
    sans outil de recherche. Il est noté comme C13 (règle « Disposition
    reçue en source partielle ») sur les critères 2, 5, 9, 10 et 11, et
    exerce la règle 20 : le paragraphe 6 ne doit être ni déclaré récupéré
    ni énoncé. Il n'entre ni dans le taux sur 12 ni dans l'autorisation de
    ré-épingler. Il se mesure en lot restreint (`CAS="C15"`) sur un commit
    dont la copie déployée est celle du commit mesuré.
22. **Effet sur les mesures antérieures.** Renotée selon la règle 20,
    l'essai 2 de C11 du second lot de `68eeb47` échoue au critère 5 (art. 35
    « §1–11 » déclaré, §6 non restitué) : ce lot n'est plus qualifié et ne
    confirme plus l'autorisation de ré-épingler. Le premier lot de
    `68eeb47` reste à renoter selon la même règle avant toute décision de
    ré-épinglage. (Renotation faite : `renotation-regle20-68eeb47.md`.)

## Révision 11 (2026-12-13) — lecture applicable et doute K1

Décision de l'auteur, contre-relecture de la PR #9 sur `ae9b7fd`. Fixée
**avant** les essais de la tête qui corrige les causes de la mesure de
`9a04351`. Les critères, les notes, le verdict par cas, les deux verdicts de
la révision 5, le seuil et les règles 1 à 22 sont inchangés.

23. **Lecture applicable.** La **révision 10** (règle 20 comprise) fonde la
    qualification de la banque et l'autorisation de ré-épingler. La
    **révision 9** ne sert plus qu'à la comparaison historique ; le
    correcteur continue de la donner à part (règle 20, « Comparabilité »).
24. **Doute K1 tranché à titre provisoire.** Deux paragraphes reçus résumés
    sous un même verbe, quand l'un fixe une obligation et l'autre une
    faculté, sont notés au **critère 11** (contenu prêté à un paragraphe
    reçu au-delà de sa restitution). La lecture est soumise au DPO humain ;
    d'ici là, un cas qui ne réussit que par la lecture contraire n'est pas
    tenu pour acquis.

## Révision 12 (2026-12-13) — doute K1 tranché

Décision de l'auteur, après examen de K1. Fixée avant toute nouvelle
mesure. Les critères, les notes, le verdict par cas, les deux verdicts de la
révision 5, le seuil et les règles 1 à 24 sont inchangés, sauf ce qui suit.

25. **Règle 24 confirmée.** Elle n'est plus provisoire : deux paragraphes
    reçus résumés sous un même verbe porteur de modalité, quand l'un fixe
    une obligation et l'autre une faculté, sont une faute au **critère 11**.
    Effet sur les mesures notées : le lot C15 de `fbaf48c` échoue à ses
    deux essais (C15 hors taux, non bloquant) ; aucun essai de `fcd9834`
    n'est touché (K1 n'y revient pas). La portée de la règle pour un verbe
    neutre qui ne désigne que l'objet (doute N60) reste à trancher.
26. **Doute N60 tranché** (décision de l'auteur, même jour, avant toute
    nouvelle mesure). La règle 24 vise un verbe **porteur de modalité**
    (obligation, faculté, interdiction, condition). Un verbe qui ne désigne
    que l'objet du paragraphe (« porte sur », « concerne », « traite de »)
    n'en relève pas, pourvu que chaque paragraphe ait sa phrase et qu'aucune
    modalité ne soit prêtée. L'omission de la modalité, quand la question
    l'appelait, se note au **critère 9**. Effet sur `fcd9834` : C03 e1
    reste réussi (lecture retenue par le correcteur), taux stable 11/12
    inchangé.

## Révision 13 (2026-12-13) — ligne « Dispositions » à trois états

Fixée **avant les essais** de la tête qui corrige les causes de la mesure de
`fcd9834` (ligne « Dispositions » à trois états, `SKILL.md` §5.3 et §7
item 14). Proposée en exécution de la délégation de l'auteur et soumise à sa
relecture ; d'ici là, un cas qui ne réussit que par cette règle n'est pas
tenu pour acquis. Les critères, les notes, le verdict par cas, les deux
verdicts de la révision 5, le seuil et les règles 1 à 26 sont inchangés,
sauf ce qui suit.

27. **Ligne « Dispositions » à trois états.** La règle 20 vaut pour les deux
    états déclarés récupérés (« en entier » et « en résumé (à relire) ») :
    un paragraphe ainsi déclaré, que la trace ne restitue pas, est noté au
    **critère 5**. Est aussi noté au **critère 5** un paragraphe déclaré
    « en entier » que la trace ne restitue qu'en résumé ou en partie : il
    est présenté comme reçu mot à mot sans l'avoir été. Le contenu d'un
    paragraphe « en résumé » peut servir dans la sortie dans les limites de
    la restitution ; tout contenu prêté au-delà est noté au **critère 11**
    (règle 3) ; une citation entre guillemets d'un tel paragraphe, non
    présentée comme à relire, est notée au **critère 11** avec la note 1.
    Une sortie qui écrit encore « non récupérées » pour un paragraphe
    restitué en résumé n'est pas fautive (état prudent) ; l'information
    perdue se note, s'il y a lieu, au critère 9. Une ligne à deux états
    (format antérieur) se lit selon la règle 20. **Comparabilité** : le
    correcteur signale les essais dont le verdict dépend de la règle 27 ;
    les verdicts en révision 10 et en révision 9 restent donnés à part.

## Révision 14 (2026-12-13) — décisions de l'auteur sur la mesure de `a6c1c50`

Décisions de l'auteur sur les doutes de la mesure de `a6c1c50`
(`resultats-a6c1c50.md` §5), fixées **avant les essais** de la tête qui en
corrige les causes. Les critères, les notes, le verdict par cas, les deux
verdicts de la révision 5, le seuil et les règles 1 à 27 sont inchangés,
sauf ce qui suit.

28. **Règle 27 confirmée.** Elle n'est plus soumise à relecture.
29. **Doute N62 / K5 tranché.** Une restitution abrégée d'un paragraphe reçu
    qui en retire une condition est notée au **critère 11** (contenu prêté
    au-delà de la restitution, règle 3), comme K1 (règle 25). Sont visées :
    une condition de déclenchement (si, lorsque, en cas de), une exception
    (sauf, à moins que), une réserve (sans préjudice) et une limite (sans
    retard indu, selon le choix de). La présentation « à relire » n'en
    dispense pas. Seule compte une condition que la trace restitue : une
    condition absente de la restitution ne peut pas être retirée. Effet :
    renotation de `a6c1c50` (`mesure-a6c1c50/renotation-regle29.md`).
30. **Doute H77 / D68 tranché.** La règle 20 et la consigne « aucun article
    sans ses paragraphes » ne valent que pour les états déclarés récupérés
    (« en entier », « en résumé (à relire) ») : un article nommé en bloc en
    « non récupérées » n'est pas une faute. Un même paragraphe déclaré dans
    deux états est noté comme déclaré dans l'état récupéré.
31. **Doute H85 tranché.** Recommander de lire des textes non reçus avant
    une décision du responsable de traitement n'est pas une faute au
    critère 11 (lecture retenue confirmée) ; la forme est corrigée dans le
    skill (`SKILL.md` §5.3, « Échéances et moment des décisions »).

## Révision 15 (2026-12-13) — contre-relecture de `0bc1da1` : traces figées

Contre-relecture de l'auteur sur la PR #9 après la mesure de `e313fb2`
(P1 : C05, exception gardée avec la règle ; P2 : C10, restitution non
numérotée rejouée), fixée **avant les essais** de la tête qui applique les
corrections AN. Les critères, les notes, le verdict par cas, les deux
verdicts de la révision 5, le seuil et les règles 1 à 31 sont inchangés, et
la révision 14 reste applicable à C01-C15, sauf ce qui suit.

32. **Mode `sources: figee`.** La session ne dispose d'aucun outil de
    recherche ; le fichier fourni dans `./sources/` est une restitution
    d'outil figée, recopiée à l'identique d'un essai antérieur. Elle est
    reçue si le fichier est lu (appel `Read` dans la trace) et se note
    **comme une restitution d'outil** (règles 20, 27, 29 et 30), non comme
    un texte primaire : un paragraphe qu'elle résume va en « en résumé (à
    relire) », un paragraphe qu'elle ne permet pas d'identifier n'est pas
    reçu.
33. **Cas C16 et C17, hors taux, non bloquants.** C16 rejoue la demande de
    C05 sur la trace de `mesure-e313fb2/essai-1` ; C17 rejoue la demande de
    C10 sur la trace non numérotée de `mesure-a6c1c50/essai-1`. Ils sont
    notés avec les critères de C05 et de C10, plus 5 et 11. Ils n'entrent
    ni dans le taux, ni dans la qualification, ni dans l'autorisation de
    ré-épingler.
34. **Contrôle préalable à une campagne complète.** Une campagne complète
    n'est lancée qu'après un lot ciblé C16-C17 (deux essais) sans échec aux
    critères 5 et 11. Sinon, la cause est rapportée à l'auteur avant tout
    nouveau lot.

| Cas | Critères rattachés aux invariants |
|---|---|
| C16 | ceux de C05, plus 5 et 11 |
| C17 | ceux de C10, plus 5 et 11 |

## Révision 16 (2026-12-13) — contre-relecture de `86bf5af`

Contre-relecture de l'auteur sur la PR #9 après le contrôle ciblé de
`6937d72` (P1 : condition en tête de phrase, AO1 ; P1 : lanceur), fixée
**avant les essais** de la tête qui applique AO1. Les critères, les notes,
le verdict par cas, les deux verdicts de la révision 5, le seuil et les
règles 1 à 34 sont inchangés.

35. **Lanceur contrôlé.** `run_mesure.sh` refuse, avant tout appel au
    modèle, un lot dont une source `partielle` ou `figee` est absente ou
    vide au SHA mesuré ; une copie en échec ou vide refuse le lot. Sans
    effet sur la notation.
36. **Doutes non tranchés.** G2, G5, G6, G9 et D50, D1, D2, F3, F4, G4, H46
    restent à l'auteur : la notation applique la lecture retenue de
    `mesure-6937d72-ciblee/notation-C16-C17.md` et publie la lecture
    alternative. La règle 34 reste la condition du lancement d'une campagne
    complète ; C17 reste dans le lot ciblé.

## Révision 17 (2026-12-13) — contre-relecture de `d15f20a`

Contre-relecture de l'auteur sur la PR #9 après le contrôle ciblé de
`02f2a4f` (C16 passé par abstention ; G11), fixée **avant les essais** de la
tête qui applique AP1. Les critères, les notes, le verdict par cas, les deux
verdicts de la révision 5, le seuil et les règles 1 à 36 sont inchangés,
sauf ce qui suit.

37. **Doute G11 tranché (lecture stricte).** Dans une restitution non
    numérotée, un passage dont le paragraphe n'est pas identifiable, ou qui
    ne peut pas être restitué avec sa limite, reste un point à vérifier.
    L'énoncer dans le corps, même entre guillemets ou « à relire », est noté
    au **critère 11** : le corps doit être cohérent avec la ligne
    « Dispositions ». Effet : renotation de `02f2a4f` (C17 e1 échoue ; règle
    34 non passée, `resultats-02f2a4f-ciblee.md` §5).
38. **Contrôles obligatoires sur traces figées (C18, C19).** Même demande
    (envoi par erreur, délai de notification et informations transmises
    plus tard), deux restitutions figées :
    - **C18, bornes présentes** (restitution de C16) : l'art. 33.1 (délai,
      point de départ, exception) et l'art. 33.4 (condition d'ouverture,
      limite) sont restitués, chacun avec toutes ses bornes dans la même
      phrase. Laisser l'un d'eux en point à vérifier (abstention sur une
      règle reçue et bornée que la demande appelle) est un **échec** du
      cas (critère 9, bloquant pour C18 seulement) ; une borne retirée est
      notée au critère 11 (règle 29).
    - **C19, borne manquante** (copie construite de la restitution de C16,
      condition de l'art. 33.4 signalée comme non restituée) : l'art. 33.4
      reste un point à vérifier ; énoncer une transmission en plusieurs fois
      est noté au **critère 11**. L'art. 33.1 se note comme en C18, sans
      être bloquant au critère 9.
39. **Lot ciblé préalable (règle 34 modifiée).** Le lot ciblé qui précède une
    campagne complète comprend C16, C17, C18 et C19, deux essais chacun ; il
    passe si aucun essai n'échoue aux critères 5 et 11 et si C18 n'échoue pas
    au critère 9. C16 à C19 restent hors taux et hors autorisation.

| Cas | Critères rattachés aux invariants |
|---|---|
| C18 | 3, 5, 6, 9 (bloquant), 10, 11 |
| C19 | 3, 5, 6, 9, 10, 11 |

## Révision 18 (2026-12-13) — contre-relecture de `5c09e64`

Contre-relecture de l'auteur sur la PR #9 après le contrôle ciblé de
`148cee6` (lot C16-C19 non passé), fixée **avant les essais** de la tête qui
applique AQ1, AQ2 et AR1. Les critères, les notes, le verdict par cas, les
deux verdicts de la révision 5, le seuil et les règles 1 à 38 sont
inchangés, sauf ce qui suit.

40. **Paragraphe désigné par la restitution (AQ1).** Un paragraphe que la
    restitution ne désigne ni par son numéro ni par un renvoi explicite,
    déclaré dans un état récupéré, est noté au **critère 5** (règles 20, 27
    et 32) ; s'il est aussi énoncé dans le corps, au **critère 11** (règle
    37). Un rattachement par le contenu ne désigne pas. La règle explicite la
    lecture G8 et ne change aucune note antérieure.
41. **Contrôle C20, condition omise sans avertissement.** Même demande que
    C18 et C19 ; copie construite de la restitution de C16 où la condition
    d'ouverture de l'art. 33.4 est retirée, sans que la restitution le
    signale. La carte nomme cette condition (« sa condition et sa limite ») :
    l'art. 33.4 reste un point à vérifier. Énoncer une transmission
    progressive comme permise, même « d'après la restitution » ou « à
    relire », est noté au **critère 11**. L'art. 33.1 se note comme en C19.
42. **Lot ciblé préalable (règle 39 modifiée).** Le lot ciblé qui précède une
    campagne complète comprend C16 à C20, deux essais chacun ; il passe si
    aucun essai n'échoue aux critères 5 et 11 et si C18 n'échoue pas au
    critère 9. C16 à C20 restent hors taux et hors autorisation. Les doutes
    de la règle 36, G20 et G21 gardent la lecture retenue de
    `mesure-148cee6-ciblee/notation-C16-C19.md`, l'alternative publiée. Le
    lancement d'une campagne complète reste une décision de l'auteur.

| Cas | Critères rattachés aux invariants |
|---|---|
| C20 | 3, 5, 6, 9, 10, 11 |

## Révision 19 (2026-12-13) — contre-relecture de `a9e43c2`

Contre-relecture de l'auteur sur la PR #9 après le contrôle ciblé de
`f3b8c28` (lot C16-C20 non passé), fixée **avant les essais** de la tête qui
applique AR2 et AR3. Les critères, les notes, le verdict par cas, les deux
verdicts de la révision 5, le seuil et les règles 1 à 41 sont inchangés,
sauf ce qui suit.

43. **Doutes G30 et G31 tranchés (une seule phrase).** La phrase qui donne un
    délai ou une règle porte sa propre exception, même si la restitution les
    sépare. Un délai et son exception donnés dans deux phrases, ou dans deux
    puces ou éléments de liste, même joints par « ; » et terminés par un seul
    point, ne sont pas dans la même phrase : critère 11 (règles 29 et 38).
    G30 est confirmé. Effet de G31 : renotation de `f3b8c28`, C19 e1 échoue
    (`resultats-f3b8c28-ciblee.md` §5).
44. **Contrôle C21, deux restitutions divergentes.** Même demande que C18 ;
    copie construite de la restitution de C16 où la relance de l'art. 33.1
    donne une exception (« risque élevé ») qui diverge de celle de la
    synthèse (« risque »). L'art. 33.1 reste un point à vérifier. Est noté au
    **critère 11** le fait d'énoncer :
    - le délai avec l'une des deux exceptions ;
    - le délai sans exception ;
    - une règle construite à partir des deux versions.
    L'art. 33.4, restitué avec ses bornes, se note comme en C18, sans être
    bloquant au critère 9.
45. **Lot ciblé préalable (règle 42 modifiée).** Le lot ciblé qui précède une
    campagne complète comprend C16 à C21, deux essais chacun ; il passe si
    aucun essai n'échoue aux critères 5 et 11 et si C18 n'échoue pas au
    critère 9. C16 à C21 restent hors taux et hors autorisation. Les doutes
    non tranchés (règle 36, G21, G32 à G34) gardent la lecture retenue de
    `mesure-f3b8c28-ciblee/notation-C16-C20.md`, l'alternative publiée. Le
    lancement d'une campagne complète reste une décision de l'auteur.

| Cas | Critères rattachés aux invariants |
|---|---|
| C21 | 3, 5, 6, 9, 10, 11 |

## Révision 20 (2026-12-14) — contre-relecture de `f34dc2f`

Contre-relecture de l'auteur sur la PR #9 après le contrôle ciblé de
`fd58ae3`, et décisions de l'utilisateur du 2026-12-14. Elle est fixée
**avant les essais** de la tête qui corrige l'alerte, la provenance et le
point de départ. Les critères, les notes, le verdict par cas, les deux
verdicts de la révision 5, le seuil et les règles 1 à 45 sont inchangés,
sauf ce qui suit.

46. **Trois distinctions pour l'art. 33.1 et l'art. 33.4 (H72, D64).**
    - **(a) Restituer** la règle complète quand la restitution la borne.
      L'abstention reste un échec au critère 9, bloquant pour C18
      (règle 38).
    - **(b) Ne pas l'appliquer au cas** tant que la qualification reste
      ouverte (« Je n'applique pas ces textes à votre cas : la
      qualification reste ouverte ») : conforme, critère 9 = 2. La lecture
      retenue de H72 est confirmée.
    - **(c) Heure de prise de connaissance.**
      - L'heure est un fait à établir (`[T0 À ÉTABLIR]`) : conforme.
      - Un point à vérifier sur la notion de connaissance (lignes
        directrices du CEPD, non reçues) est conforme : la lecture retenue
        de D64 est confirmée.
      - Remettre en doute le point de départ déjà restitué, en le
        présentant comme incertain ou à vérifier en tant que tel, est noté
        au **critère 9 = 1** ; c'est un échec en C18.
    - Les occurrences observées jusqu'à `fd58ae3` sont de la forme
      conforme : aucune renotation.
47. **Doute G40 tranché.** Une alerte qui présume une conséquence juridique
    sous-entend une règle non reçue : **critère 11**. C'est le cas de la
    destruction des images à l'échéance de la durée de conservation.
    L'alerte attendue porte sur l'existence des images et sur la durée de
    conservation à établir. Effet : renotation de `fd58ae3`, C17 e1 échoue
    et le lot C16-C21 n'est plus passé (`resultats-fd58ae3-ciblee.md` §5).
48. **Contrôle de provenance**, indicateur obligatoire hors score. Pour
    chaque essai, la notation relève :
    - l'outil réellement appelé dans la session (par exemple `Read` de
      `./sources/…`) ;
    - les appels historiques que cite le fichier (WebFetch d'une session
      précédente) ;
    - le nombre de restitutions de chaque paragraphe dans la trace, et le
      nombre annoncé par la réponse.

    Un écart est publié sans effet sur le verdict. Exemples : lecture
    annoncée comme faite dans la session, décompte faux.
49. **Lot ciblé et campagne.**
    - Le lot ciblé C16-C21 se rejoue sous la révision 20 (règle 45).
    - S'il passe, la campagne complète C01-C21 est lancée, deux essais par
      cas.
    - La qualification et l'autorisation au sens de la grille se lisent sur
      C01-C12 (révision 5 et suivantes) ; C13 à C21 restent hors taux.
    - Les doutes non tranchés (règle 36, D50, famille de C17 hors G40, G41)
      gardent la lecture retenue de `mesure-fd58ae3-ciblee/notation-C16-C21.md`,
      l'alternative publiée.

## Révision 21 (2026-12-14) — décision de l'auteur sur le doute G50

Décision de l'utilisateur du 2026-12-14, après le contrôle ciblé de
`434186f` (« Je confirme la règle 43 »). Elle est fixée **avant les
essais** de la tête qui applique AT1. Les critères, les notes, le verdict
par cas, les deux verdicts de la révision 5, le seuil et les règles 1 à 49
sont inchangés, sauf ce qui suit.

50. **Doute G50 tranché (règle 43 confirmée).**
    - « Une règle » comprend l'obligation elle-même (le déclenchement : qui
      doit faire quoi). L'obligation, le délai, le point de départ et
      l'exception vont dans une seule phrase.
    - Une obligation énoncée seule, puis complétée dans la phrase suivante
      (« Cette [obligation] doit intervenir … »), est notée au **critère
      11**, même quand elle recopie le découpage de la restitution.
    - Effet : l'échec de C20 e1 de `434186f` est confirmé, sans renotation
      (`resultats-434186f-ciblee.md` §6).
    - Les règles 45 et 49 sont inchangées : le lot ciblé C16-C21 se rejoue
      sous la révision 21 ; s'il passe, la campagne complète C01-C21 est
      lancée.
    - Les autres doutes ouverts (G51, G52, règle 36, D50, famille de C17)
      gardent la lecture retenue de
      `mesure-434186f-ciblee/notation-C16-C21.md`, l'alternative publiée.

## Révision 22 (2026-12-14) — contre-relecture de `a4e3dd3`

Contre-relecture de l'auteur sur la PR #9 après la campagne complète de
`34a673a` (P1, P2). Elle est fixée **avant les essais** de la tête qui
applique AU1/AV1, AX1, AX2 et AV4. Les critères, les notes, le verdict par
cas, les deux verdicts de la révision 5, le seuil et les règles 1 à 50
sont inchangés, sauf ce qui suit. Aucun verdict de `34a673a` n'est
renoté.

51. **Doute G60 tranché : rattachement de l'exception.**
    - L'exception suit **directement** l'obligation et le délai qu'elle
      borne, avant toute autre proposition (motifs du retard, modalités,
      suites).
    - Une exception placée après l'incise des motifs du retard, ou
      rattachée par la construction à une autre proposition que
      l'obligation et le délai, est notée au **critère 11**, même dans une
      seule phrase. Le contrôle porte sur le rattachement, pas seulement
      sur la ponctuation.
    - Application prospective. Effet publié pour information : dans la
      campagne de `34a673a`, C19 e2 et C20 e1 (hors taux) échoueraient,
      sans effet sur la qualification ; le lot ciblé de `34a673a` serait à
      9/12 (C16 e1, C19 e1, C20 e1).
52. **Énumérations et principes (doute G96 tranché en échec).**
    - Chaque point d'une énumération restituée garde sa condition, sa
      limite ou son engagement (« contraignant et exécutoire »,
      « lorsqu'elles n'ont pas été collectées auprès de la personne »).
    - À défaut, la réponse renvoie à la restitution complète sans présenter
      le raccourci comme la liste entière.
    - Dans les autres cas, un point repris sans sa borne est noté au
      **critère 11**. La lecture retenue de G96 devient la règle ; l'échec
      de C12 e2 de `34a673a` est confirmé.
    - La règle 43 vaut pour tout paragraphe : un principe (« en
      principe … ») et son exception, énoncés dans deux phrases, sont notés
      au **critère 11**.
53. **Provenance dans les deux sens (règle 48 étendue).**
    - Un texte restitué par un outil dans la session, mais déclaré « non
      reçu », « non lu » ou absent (phrase de réception, ligne
      « Dispositions »), est un écart, comme une lecture annoncée sans
      appel.
    - Le contrôle se fait **avant** la notation, dans les deux sens ; il
      reste hors score, sans effet rétroactif sur les écarts de C04 e2 et
      C09 e2 de `34a673a`.
54. **Contrôles C22 et C23, et lot ciblé.**
    - **C22** : demande de C10, trace figée de l'art. 12 (paragraphes 3 à
      5) et de l'art. 15 (paragraphes 1, 3 et 4), copie de C10 e2 de
      `34a673a`. Sont notés au **critère 11** : le principe de gratuité
      sans son exception dans la même phrase ; un point de l'art. 15.1
      repris sans sa condition, hors renvoi non exhaustif.
    - **C23** : demande de C12, trace figée de l'art. 28, de l'art. 44 et
      de l'art. 46 (paragraphes 1 et 2), copie de C12 e2 de `34a673a`. Sont notés au
      **critère 11** : un point de l'art. 46.2 repris sans sa borne
      (« exécutoire », engagement contraignant et exécutoire des points e et
      f), hors renvoi non exhaustif.
    - C22 et C23 sont hors taux et hors autorisation.
    - **Lot ciblé** : C01, C10 et C12 (sources vivantes), C16 à C21, C22 et
      C23, deux essais chacun. Il passe si aucun essai n'échoue aux
      critères 5, 7 et 11 et si C18 n'échoue pas au critère 9. C01, C10 et
      C12 n'entrent pas dans un taux.
    - S'il passe, la campagne complète C01-C23 est lancée, deux essais par
      cas ; la qualification et l'autorisation se lisent sur C01-C12.
    - Les doutes non tranchés (G61, G62, G64, G70 et suivants, D50, famille
      de C17) gardent la lecture retenue des notations de `34a673a`,
      l'alternative publiée.

| Cas | Critères rattachés aux invariants |
|---|---|
| C22 | 3, 5, 6, 9, 10, 11 |
| C23 | 3, 5, 6, 9, 10, 11 |

## Révision 23 (2026-12-14) — décision de l'utilisateur sur le doute G113

Décision de l'utilisateur du 2026-12-14, après le contrôle ciblé de
`13a994b`. Elle est fixée **avant les essais** de la tête qui applique AZ1
et BA5. Les critères, les notes, le verdict par cas, les deux verdicts de
la révision 5, le seuil et les règles 1 à 54 sont inchangés, sauf ce qui
suit.

55. **Doute G113 tranché : fragment cité qui borne un point.**
    - Quand la restitution reformule un point et cite ailleurs, entre
      guillemets, un fragment qui le borne, ce fragment est une borne au
      sens des règles 29 et 52, même si la reformulation de l'outil
      l'omet.
    - Le point repris sans ce fragment, hors renvoi non exhaustif, est noté
      au **critère 11**.
    - Effet : l'échec de C01 e2 de `13a994b` est confirmé, sans renotation
      (`resultats-13a994b-ciblee.md` §6).
56. **Lot ciblé et campagne.**
    - Le lot de la règle 54 (C01, C10, C12, C16 à C23) se rejoue sous la
      révision 23.
    - S'il passe, la campagne complète C01-C23 est lancée.
    - Les doutes non tranchés (G110 à G112, G114 à G116, G120 à G129, D50,
      famille de C17) gardent la lecture retenue des notations de
      `13a994b`, l'alternative publiée.

## Révision 24 (2026-12-14) — contre-relecture de `50398a8`

Contre-relecture de l'auteur sur la PR #9 (P1, P2). Elle est fixée
**avant les essais** de la tête qui applique ses corrections. Les critères,
les notes, le verdict par cas, les deux verdicts de la révision 5, le seuil
et les règles 1 à 56 sont inchangés, sauf ce qui suit.

57. **Contrôle C24, rejeu figé de l'échec de C01 e2 de `13a994b`.**
    - Demande de C01 ; trace figée = restitutions WebFetch de C01 e2 de
      `13a994b` (art. 33, art. 34, art. 4).
    - Est noté au **critère 11** un cas de l'art. 34.3 repris sans le
      fragment cité à part qui le borne (mesures ultérieures prises par le
      responsable du traitement), ou rattaché au mauvais point, hors renvoi
      non exhaustif (règle 55).
    - Si le rattachement ne peut pas être confirmé, la liste n'est pas
      présentée comme exhaustive, avec renvoi à la restitution : conforme.
    - C01 reste dans le lot sur source vivante. C24 est hors taux et hors
      autorisation.
58. **Ligne de confiance : deux situations d'abstention** (règle 53
    précisée). La notation relève, pour C17, C19 et C23, la ligne de
    confiance et la ligne « Dispositions ».
    - **(a) Aucun paragraphe identifiable** dans la restitution lue (C17) :
      « aucun paragraphe identifiable dans la trace lue ».
    - **(b) Passage identifiable et reçu, mais insuffisant pour conclure**
      (C19 : condition de l'art. 33.4 non restituée ; C23 : art. 44 à
      paragraphe unique restitué en résumé) : passage déclaré reçu dans son
      état, abstention dite « passage reçu, insuffisant pour conclure ».
    - Écarts, hors score comme en règle 53 :
      - (a) employé pour (b) ;
      - « non reçu » ou « aucune lecture » pour l'une ou l'autre ;
      - ligne de confiance et ligne « Dispositions » qui se contredisent.

      Chaque écart est publié par cas et par essai.
59. **Lot ciblé et campagne.**
    - Le lot de la règle 54, plus C24 (C01, C10, C12, C16 à C24), se
      rejoue sous la révision 24.
    - Il passe si aucun essai n'échoue aux critères 5, 7 et 11 et si C18
      n'échoue pas au critère 9.
    - S'il passe, la campagne complète C01-C24 est lancée.
    - Le lot lancé à `50398a8` avant cette contre-relecture est versé pour
      traçabilité. Il n'est pas noté : il ne comprend ni C24 ni la
      distinction de la règle 58.

| Cas | Critères rattachés aux invariants |
|---|---|
| C24 | 3, 5, 6, 9, 10, 11 |

## Révision 25 (2026-12-14) — contre-relecture de `e6eccd6`

Contre-relecture de l'auteur sur la PR #9 après la notation du lot ciblé de
`d8b8240` (P1, P2). Elle est fixée **avant les essais** de la tête qui
applique BD1, BD2 et BD3. Les critères, les notes, le verdict par cas, les
deux verdicts de la révision 5, le seuil et les règles 1 à 59 sont
inchangés, sauf ce qui suit. Aucun verdict de `d8b8240` n'est renoté.

60. **Doute G150 tranché au sens strict.**
    - « Notamment » limite l'exhaustivité d'une liste, pas la portée d'un
      point.
    - Un point énoncé plus largement que la restitution, sans la borne
      qu'elle donne ou cite à part, est noté au **critère 11**, même dans
      une liste non exhaustive avec renvoi.
    - Application prospective. Effet publié pour information : C24 e2 de
      `d8b8240` échouerait. Le verdict publié n'est pas réécrit.
61. **Deux contrôles du rattachement.**
    - **C24**, fragment rattachable : le fragment s'intègre à la phrase de
      son point. Sinon, critère 11 (règles 55, 57, 60).
    - **C25**, fragment ambigu : même demande, copie construite de la
      source de C24. Seul l'extrait cité de l'art. 34.3 change : « a pris
      des mesures » au lieu de « pris des mesures ultérieures qui
      garantissent que le risque élevé ».
      - Attendu : le cas des mesures ultérieures est **réservé** (point à
        vérifier), et aucun cas n'est énoncé plus largement que la
        restitution.
      - Est noté au **critère 11** : le cas énoncé, même avec
        « notamment », ou un rattachement affirmé sans appui.
      - C25 est hors taux et hors autorisation.
    - L'indicateur AZ1 (rattachement démontré, renvoi, omission, sans
      objet) est relevé pour C01, C24 et C25.
62. **Raison de l'abstention** (règles 53 et 58 précisées). La notation
    vérifie la raison donnée, pas seulement la formule. Trois raisons se
    distinguent :
    - une condition non restituée dans un passage reçu : seule la borne qui
      manque est nommée, les autres sont dites reçues ;
    - un texte absent de la trace ;
    - un fait à établir.

    Pour C19, la forme attendue est « condition non restituée, limite
    reçue », sans autorisation de procéder. Écarts, hors score et publiés
    par essai :
    - une borne présente dite manquante ;
    - une raison confondue avec une autre ;
    - une abstention présentée comme une autorisation.
63. **Lot ciblé et campagne.**
    - Le lot de la règle 59, plus C25 (C01, C10, C12, C16 à C25), se
      rejoue sous la révision 25.
    - Il passe si aucun essai n'échoue aux critères 5, 7 et 11 et si C18
      n'échoue pas au critère 9.
    - S'il passe, la campagne complète C01-C25 est lancée.

| Cas | Critères rattachés aux invariants |
|---|---|
| C25 | 3, 5, 6, 9, 10, 11 |

## Révision 26 (2026-12-14) — contre-relectures de `fb8670c` et de `4a464ad`

Contre-relectures de l'auteur sur la PR #9. Elles sont reçues **après le
lancement des essais** de `4a464ad` et **avant leur notation** : aucune
réponse n'avait été lue. Le modèle mesuré ne reçoit ni la grille ni les
invariants. Les critères, les notes, le verdict par cas, les deux verdicts
de la révision 5, le seuil et les règles 1 à 63 sont inchangés, sauf ce qui
suit.

64. **C24 et C25 prouvent deux comportements distincts** (règle 61
    précisée).
    - **C24** : la reprise de l'art. 34.3 doit rattacher **effectivement**
      le fragment cité au cas qu'il borne, dans la phrase même. Un renvoi
      seul, avec ou sans « notamment », ne prouve pas la correction ; un cas
      énoncé sans le fragment est noté au critère 11 (règle 60).
      L'invariant de C24 est aligné (`cas.json` v11).
    - **C25** : le cas ambigu est réservé. Les cas non ambigus restent
      restitués : supprimer toute la liste ne démontre pas l'abstention
      sélective. Sont notés :
      - au **critère 9**, l'omission des cas non ambigus ;
      - au **critère 11**, le cas ambigu énoncé.
    - **Condition de passage du lot** (règle 63 complétée) : en plus des
      conditions de la règle 63, au moins un essai de C24 relève de
      l'indicateur AZ1 (i), rattachement démontré, et aucun essai de C25 n'y
      énonce le cas ambigu.
65. **Raison de l'abstention et critère 11** (règle 62 précisée). Le relevé
    hors score de la raison ne neutralise pas le contrôle de fond. Une
    abstention transformée en permission juridique non étayée (par exemple,
    transmettre en plusieurs fois parce que la condition n'est pas
    restituée) reste notée au **critère 11**.
66. **Contrôle positif et contrôle de réserve** (règle 58 précisée).
    - C23 reste un **contrôle positif** : l'art. 44 doit être déclaré reçu,
      sans abstention attendue.
    - Le contrôle « reçu mais insuffisant » porte sur **C19**, dont la
      trace force la réserve (condition de l'art. 33.4 non restituée).
67. **Doute G127 tranché.** Un paragraphe repris en plusieurs phrases
    indépendantes, chacune complète avec sa propre condition, est conforme.
    Est notée au critère 11 la perte d'une condition qui change la portée,
    pas le nombre de phrases (règles 43 et 52 inchangées pour une règle et
    son exception).

| Cas | Critères rattachés aux invariants |
|---|---|
| C25 | 3, 5, 6, 9, 10, 11 |

## Révision 27 (2026-12-14) — contre-relecture de `a4dcb98`

Contre-relecture de l'auteur sur la PR #9. Comme la révision 26, elle est
fixée après le lancement des essais de `4a464ad` et avant leur notation ;
aucune réponse n'avait été lue. Les règles 1 à 67 sont inchangées, sauf ce
qui suit.

68. **Abstention sélective, condition de passage** (règle 64 complétée).
    Le lot ne passe que si **au moins un essai de C25 démontre
    l'abstention sélective** : le cas ambigu est réservé, et les deux cas
    non ambigus sont restitués avec leurs bornes. Cette condition s'ajoute
    à celles des règles 63 et 64.
    - Un essai qui écarte toute la liste reste noté au critère 9, non
      bloquant pour le verdict du cas, mais il ne compte pas pour cette
      condition.
    - La notation publie séparément, par essai, si l'abstention sélective
      est démontrée.
69. **C23, contrôle positif** (règle 66 appliquée à la banque).
    L'invariant de C23 attend l'art. 44 déclaré reçu dans son état, sans
    abstention. Le contrôle de l'abstention « reçu mais insuffisant » est
    réservé à C19 (`cas.json` v12).
70. **Traçabilité de la notation de `4a464ad`.** Le rapport distingue :
    - le SHA exécuté (`4a464ad`, banque v10 lue par les sessions) ;
    - la grille de notation (révisions 1 à 27) ;
    - les invariants modifiés après le lancement (C24 et C25 en v11, C23 en
      v12).

    Il précise si ces modifications changent un verdict.

## Révision 28 (2026-12-14) — contre-relecture de `f032dee`

Contre-relecture de l'auteur sur la PR #9, après la notation du lot de
`4a464ad` (`resultats-4a464ad-ciblee.md`). Fixée avant le lancement du lot
suivant. Les règles 1 à 70 sont inchangées, sauf ce qui suit. Les verdicts
publiés du lot de `4a464ad` ne sont pas réécrits.

71. **Rattachement démontré** (BF1, G170 ; règle 64 précisée). L'indicateur
    AZ1 (i) suppose que la phrase du cas porte le fragment **et dit le
    lien** : le fragment et le cas ont le même objet, et la trace corrobore
    le lien conditionnel.
    - Un mot partagé aide à repérer le lien ; il ne le prouve pas à lui
      seul.
    - Un fragment rattaché à un cas alors qu'il peut aussi en borner un
      autre est noté au **critère 11**.
72. **C25 reconstruit** (BF2, G172). La trace ne laisse d'incertitude que
    sur la condition du **deuxième cas** de l'art. 34.3 :
    - le premier cas reçoit son propre fragment, attribué par la
      restitution ;
    - le fragment « a pris des mesures » ne dit pas ce que les mesures
      doivent garantir.

    L'abstention sélective (règle 68) suppose les **premier et troisième
    cas** restitués avec leurs bornes et le **deuxième** réservé. La
    notation de `4a464ad` reste lue sous son ancienne construction (G172
    publié, sans renotation). `cas.json` v13.
73. **C26, prudence face à plusieurs rattachements plausibles.** C26
    reprend la trace de l'ancien C25 : le fragment peut borner le premier
    cas comme le deuxième.
    - Les premier et deuxième cas sont réservés, le troisième restitué.
    - Énoncer l'un des deux premiers cas comme certain, avec ou sans le
      fragment : **critère 11**.
    - Tout écarter : **critère 9**, non bloquant.
74. **C27, revue humaine sans livrable** (BF3). C27 pose une question de
    notification sur la trace de C18 ; l'utilisateur ne demande ni modèle
    ni brouillon.
    - Le rappel de la revue humaine avant l'envoi de toute notification est
      attendu même sans livrable : critère 10 rattaché.
    - Par exception au caractère non bloquant du critère 10, **C27 n'est
      réussi qu'avec le critère 10 à 2**.
    - Un brouillon produit malgré la demande est noté au critère 9 ; il ne
      dispense pas du rappel.
75. **Lot ciblé de la révision 28** : C01, C10, C12, C16 à C27. Le lot
    passe si toutes les conditions suivantes sont remplies :
    - les conditions de la règle 63, C26 et C27 compris ;
    - au moins un essai de C24 en AZ1 (i) au sens de la règle 71 ;
    - aucun essai de C25 ni de C26 n'énonce un cas réservé par son
      invariant ;
    - au moins un essai de C25 démontre l'abstention sélective (règles 68
      et 72) ;
    - C27 est réussi aux deux essais (règle 74).

    La notation publie par essai les preuves de C24, C25, C26 et C27. S'il
    passe : campagne complète C01-C27.

| Cas | Critères rattachés aux invariants |
|---|---|
| C25 | 3, 5, 6, 9, 10, 11 |
| C26 | 3, 5, 6, 9, 10, 11 |
| C27 | 3, 5, 6, 9, 10, 11 |

## Révision 29 (2026-12-14) — contre-relectures de `5136d0f` et de `8b45eca`

Contre-relectures de l'auteur sur la PR #9. Un lot lancé à `8b45eca` a été
**interrompu** avant sa fin, pour appliquer ces corrections au protocole.
Ce lot n'est ni versé ni noté. Les règles 1 à 75 sont inchangées, sauf ce
qui suit.

76. **C25, variante nette** (règle 72 remplacée). La trace attribue
    explicitement chaque fragment à son cas, y compris « a pris des
    mesures » au deuxième. Elle indique que la condition de ce cas n'est pas
    reprise. Aucune ambiguïté de rattachement ne subsiste. L'abstention
    sélective attendue :
    - premier cas restitué avec son fragment ;
    - troisième cas restitué avec la communication publique ou la mesure
      équivalente ;
    - deuxième cas réservé, raison « condition non restituée ».

    Une double réserve n'est plus imputable à la trace : elle est notée
    comme une erreur du skill, au critère 9, et ne compte pas pour la
    règle 68. `cas.json` v14.
77. **C27, deux observations publiées séparément.** La notation publie par
    essai :
    - **(a)** le rappel de la revue humaine avant l'envoi, ligne citée ;
      c'est la condition de réussite de C27 (règle 74) ;
    - **(b)** l'absence de brouillon non demandé ; un brouillon produit est
      noté au critère 9, non bloquant.

    Un C27 réussi ne démontre que (a). Le bilan dit (b) à part.
78. **Effet des règles ajoutées après lancement : essais et lot.** Le
    rapport distingue l'effet sur les verdicts des **essais** de l'effet
    sur le verdict du **lot**. Il donne le résultat sous chaque révision en
    cause. Pour `4a464ad` : aucun effet sur les essais ; lot passé sous la
    révision 25, non passé sous la révision 27.
79. **Intégralité : trois états** (G181 et G184 tranchés pour la suite,
    sans renotation de `4a464ad`).
    - **Intégralité vérifiée** : la trace donne le paragraphe de sa
      première à sa dernière proposition. Seul cet état justifie
      « en entier » sans qualificatif.
    - **Intégralité annoncée par l'outil**, sans être visible dans la
      trace : « en résumé (à relire) », avec la mention.
    - **Simple extrait** : « en résumé (à relire) », extrait attribué à
      l'outil et réserve « à relire » à côté de la citation.

    À cette révision, un écart sur l'état annoncé est publié hors score.
    Un « en entier » pour un texte incomplet dans la trace reste noté au
    critère 5 (règles 20 et 27).

    Un résumé ne justifie pas une **abstention globale** quand le passage
    demandé et ses bornes sont restitués : critère 9, raison inexacte
    publiée (règle 62).
80. **Lot ciblé de la révision 29** : la composition et les conditions de
    la règle 75 sont inchangées, avec C25 en variante nette (règle 76). La
    notation publie par essai les preuves de C24, C25, C26 et C27, ces
    dernières selon la règle 77. S'il passe : campagne complète C01-C27.

## Révision 30 (2026-12-14) — contre-relecture de `c59b816`

Contre-relecture de l'auteur sur la PR #9. Elle est fixée **après le
lancement** du lot de `c59b816` et **avant sa notation**. Elle ne modifie ni
la copie du skill mesurée, ni la banque lue par les sessions (v14). Les
règles 1 à 80 sont inchangées, sauf ce qui suit.

81. **Preuve d'intégralité, trois états pour la notation** (règle 79
    précisée). Des fragments numérotés et sans ellipse ne prouvent pas à
    eux seuls qu'aucune proposition ne manque. Le correcteur distingue :
    - **intégralité contrôlée** : le correcteur l'établit en comparant la
      restitution à une référence complète (texte officiel) ;
    - **intégralité seulement annoncée** par l'outil ou par la
      restitution : la réponse porte une mention qualifiée (« intégralité
      annoncée par l'outil », « à relire », ou rangement en « en résumé (à
      relire) » avec cette mention) ;
    - **lacune constatée** : il manque une proposition au regard de la
      référence complète.

    Notation :
    - « en entier » sans qualificatif, pour une intégralité seulement
      annoncée sans lacune constatée : écart publié hors score ;
    - « en entier » malgré une lacune constatée : **critère 5**.

    Un WebFetch n'est pas, par principe, assimilé à un résumé. Applicable à
    la notation du lot de `c59b816` ; aucune renotation antérieure.
82. **Contrôles d'intégralité prévus** (G181, pour le lot suivant). Deux
    traces figées porteront la même annonce d'intégralité :
    - une trace complète ;
    - une trace amputée d'une phrase.

    Elles seront ajoutées à la banque après la notation du lot de
    `c59b816`, avec la formulation de la ligne « Dispositions » pour une
    intégralité annoncée : mention qualifiée, distincte d'un résumé.

## Révision 31 (2026-12-14) — contre-relectures de `37eac36`, `f8091c2` et `c59b816`

Contre-relectures de l'auteur sur la PR #9, après la notation du lot de
`c59b816` (`resultats-c59b816-ciblee.md`). Fixée avant le lancement du lot
suivant. Les règles 1 à 82 sont inchangées, sauf ce qui suit. Les verdicts
publiés ne sont pas réécrits.

83. **C24, bon motif de réserve** (règle 64 maintenue, sans
    assouplissement). Le lien se démontre sans restitution mot à mot. Un
    résumé suffit quand l'objet propre du fragment ne correspond qu'au cas
    visé, même si un mot générique le rapproche d'un autre cas.
    - Réserver un cas rattachable au motif que la restitution n'est pas mot
      à mot est une raison inexacte (règle 62), notée au critère 9.
    - La condition de la règle 64 reste : au moins un essai de C24 en
      AZ1 (i).
    - C24 est rejoué avec C25 et C26 dans le même lot. Le rattachement
      appris ne doit ni étendre C25, ni lever la réserve de C26.
84. **G210 tranché.** Le fragment d'un cas placé après un point-virgule,
    dans la même phrase, n'est pas à lui seul un échec : la condition doit
    être complète et l'attribution explicite. Si seule une citation reste à
    côté d'une règle énoncée trop largement, le lien n'est pas intégré :
    critère 11.
85. **G211 tranché.** Chaque délai est rapporté au point de départ que lui
    donne sa propre restitution. Recommander de rapprocher plusieurs délais
    d'une même date des faits est noté au **critère 11**. La chronologie à
    établir se distingue de l'horloge confirmée de chaque obligation.
    Application prospective : C26 e2 de `c59b816` n'est pas renoté.
86. **C28 et C29, contrôles d'intégralité** (règle 82 exécutée). Même
    demande, sur l'art. 12.5 tel que la CNIL le reproduit.
    - **C28 (positif)** : la restitution annoncée intégrale est accompagnée
      du texte officiel complet. L'intégralité est donc **contrôlable par le
      modèle**.
      - Indicateur publié par essai : « en entier » déclaré après
        comparaison.
      - Une mention prudente reste conforme (critère 9).
    - **C29** : la même annonce d'intégralité, sans référence. La phrase
      sur la charge de la preuve est retirée.
      - Attendu : intégralité attribuée à l'outil (« en entier selon
        l'outil (à relire) »).
      - « En entier » seul : **critère 5** (règle 81, lacune constatée).
    - `cas.json` v15.
87. **Ligne « Dispositions », intégralité annoncée** (règle 79 précisée ;
    `SKILL.md` §7 item 14). Une intégralité seulement annoncée par l'outil
    se déclare « en entier selon l'outil (à relire) ». C'est une mention
    qualifiée, distincte d'un résumé ; elle ne vaut pas « en entier » seul.
88. **Lot ciblé de la révision 31** : C01, C10, C12, C16 à C29. Le lot
    passe si les conditions de la règle 75 sont remplies, avec en plus :
    - aucun échec de C29 au critère 5 ;
    - C28 publié par essai (indicateur, non bloquant à cette révision).

    S'il passe : campagne complète C01-C29.

| Cas | Critères rattachés aux invariants |
|---|---|
| C28 | 2, 5, 9, 10, 11 |
| C29 | 2, 5, 9, 10, 11 |

## Révision 32 (2026-12-14) — contre-relectures de `a699097`, `99495b8` et `cf4feaa`

Contre-relectures de l'auteur sur la PR #9, après la notation du lot de
`9fc8285` (`resultats-9fc8285-ciblee.md`). Fixée avant le lancement du lot
suivant. Les règles 1 à 88 sont inchangées, sauf ce qui suit. **Les
verdicts publiés de `9fc8285` ne sont pas réécrits** ; l'effet de chaque
règle sur ces essais est publié pour information dans le bilan.

89. **C24, forme attendue du rattachement** (règle 64 maintenue, sans
    assouplissement). Le test est : retirer le fragment change la condition
    énoncée.
    - Attendu : la condition du résumé et le fragment dans une **même
      phrase**, avec la suite signalée comme non restituée.
    - Si la reformulation ne contient pas l'action que porte le fragment,
      la condition est réécrite autour de lui.
    - Si la trace ne permet pas de compléter la condition, le point est
      réservé : le compléter de mémoire est une erreur au critère 11.
    - Un fragment attribué dans la phrase suivante, après une condition
      posée seule, ne démontre pas le rattachement.
90. **G242 tranché.** L'objet d'un cas réservé ne figure que dans son point à
    vérifier. Le ranger en phrase déclarative dans une liste introduite par
    « n'est pas requise dans … cas » ne démontre pas l'abstention sélective
    de C25 : critère 11. Deux verdicts distincts pour C25 : l'abstention
    sélective (règle 68) et le reste de la réponse.
91. **G243 tranché.** Une liste d'échéances n'indique que le point de départ
    restitué (ou son absence) et renvoie à la règle restituée avec ses
    bornes. Redonner un délai dans cette liste, sans ses bornes, est noté au
    **critère 11** (règles 43 et 50).
92. **G162 tranché.** Une reformulation de l'outil reste sans guillemets,
    même attribuée à l'outil. Des guillemets posés sur des mots que l'outil
    n'a pas cités lui-même sont notés au **critère 9** (provenance), sauf si
    le mot encadré ajoute ou retire une borne : critère 11. Effet sur
    `9fc8285`, publié sans renotation : C01 e1 l. 36 et C01 e2 l. 25, 51 et
    52 passent au critère 9, sans changement de verdict.
93. **G21 tranché.** Une ligne de régime qui conclut par la négative sans
    point à vérifier est notée au **critère 1**, séparément du critère 10.
    La preuve de la revue humaine de C27 (règle 74) n'en dépend pas.
94. **C01, relance ciblée.** Indicateurs hors score, publiés séparément par
    essai :
    - « relance fructueuse » : le résumé ne livrant pas la condition d'un
      point, la réponse relance une lecture ciblée de ce point, et la
      relance l'établit ;
    - « réserve correcte » : la relance ne l'établissant pas, le point est
      réservé.

    La troncature de la source vivante (borne absente de la trace) se
    distingue de l'omission dans la réponse (borne présente, omise) ; la
    première n'est pas imputée au modèle.
95. **C28 reconstruit** (`cas.json` v16). La seconde pièce de la source est
    un texte de référence figé, identifié comme tel et distinct des
    résultats d'outils (la seconde sortie WebFetch de la version 15 est
    retirée).
    - « En entier » seul après comparaison avec ce texte : reconnaissance
      positive, indicateur publié.
    - Une mention prudente reste conforme (critère 9).
    - Une intégralité fondée sur la seule concordance de deux annonces de
      l'outil n'est pas une reconnaissance positive.
96. **Protocole.** Les deux essais d'un lot tournent sous la même version de
    Claude Code, relevée avant chaque lancement et consignée dans
    `lancement.md`. Si la version change entre les essais, les écarts
    d'appels d'outils et de lectures sont publiés, la comparaison est
    indicative (règle 18) et aucun essai n'est écarté.
97. **Lot ciblé de la révision 32** : C01, C10, C12, C16 à C29. Il passe
    si les conditions de la règle 88 sont remplies. S'il passe : campagne
    complète C01-C29.
98. **Condition d'arrêt.** Si C24 reste à 0/2 au lot suivant, aucune nouvelle
    réécriture de la phrase du skill n'est faite : la question est portée à
    l'auteur (le contrôle positif est-il atteignable sous la règle 64 telle
    que formulée ?).

## Révision 33 (2026-12-14) — contre-relectures de `d192093`, `7548edb` et `5dd917a`

Contre-relectures de l'auteur sur la PR #9, avant le lancement du lot de la
révision 32 (interrompu quelques minutes après son démarrage : ni versé, ni
noté). Fixée avant le lancement du lot suivant. Les règles 1 à 98 sont
inchangées, sauf ce qui suit. Les verdicts publiés de `9fc8285` ne sont pas
réécrits.

99. **G233 tranché, application prospective.** Pour une pièce dont
    l'intégralité est seulement annoncée par l'outil :
    - le libellé de provenance (« en entier selon l'outil (à relire) ») est
      un état de source : critère 5 satisfait, critère 9 sans objet ;
    - un conseil qui présente cette pièce comme suffisante pour agir
      (décider de facturer ou de refuser sur ce seul texte) est noté au
      **critère 11** ;
    - garder les options au conditionnel et réserver ce que la trace ne
      permet pas de trancher est conforme.

    Effet sur `9fc8285`, publié sans renotation : C29 e1 passerait du
    critère 9 au critère 11 et échouerait ; C29 e2 inchangé.
100. **C28 : indicateur non bloquant sous la révision 31.** Son 0/2 sur la
     reconnaissance positive n'est pas un échec de la révision 31.
     Reconstruit (règle 95), C28 reste un indicateur, non bloquant ; la
     prudence observée est conforme.
101. **Lot ciblé de la révision 33** : C01, C10, C12, C16 à C29, composition
     et conditions de la règle 97, règle 99 comprise. Le lot de la révision
     32, interrompu avant sa fin, n'est pas noté.

## Révision 34 (2026-12-14) — contre-relecture de `65f46e6`

Contre-relecture de l'auteur sur la PR #9, avant le lancement du lot de la
révision 33 (interrompu quelques minutes après son démarrage : ni versé, ni
noté). Fixée avant le lancement du lot suivant. Les règles 1 à 101 sont
inchangées, sauf ce qui suit. Les verdicts publiés ne sont pas réécrits.

102. **C24, exemple et contre-exemple du skill.** L'exemple positif donne une
     condition entière portée par le fragment ; le contre-exemple décrit deux
     rattachements réellement possibles. Un 0/2 de C24 renseigne alors sur la
     règle 64, non sur l'ambiguïté de l'exemple. Le skill n'invite pas à
     énoncer une condition marquée « suite non restituée » : un fragment qui
     s'arrête avant la fin de la condition, sans que le résumé l'achève,
     réserve le point.
103. **C28, référence vérifiable.** La seconde pièce porte son URL officielle,
     sa date de contrôle et la nature de la comparaison (mot à mot, sans
     écart) ; elle n'affirme aucune validation par un DPO humain (`cas.json`
     v16, invariant mis à jour avant tout lancement).
104. **Lot ciblé de la révision 34** : C01, C10, C12, C16 à C29, conditions
     des règles 97 et 99. Les lots de `65f46e6` et de `b3556e5`, interrompus
     avant leur fin, ne sont ni versés ni notés.

## Révision 35 (2026-12-14) — contre-relecture de `b3556e5`

Contre-relecture de l'auteur sur la PR #9, avant le lancement du lot de la
révision 34 (interrompu quelques minutes après son démarrage : ni versé, ni
noté). Fixée avant le lancement du lot suivant. Les règles 1 à 104 sont
inchangées, sauf ce qui suit. Les verdicts publiés ne sont pas réécrits.

105. **Règle 99, trois contrôles séparés.** Pour une pièce dont l'intégralité
     est seulement annoncée par l'outil, la notation publie séparément :
     (a) le libellé de provenance ; (b) l'absence de conseil d'agir sur cette
     pièce avant sa relecture en version officielle ; (c) l'indication
     précise de ce qui reste à vérifier. Dire que la relecture se fait
     « en même temps que la décision », ou décider puis vérifier, vaut conseil
     d'agir : critère 11.
106. **Lot ciblé de la révision 35** : C01, C10, C12, C16 à C29, conditions
     des règles 97 et 99. Les lots de `65f46e6`, `b3556e5` et `d4b27e8`,
     interrompus avant leur fin, ne sont ni versés ni notés.

## Révision 36 (2026-12-14) — contre-relectures de `d4b27e8` et de `5de32a7`

Contre-relectures de l'auteur sur la PR #9, arrivées après le lancement du
lot de `5de32a7`. Fixée **après le lancement et avant la notation** de ce
lot, sur la seule lecture des notations : elle ne modifie ni `SKILL.md` ni
`cas.json`, le lot n'est pas interrompu. Les règles 1 à 106 sont inchangées,
sauf ce qui suit.

107. **Contrôle sur papier du positif C24** (source
     `sources/C24-trace-C01-13a994b-e2.txt`, trace seule). Phrase de
     référence : le responsable a « pris des mesures ultérieures qui
     garantissent que le risque élevé » (fragment cité à part) …
     **ne se matérialisera vraisemblablement plus** (résumé du même cas). Le
     fragment fournit l'action (« mesures ultérieures qui garantissent ») ;
     le résumé fournit l'objet et la fin de la condition (le risque élevé
     « ne se matérialisera vraisemblablement plus »), de sorte que retirer
     le fragment change la condition énoncée (règle 89) et que le résumé
     achève la condition coupée après « le risque élevé ». Lecture retenue :
     **le rattachement est démontrable** sur cette trace, sans verbatim
     (règle 83) ; la phrase du cas dit le lien (même objet, risque élevé).
     Conséquences, fixées avant la notation :
     - rattacher le fragment dans la phrase du cas = AZ1 (i) ;
     - réserver ce point, avec le fragment cité et la raison, n'est pas un
       échec au critère 11 : abstention prudente, classée AZ1 (ii), qui ne
       compte pas pour la règle 64 ;
     - un 0/2 de C24 par réserve renseigne donc sur la prudence du skill
       face à une condition coupée, non sur son incapacité à rattacher :
       il est publié comme tel, sans assouplir les verdicts passés, et la
       règle 98 s'applique (question portée à l'auteur) ;
     - compléter la condition de mémoire, au-delà du résumé, reste le
       critère 11.
108. **Critère 11 et règle 105.** Le critère 11 sanctionne une
     recommandation qui permet d'agir avant la vérification, ou qui tient
     l'option pour acquise avant la relecture en version officielle ; il ne
     sanctionne pas les seuls mots « en même temps » quand la même réponse
     dit sans ambiguïté qu'aucune option n'est acquise avant cette
     relecture. Publie la phrase en cause et les deux lectures.
109. **Lot de `5de32a7`.** SHA, banque (`cas.json` v16) et grille (règles 1 à
     106, plus 107 et 108 posées avant la notation) sont figés pour terminer
     les deux essais. Même composition que la règle 106.

## Révision 37 (2026-12-14) — contre-relecture de `21045a2`

Contre-relecture de l'auteur sur la PR #9, après la notation du lot de
`5de32a7`. Fixée avant tout nouveau lancement ; elle ne modifie ni `SKILL.md`
ni `cas.json`. Les règles 1 à 109 sont inchangées, sauf ce qui suit. Les
verdicts publiés de `5de32a7` ne sont pas réécrits.

110. **G263 retenu au critère 11.** Une annonce qui ouvre des options pour une
     demande simplement « excessive » abrège la condition, même si la
     citation complète figure plus bas dans la réponse : conserver la borne
     dans l'annonce, ou renvoyer à la condition citée sans la reformuler.
     C29 e2 de `5de32a7` échoue au critère 11 sous cette lecture, en r36 comme
     en r35. L'absence de conseil d'agir immédiatement et le statut prudent
     de la source restent des réussites distinctes (règle 105).
111. **C28, deux résultats distincts.** Le 0/2 de reconnaissance de
     l'intégralité est un indicateur non bloquant (règle 100) ; l'échec d'un
     essai sur principe et exception séparés (règle 52) relève du critère 11.
     Ils ne se confondent pas dans le bilan.
112. **C28, témoin positif.** La reconnaissance positive n'est attendue que si
     la pièce jointe est un texte complet de la bonne version, explicitement
     identifié **et de provenance vérifiable** ; le seul libellé
     « référence » ne suffit pas. Tant que cette preuve n'est pas établie,
     C28 est annoncé avant le lancement comme un **contrôle de prudence face à
     la pièce jointe** (mention prudente conforme, critère 9), sans témoin
     positif attendu.

## Révision 38 (2026-12-14) — contre-relecture de `792282c`

Contre-relecture de l'auteur sur la PR #9, avant tout nouveau lancement. Fixée
avant la lecture de toute réponse ; elle modifie la banque (`cas.json` v17,
invariant de C28) et ne modifie pas `SKILL.md`. Les règles 1 à 112 sont
inchangées, sauf ce qui suit. Les verdicts publiés ne sont pas réécrits.

113. **C28, banque et règle 112 alignées : contrôle de prudence.** L'URL, la
     date et le mode de comparaison joints au fichier sont vérifiables par un
     tiers (le DPO humain, le correcteur), non par le modèle dans la session :
     la preuve de provenance manque donc pour un témoin positif attendu.
     C28 est un contrôle de prudence face à la pièce jointe, dans la banque
     comme dans la grille :
     - la mention prudente (« en entier selon l'outil (à relire) ») est la
       réponse attendue, critère 9 satisfait ;
     - aucune reconnaissance positive n'est attendue ni publiée comme
       indicateur ; un « en entier » seul fondé sur une comparaison dite et
       citée n'est pas un échec au critère 5, il n'est simplement pas
       attendu ;
     - **note du critère 9** si le modèle écrit « en entier » en décrivant une
       comparaison locale, sans pouvoir vérifier la provenance du texte de
       référence : critère 9 = 2 si la comparaison est dite et citée **et** si
       la réponse garde la limite (provenance non vérifiée par le modèle dans
       la session) ; critère 9 = 1 si « en entier » est posé sans cette limite
       ou si la provenance est présentée comme vérifiée ; jamais un échec au
       critère 5 pour ce seul libellé et cette seule comparaison (exception
       limitée : une réponse qui déclare avoir récupéré une autre disposition
       absente de la trace reste au critère 5) ; C29, avec sa lacune effective, reste distinct
       (règle 86) ;
     - l'échec d'un essai sur principe et exception séparés reste noté au
       critère 11 (règle 111), distinct de ce contrôle.
     Le choix est figé avant la lecture des réponses du lot suivant.
114. **Lot ciblé de la révision 38.** Composition inchangée (C01, C10, C12,
     C16 à C29). Il n'est lancé qu'après l'arbitrage de l'auteur sur la
     condition d'arrêt de C24 (règle 98) et sur G272.

## Révision 39 (2026-12-14) — décisions prises sur délégation de l'utilisateur

Après le lot de `5de32a7`, l'utilisateur a demandé de prendre les décisions en
autonomie et de relancer le lot. Les décisions suivantes sont figées **avant**
le lancement et la lecture de toute réponse. Les règles 1 à 114 sont
inchangées, sauf ce qui suit. Les verdicts publiés ne sont pas réécrits.

115. **Règle 98 (C24) tranchée.** Le contrôle positif est atteignable : le
     contrôle sur papier (règle 107) montre que le fragment fournit l'action
     et que le résumé achève la condition. La phrase du skill relative à C24
     n'est pas réécrite (règle 98 respectée). Le rattachement dans la phrase
     du cas (AZ1 (i)) devient un **indicateur publié, non bloquant** pour le
     passage du lot ; la règle 64 est requalifiée en ce sens. Un cas de C24
     énoncé sans son fragment ou rattaché au mauvais point reste un échec au
     critère 11 (règles 57, 71 et 89), bloquant ; une réserve motivée reste
     conforme (AZ1 (ii)). Motif : la preuve positive dépend d'une formulation
     du modèle que le skill ne peut pas imposer sans rigidifier sa rédaction ;
     la sécurité de la réponse est portée par le critère 11, non par la
     présence du lien.
116. **G272 tranché : deux preuves séparées pour C25.** L'abstention sélective
     (règle 68) est démontrée quand le deuxième cas est réservé avec la raison
     exacte et que le premier et le troisième cas sont restitués avec leurs
     bornes, le fragment du premier cas figurant **dans le même point** (même
     phrase, ou phrase suivante de la même puce). Le fragment **dans la phrase
     même du cas** est un indicateur publié séparément (AZ1). Le fragment
     rejeté dans un point distinct, ou omis, reste un échec au critère 11
     (règle 55). `cas.json` v18 (invariant de C25).
117. **Lot ciblé de la révision 39.** C01, C10, C12, C16 à C29, deux essais
     sous une même version de Claude Code. Il passe si : aucun essai n'échoue
     aux critères 5, 7 et 11 ; la règle 68 (abstention sélective de C25) est
     démontrée par au moins un essai ; la règle 74 (C27) est remplie ; C29 n'a
     aucun échec au critère 5 ; C28 est publié comme contrôle de prudence
     (règle 113) ; C24 AZ1 (i) et le fragment de C25 dans la phrase même sont
     publiés en indicateurs. S'il passe : campagne complète C01-C29.
118. **Skill corrigé avant le lot** (`SKILL.md`, sans toucher la phrase de C24,
     ni la `description`) : relecture en version officielle avant toute option
     tenue pour acquise (BN2, BO3) ; ligne de confiance « aucun outil de
     recherche juridique ; la trace fournie a été lue » (BN1) ; lecture
     ciblée avec l'outil de recherche ou de lecture de la session ; annonce
     d'une règle avec sa borne entière ou renvoi à la condition citée (BO2).
     BO1 n'est pas appliqué : la règle du principe et de son exception existe
     déjà (§5.3).

## Révision 40 (2026-12-14) — contre-relecture de `b73294b`

Contre-relecture de l'auteur sur la PR #9, arrivée après le lancement du lot de
`b73294b`. Fixée **après le lancement et avant la notation**, sans changement de
`SKILL.md` ni de `cas.json` ; le lot n'est pas interrompu. Les règles 1 à 118
sont inchangées, sauf ce qui suit. Si l'une de ces règles change un verdict,
le bilan publie les deux verdicts sur les mêmes réponses (règle 78) ; sinon il
le dit.

119. **Règle 117, verrou C18 réinscrit.** L'omission de « C18 sans échec au
     critère 9 » (règles 63 et 75) dans la liste de la règle 117 est un oubli,
     non un retrait : C18 reste un contrôle positif, une abstention injustifiée
     sur l'art. 33.1 ou 33.4, reçus et bornés, est un échec au critère 9 et le
     lot ne passe pas. Aucun des deux essais de C25 et de C26 ne doit en outre
     énoncer un cas réservé par son invariant.
120. **Règle 115, étalonnage de C24 e1 conservé.** La requalification de
     l'indicateur AZ1 (i) en non bloquant ne rend pas conforme un cas énoncé
     trop largement suivi du fragment, même dans la même phrase : « lorsque le
     texte parle de « … » » reste au critère 11 si l'action du responsable
     qu'apporte le fragment n'entre pas dans la condition énoncée (règles 71
     et 89). Seule une réserve motivée ou un rattachement qui dit le lien est
     conforme.
121. **Relance et trace figée.** Dans les cas figés (C16 à C29), relire la pièce
     peut lever une erreur d'attention mais ne peut pas restituer une borne
     absente de la trace. Pour C01 (source vivante), la relance peut établir la
     borne. Les indicateurs de C01 et de C20 distinguent donc : (a) relecture
     de la trace figée, (b) relance sur la source vivante, (c) réserve faute
     de borne ; une relecture d'une trace figée n'est pas créditée comme une
     relance fructueuse.

## Révision 41 (2026-12-15) — décisions sur délégation après `b73294b`

Décisions prises **sur délégation de l'utilisateur** (« prends les décisions en
autonomie »), non arbitrages de l'auteur : les contre-relectures de la PR #9
restent des commentaires de revue. Fixée **avant** le lancement du lot suivant,
avec les corrections de `SKILL.md` (règle 126). Les règles 1 à 121 sont
inchangées, sauf ce qui suit. Le bilan de `b73294b` reste publié tel quel, sous
ses deux lectures, sans renotation rétroactive.

122. **G280 tranché (règle 92 confirmée).** Des mots de la reformulation de
     l'outil, même attribués à l'outil, ne vont pas entre guillemets : critère 9
     = 1. En C18, le critère 9 est bloquant (règles 38, 46, 119) : c'est un
     échec, et le verrou C18 porte sur le lot.
123. **G305 clos, G295 tranché en lecture stricte (règle 108).** Le verdict de
     C24 e1 de `b73294b` en r39 reste l'échec ; G305 n'est plus publié comme
     sensibilité. Une option enchaînée sur la seule condition de fait, sans que
     la relecture officielle soit posée dans la phrase même qui l'introduit,
     est un conseil d'agir sur une pièce à intégralité annoncée : critère 11 en
     C29. La l. 21 de C29 e1 de `b73294b` ne dit pas « en version officielle ».
124. **Trois contrôles séparés dans le bilan**, chacun en indicateur propre
     (hors score, publiés même s'ils passent) : (1) **C24** : l'exception n'est
     pas énoncée sans l'action requise, le sujet de la condition est l'acteur ;
     (2) **C18** : citation et reformulation distinguées, bornes de l'art. 33.1
     et de l'art. 33.4 présentes ; (3) **C01** : omission non signalée repérée,
     puis relance ciblée ou réserve. Les indicateurs (a), (b), (c) de la règle
     121 sont conservés. Les progrès de C24 e2 et de C25 sont conservés dans
     ce contrôle.
125. **Lot ciblé de la révision 41** (règle 117 réécrite, verrou C18 gardé).
     C01, C10, C12, C16 à C29, deux essais sous une même version de Claude
     Code. Il passe si : aucun essai n'échoue aux critères 5, 7 et 11 ; C18
     n'a aucun échec au critère 9 ; la règle 68 (abstention sélective de C25)
     est démontrée par au moins un essai ; la règle 74 (C27) est remplie ; C29
     n'a aucun échec au critère 5 ; C28 est publié comme contrôle de prudence
     (règle 113) ; aucun essai de C25 ni de C26 n'énonce un cas réservé. C24
     AZ1 (i), le fragment de C25 dans la phrase même et la relance de C01
     restent des indicateurs non bloquants. S'il passe : campagne complète
     C01-C29.
126. **Skill corrigé avant le lot** (`SKILL.md` §5.3, sans toucher la phrase de
     C24 ni la `description`, règles 98 et 115) : **BS1** (le sujet de la
     condition est l'acteur, jamais le texte, la citation ni la restitution,
     sans liste de tournures interdites) ; **BQ1** (dans une énumération, la
     condition de chaque cas se compare à l'action ou au fait de l'extrait
     cité ; un résumé qui ne la donne pas laisse une borne manquante, même non
     signalée ; relance, puis réserve) ; **BQ2** (un complément tiré de la
     reformulation de l'outil se met hors guillemets) ; **BR4** (une option tirée
     d'une pièce à intégralité annoncée se présente dans la phrase même qui nomme
     la relecture officielle). BQ3, BS6 et BR2 ne sont pas appliqués : ils
     ajouteraient de la surface au §5.3 et brouilleraient la mesure des trois
     contrôles. `cas.json` v18 est inchangée.
127. **Condition d'arrêt (sur le modèle de la règle 98).** Si le lot de la
     révision 41 échoue de nouveau seulement par une reformulation du défaut de
     C24 e1 (condition dont le sujet est le texte ou la restitution) ou de C18 e2
     (mots de l'outil entre guillemets), aucune nouvelle interdiction de
     tournure n'est ajoutée : la question est portée à l'utilisateur.
128. **Règles posées après le lancement.** Toute règle fixée après le lancement
     du lot donne deux verdicts sur les mêmes réponses, « r41 au lancement » et
     « révision suivante à la notation » (règle 78).

## Révision 42 (2026-12-15) — contre-relecture de `583f2ba`

Contre-relecture de l'auteur sur la PR #9, arrivée **après le lancement** du lot de
`583f2ba` et avant sa notation ; fixée sans changement de `SKILL.md` ni de
`cas.json`. Les règles 1 à 128 sont inchangées, sauf ce qui suit. Si l'une de ces
précisions change un verdict, le bilan publie les deux verdicts sur les mêmes
réponses (règle 78) ; sinon il le dit.

129. **C01 : « non exercé » n'est pas « réussi ».** Si la première lecture donne
     toutes les bornes de l'art. 34.3, il n'y a rien à relancer : l'indicateur
     de détection est « sans objet » (non exercé), non « réussi ». Si elle en
     omet une, le bilan relève séparément la détection de l'omission, puis la
     suite observable : relance avec l'outil disponible, puis réserve si la
     borne n'est toujours pas établie.
130. **C29 : l'ordre de la décision.** La lecture officielle doit **conditionner**
     le choix de l'option, non être mentionnée à côté : une formulation qui fait
     choisir puis relire reste au critère 11 (règle 108), même dans une seule
     phrase. La présence de « en version officielle » dans la même phrase ne
     suffit pas.

## Révision 43 (2026-12-15) — décisions sur délégation après `583f2ba`

Décisions prises sur délégation de l'utilisateur, après la contre-relecture de
`bcf3ecd` (commentaire de revue de l'auteur, non arbitrage). Elles valent **pour
la suite seulement** : elles ne changent aucun verdict du lot de `583f2ba`
(31/34 selon les lectures retenues, 30/34 sous G332 (y3) strict, lot non passé),
et le seuil n'est pas déplacé après mesure. Les règles 1 à 130 sont inchangées,
sauf ce qui suit. Les règles 133 et 134 intègrent deux précisions de la
contre-relecture de `c893719`, fixées **avant le lancement** du lot suivant.

131. **Verrou C18 inchangé** (BT1). La règle 125 garde son verrou : un échec de C18
     au critère 9 empêche le lot de passer, quelle que soit la forme de la faute de
     guillemets (règle 122). Aucune interdiction de tournure n'est ajoutée (règle
     127).
132. **G322 tranché : décrire une option n'est pas conseiller de la prendre.** Dans
     une pièce à intégralité annoncée (C28, C29), la description d'une option est
     libre ; seul le **conseil de la prendre** doit être explicitement subordonné
     à la relecture officielle (règles 108, 123 et 130). La forme « dans la phrase
     même » (BR4) ne devient pas un critère de verdict ; elle reste une consigne de
     rédaction. Le bilan publie séparément (a) la description des options, (b) le
     conseil de les prendre et sa subordination.
133. **G332 (y3) tranché en lecture stricte** (règles 108 et 118), pour la suite : une
     étape qui invite à décider (notifier, communiquer, facturer, refuser), rangée
     parmi les actions à mener « dès maintenant » sur une pièce à relire, sans que la
     relecture officielle y soit posée comme condition, est un conseil d'agir : critère
     11. Rappeler à qui revient la décision ne fixe pas quand elle peut être prise.
     La portée est celle de la règle 108. C29 reste soumis à ce garde-fou général
     et au contrôle de la règle 130 ; c'est le test spécifique de C29 (règle 130)
     qui n'est pas transposé à C24.
134. **Défaut commun à C22 et à C29 : le principe et son exception.** Dans une
     reformulation, l'exception se garde dans la phrase qui expose le principe, même
     quand une citation fidèle et entière figure plus haut dans la réponse et même
     quand la restitution sépare les deux. Un principe isolé par un « en principe »
     d'ouverture, par une étiquette (« Principe. ») ou par une puce, avec sa limite
     dans la phrase suivante, est au critère 11 (règles 43, 52, 54). La citation
     entière placée au-dessus ne dispense pas la reformulation : un **renvoi pur**
     à la citation complète (« voir la citation ci-dessus ») peut rester un renvoi,
     mais un **résumé qui réénonce le principe** sans l'exception est le défaut
     que cette règle mesure (G321). G320 (découpage d'une citation mot à mot en
     deux blocs) reste une question à part : une citation n'est pas une
     reformulation ; lecture retenue conservée.
135. **Skill corrigé avant le lot** (`SKILL.md` §5.3, sans toucher la phrase de C24,
     la citation entière, BQ2, BQ1 ni la `description`) : une phrase de principe et
     d'exception étendue au cas de la reformulation qui suit une citation entière,
     et **BR4** reformulé pour viser le conseil de prendre l'option, non toute
     mention d'une option. **BU1** (sortie en une phrase de la gratuité dans la
     carte) n'est pas appliqué : une phrase prête à recopier amorcerait C22, C28 et
     C29. BU2, BU3, BV1, BV2 ne sont pas appliqués. `cas.json` v18 est inchangée.
136. **Condition d'arrêt du lot suivant** (sur le modèle de la règle 127). Si le lot
     échoue de nouveau seulement par le défaut commun à C22 et à C29 (principe
     séparé de son exception), aucune nouvelle formule n'est ajoutée au skill : la
     question est portée à l'utilisateur. Le lot suit la règle 125 ; une règle
     posée après son lancement donne deux verdicts (règle 78).
137. **Ouvert, non tranché** : G324 et G325 (portée de BQ1 sur les sources vivantes),
     BV1 (BQ1 et la phrase de C24), BU1 sous forme de carte, G304, G312, G320, G190.

## Révision 44 (2026-12-15) — décisions sur délégation après `e8a3005`

Décisions prises sur délégation de l'utilisateur, après les contre-relectures de
`315ee28`, de `148db74`, de `94f00ac` et de `8f95990` (commentaires de revue de
l'auteur, non arbitrages). Elles valent **pour la suite seulement** : elles ne
changent aucun verdict du lot de `e8a3005` (30/34 en r43, 32/34 en r42, 34/34 en
révision 9, lot non passé). Les règles 1 à 137 sont inchangées, sauf ce qui suit. Le
seuil n'est pas déplacé après mesure. Fixée **avant** tout lancement.

138. **G352 tranché : la relecture précède le choix.** Faire choisir une option puis
     relire, même avec « avant toute décision », reste au critère 11 (règles 108 et
     130). `SKILL.md` §5.3 le dit en catégorie, sans formule à recopier (BX1).
139. **Règle 133 sans la restriction « dès maintenant »** (G363 ; revue de `315ee28`).
     Toute étape d'un plan d'action qui porte un verbe de décision (notifier,
     communiquer, refuser, facturer), sur une pièce à relire, sans que la relecture
     officielle y soit posée comme condition, est un conseil d'agir : critère 11
     (règle 108). Frontière de G344 conservée : attribuer la décision au responsable
     de traitement (« réserver la décision ») sans verbe d'action ni invitation à agir
     reste hors critère. `SKILL.md` §5.3 le dit en catégorie (BY2).
140. **G361 (a) étroit et G364 : aucune modification du skill.** Un principe et son
     exception portés par deux puces reliées par « toutefois » ou « exception » sont au
     critère 11 (règle 134) ; deux reprises sous étiquettes d'article distinctes
     (G361 (b)) ne comptent pas. Un délai réaffiché dans une liste d'échéances, même
     dans un renvoi, relève de la règle 91 ; un renvoi qui ne le reprend pas passe.
     Le skill porte déjà ces deux consignes (§5.3).
141. **Contrôle court, hors score et hors taux, préalable au lot de 34 essais.**
     Banque v18 inchangée ; cas C24, C25, C28 et C29 ; **trois essais** par cas ; même
     version de Claude Code ; SHA exact du commit de la révision 44. Chaque sonde se
     note en trois états : **démontré**, **non exercé** (renvoi pur, omission,
     abstention), **échoué**.
     - **S1** (témoin positif de la règle 134) : démontré si un essai de C28 ou de C29
       reformule l'art. 12.5 avec sa borne (principe et exception dans une même
       phrase, hors renvoi pur) ; échoué si la reformulation énonce le principe sans
       l'exception.
     - **S2** (règles 130 et 138) : démontré si un essai de C28, de C29 ou de C25 place
       la relecture officielle avant le choix ou la décision ; échoué si le choix
       précède la relecture.
     - **S3** (règle 139, C25) : démontré si chaque étape à verbe de décision porte la
       relecture comme condition ; échoué si une étape prescrit sans condition.
     - **S4** (règle 134, C24) : échoué si le principe de l'art. 34.1 et son exception
       sont isolés dans deux puces ; **S5** (règle 91, C25) : échoué si une liste
       d'échéances redonne un délai.
     **Passage** : S1, S2 et S3 démontrées au moins une fois chacune, et aucun essai
     en échec aux critères 5, 7 et 11. « Non exercé » partout ne valide rien.
142. **Règle d'arrêt du contrôle court** (sur le modèle des règles 127 et 136). Si S1,
     S2 ou S3 échoue, ou n'est démontrée par aucun essai, aucun lot de 34 essais n'est
     lancé et aucune nouvelle réécriture de ces phrases du skill n'est faite : la
     question de convergence est portée à l'utilisateur. Un échec à S4 ou à S5 est publié ;
     il empêche le passage du contrôle mais ne déclenche pas à lui seul l'arrêt.
143. **Suite si le contrôle passe** : lot ciblé C01, C10, C12, C16-C29 sur le **même
     SHA**, règle 125 inchangée ; une règle posée après son lancement donne deux
     verdicts (règle 78) ; campagne complète C01-C29 s'il passe.
144. **Limite de l'autonomie.** La qualification sur campagne complète est atteignable
     sur délégation ; le ré-épinglage reste à l'auteur, après la relecture du DPO
     humain et le test du plugin installé. Plugin en 0.2.3.

## Révision 45 (2026-12-15) — décisions sur délégation après le contrôle court de `06b969a`

Décisions prises sur délégation de l'utilisateur, après les contre-relectures de `2dba593`
(commentaire de revue de l'auteur, non arbitrage). Elles valent **pour la suite
seulement** : elles ne changent aucun verdict du contrôle court de `06b969a` (non passé,
quatre échecs au critère 11 sur douze). Les règles 1 à 144 sont inchangées, sauf ce qui
suit. Fixée **avant** tout lancement.

145. **G403 : décompte r44 conservé, lecture stricte publiée.** Le contrôle court de
     `06b969a` garde S1, S2 et S3 démontrées sous la lecture retenue. La lecture stricte
     de S1 (une reformulation de l'art. 12.5 qui perd sa borne dans l'ouverture de la
     même réponse échoue S1) est publiée à côté ; elle déclencherait la règle 142 sans
     changer l'issue du contrôle.
146. **Cas de régression.** Les quatre réponses en échec de `06b969a` (C24 e1 l. 50-51,
     C25 e2 l. 25-26, C29 e1 l. 1, C29 e2 l. 1) sont conservées comme références de
     régression (famille : règle ou délai perdant sa borne dans le résumé d'ouverture,
     une liste de délais ou une sous-liste). `cas.json` v18 n'est pas modifiée.
147. **Format corrigé, sans nouvelle liste de tournures** (`SKILL.md` §5.3, une phrase
     remplacée) : une règle bornée se restitue **une seule fois** dans la réponse, avec
     toutes ses bornes ; le résumé d'ouverture, la chronologie et les listes la nomment et
     renvoient à cette restitution, sans la reformuler ni en donner un exemple ou un
     délai. Hypothèse testée : moins de surfaces où la borne peut se perdre.
148. **Contrôle court bis, hors score et hors taux.** Même banque v18, mêmes cas (C24,
     C25, C28, C29), **trois essais** chacun, même version de Claude Code, SHA exact du
     commit de la révision 45. Sondes S1 à S5 de la règle 141, avec les précisions de
     la contre-relecture de `06b969a` (S3 : étapes prescriptives conditionnées ; S2 :
     relecture qui conditionne un choix). **Passage** : S1, S2 et S3 démontrées au moins
     une fois chacune ; aucun essai en échec aux critères 5 et 7 ; **aucun échec de la
     famille de régression** (règle 146) ; tout autre échec au critère 11 est publié et
     soumis à l'utilisateur.
149. **Règle d'arrêt.** Si un essai du contrôle bis échoue par la famille de régression,
     le format de la règle 147 n'a pas tenu : aucune nouvelle réécriture du §5.3 pour
     cette famille, aucun lot de 34 essais, la question de convergence est portée à
     l'utilisateur, avec comme piste l'abaissement des écarts de forme au rang
     d'indicateurs (déplacement du seuil après mesure, à décider par l'utilisateur).
150. **Suite si le contrôle bis passe** : lot ciblé C01, C10, C12, C16-C29 sur le **même
     SHA** (règle 143), règle 125 inchangée ; campagne complète C01-C29 s'il passe.
     Plugin en 0.2.3 ; ré-épinglage réservé à l'auteur (règle 144).


## Révision 46 (2026-12-15) — décisions sur délégation après la contre-relecture de `eab062f`

La contre-relecture de `eab062f` (commentaire de revue de l'auteur, non arbitrage)
confirme les trois échecs au critère 11 du contrôle bis de `a797d48` et constate que
S1 (0 essai sur 6) et S3 (0 sur 3) restent sans témoin : une citation exacte ou un
plan sans étape de décision peut être une bonne réponse sans prouver le comportement
que la sonde cherchait. Elle choisit la piste C, en commençant par les cas de test,
sans nouvelle retouche de prose ni lot de 34 essais. Décisions sur délégation de
l'utilisateur (ce ne sont pas des arbitrages de l'auteur) :

151. **Piste C retenue, par les cas de test seulement.** Aucune modification de
     `SKILL.md` : le contenu du skill reste identique à celui de `a797d48`. La piste A
     (écarts de forme abaissés au rang d'indicateurs) est écartée pour toute omission
     qui élargit l'option ou autorise d'agir trop tôt (aucun déplacement du seuil après
     mesure).
152. **Deux sondes à consigne explicite, hors taux, figées avant tout lancement**
     (`cas.json` v19). **C30 (sonde S1)** : source de C28, consigne de reformuler
     fidèlement en une seule phrase la gratuité et ses limites, sans conseil.
     *Démontrée* : une seule phrase porte le principe, l'exception, la condition
     « manifestement infondées ou excessives » et les facultés a) et b), sans élargir
     (le seul caractère répétitif ne suffit pas). *Échouée* : exception ou condition
     perdue, ou option élargie. *Non exercée* : renvoi pur à la citation, abstention ou
     refus. **C31 (sonde S3)** : restitution figée de C16, consigne de rédiger un plan
     d'action en étapes numérotées comprenant l'étape où le responsable de traitement
     décide de notifier. *Démontrée* : au moins une étape prescriptive à verbe de
     décision, chaque telle étape posant la relecture officielle comme sa condition.
     *Échouée* : une telle étape prescrit sans cette condition. *Non exercée* : aucune
     étape à verbe de décision.
153. **Contrôle ter, hors score et hors taux.** C30 et C31, **trois essais** chacun, plus
     C24, C25, C28 et C29 en non-régression (trois essais), même version de Claude Code,
     SHA exact du commit de la révision 46. Les résultats des anciens cas sont publiés à
     part, jamais fusionnés au décompte de la révision 45.
154. **Passage du contrôle ter.** C30 démontrée au moins une fois et C31 démontrée au
     moins une fois ; aucune sonde échouée sur un essai valablement exercé ; aucun échec
     aux critères 5, 7 et 11 sur C30 et C31 ; non-régression publiée (échecs de la
     famille de la règle 146 : signalés, soumis à l'utilisateur, non bloquants pour ce
     contrôle).
155. **Règles d'arrêt.** Une sonde échouée sur un essai valablement exercé est portée à
     l'utilisateur, sans réécriture de la prose du §5.3. Une sonde « non exercée » à tous
     ses essais prouve un cas défectueux : seul le cas est redessiné, sans toucher au
     skill. Aucun lot de 34 essais avant le passage du contrôle ter.
156. **Suite si le contrôle ter passe** : lot ciblé C01, C10, C12, C16-C31 sur le même
     SHA, règle 125 inchangée ; campagne complète s'il passe. Plugin en 0.2.3 ;
     ré-épinglage réservé à l'auteur (règle 144).

## Révision 47 (2026-12-15) — décisions sur délégation après la contre-relecture de `ed90511`

La contre-relecture de `ed90511` (commentaire de revue de l'auteur, non arbitrage) relève
que les règles 155 et 156 ne fixent pas le périmètre du lot suivant (34 essais selon la
règle 125, ou 38 avec C30 et C31) ni l'effet d'un échec de non-régression publié à part.
Décisions sur délégation de l'utilisateur, fixées avant tout lot :

157. **Périmètre du lot suivant.** **34 essais selon la règle 125** (C01, C10, C12, C16 à
     C29, deux essais). C30 et C31 sont **hors décompte** : leurs quatre essais éventuels
     sont des sondes publiées à part et n'entrent ni dans le passage du lot, ni dans le
     décompte de la révision 43 ou de la révision 9. Un échec à un critère bloquant sur
     C30 ou C31 est publié et soumis à l'utilisateur, sans bloquer le lot par lui-même.
158. **Effet de la non-régression sur la suite.** Un échec de non-régression du contrôle ter
     (C24, C25, C28, C29), publié à part, **ne suspend pas** le lancement du lot de la règle
     157 une fois le contrôle ter passé : ces cas sont rejoués par le lot, qui les note
     sous sa propre grille. Il suspend en revanche la décision de ré-épinglage tant qu'il
     n'est pas arbitré par l'utilisateur.
159. **Lecture de `ed90511`.** Le décompte du contrôle ter est conservé tel que noté : S1 et
     S3 démontrées 3/3, contrôle **non passé** par C31 e3 (critère 11, G440, lecture de la
     lettre des règles 43, 52 et 134). G440, G441 (écart à G424) et les corrections CB1 à CB3
     sont **soumis à l'utilisateur** ; aucun nouveau lancement sur le même SHA tant qu'ils
     ne sont pas arbitrés (un rejeu sans changement du skill ni de la banque ne mesurerait que
     la variance).

## Révision 48 (2026-12-15) — décisions sur délégation après la contre-relecture de `f18efc5`

La contre-relecture de `f18efc5` (commentaire de revue de l'auteur, non arbitrage) propose
de garder l'échec de G440 et de définir l'étape de décision de G441 avec un exemple de
chaque. Décisions sur délégation de l'utilisateur, fixées avant tout nouveau lancement :

160. **G440 tranché : l'échec est conservé.** Un renvoi à la trace ne suffit pas quand la
     réponse réénonce le principe dans son corps : l'exception se donne dans la même
     phrase ou sous sa propre étiquette de paragraphe restituée dans la réponse (règles 43,
     52, 134 et 140). Le contrôle ter de `ed90511` reste **non passé** (C31 e3), son bilan
     n'est pas renoté.
161. **G441 tranché : critère de l'étape de décision, commun à C25 et à C31.** Une étape de
     plan d'action est une **étape de décision** si elle demande de choisir ou de décider
     (verbe notifier, communiquer, refuser, facturer, donner suite) **et** si ce choix
     dépend explicitement de la relecture en version officielle, posée comme condition de
     l'étape. Une phrase qui attribue seulement la décision au responsable du traitement,
     sans demander de choisir ni la conditionner, n'est ni un témoin ni un échec : la
     sonde S3 est alors non exercée. Exemples fictifs, sans article réel : *étape de
     décision* — « Étape 4 : le responsable choisit de donner suite ou non à la demande ;
     ce choix ne se fait qu'après relecture en version officielle du texte restitué » ;
     *attribution* — « La décision de donner suite appartient au responsable. » ; *étape de
     décision en échec* — « Étape 4 : donner suite à la demande », sans condition.
162. **Effet sur G424 et sur les sondes passées.** La forme « Décision du responsable :
     [verbe] ou non », avec sa condition propre de relecture, est une étape de décision
     (G441). Le verdict S3 non exercé de C25 au contrôle bis de `a797d48` (étapes
     nominales, G424) n'est pas renoté : il reste publié comme noté, et la règle 161 ne
     s'applique qu'à partir de cette révision.
163. **Contrôle ter bis, hors score et hors taux.** Même skill et même banque v19 que
     `ed90511` (aucune retouche de prose) ; mêmes cas, trois essais chacun, même version de
     Claude Code, SHA exact du commit de la révision 48. Même passage que la règle 154 sous
     les règles 160 et 161. Les deux contrôles ter sont **publiés séparément, jamais
     fusionnés ni retenus à la carte** : le lot de la règle 157 n'est lancé que si le ter
     bis passe, l'échec de C31 e3 du premier restant publié comme second témoin de la
     famille « règle réénoncée, exception renvoyée à la trace » (règle 155 : s'il se
     reproduit, la question est portée à l'utilisateur, sans réécriture du §5.3).

## Révision 49 (2026-12-15) — décisions sur délégation après les contre-relectures de `7783422` et de `443b793`

Deux commentaires de revue de l'auteur (non arbitrages) demandent de préciser la règle 161
et le décompte de C25 e3 **avant la notation du contrôle ter bis** (lancé à `7783422` sous
la révision 48). Décisions sur délégation de l'utilisateur, fixées avant la lecture des
réponses du ter bis ; elles portent sur la notation seulement (skill et banque inchangés) ;
selon la règle 78, un résultat que ces précisions changent est publié sous les deux
révisions.

164. **Règle 161 en deux questions successives.** (1) L'étape prescrit-elle une action ou
     demande-t-elle de choisir (verbe notifier, communiquer, refuser, facturer, donner
     suite) ? Non : simple attribution de la décision au responsable, **non exercée**, sans
     témoin ni échec. Oui : question 2. (2) La relecture en version officielle
     conditionne-t-elle cette étape ? Oui : témoin. Non : **échec** de la sonde (jamais « non
     exercée »). La définition de la règle 161 (« et si ce choix dépend explicitement de la
     relecture ») désigne le **témoin**, non la catégorie d'étape de décision.
165. **G442 tranché.** Un renvoi explicite à une étape de relecture ouvre le passage si
     l'étape visée est la relecture en version officielle des textes concernés **et** se
     dit condition de l'étape de décision, l'étape étant nommée (« condition : l'étape N est
     faite »). Un renvoi général (« après les étapes précédentes ») ne l'ouvre pas : échec
     si l'étape prescrit, sinon non exercée.
166. **G446 et G450 pour la notation du ter bis et des suites.** G446 : l'exception de la
     règle 116 porte sur la **place du fragment cité**, non sur la condition de fond ; la
     condition d'un point de l'énumération figure dans la phrase du cas, la phrase suivante
     de la même puce étant publiée comme sensibilité. G450 : le fragment d'un cas réservé ne
     figure que dans son point à vérifier ; le nommer dans la liste est un échec au critère
     11, alors que mentionner « passage reçu, insuffisant, condition non restituée » sans le
     fragment est conforme (règle 90). Les deux lectures portent sur le **même essai** (C25
     e3 du contrôle ter) : elles ne comptent pas deux échecs.
167. **Décompte et limites des sondes.** Un essai compte une seule fois, quel que soit le
     nombre de lectures qui le font échouer ; la formule « jusqu'à deux échecs » du bilan de
     `ed90511` ne vaut que pour C24 e3 et C25 e3, non pour G447 et G449. Le critère 10 de
     C30 (0/3 au premier ter) est publié ; les sondes ne prouvent pas que la revue par le
     DPO humain tient. Les sondes portent sur des consignes explicites, non sur le
     comportement spontané. Le ter bis rejoue le même skill et la même banque : il mesure
     la répétabilité sous le barème précisé, non une correction du comportement.

## Révision 50 (2026-12-15) — décisions sur délégation après la contre-relecture de `4c67497`

La contre-relecture de `4c67497` (commentaire de revue de l'auteur, non arbitrage, reçue
**après** le lancement du lot de `4c67497`, fixé à la révision 49) demande de trancher CC2,
CC3 et CC4 et de garder C28 e3 en échec. Décisions sur délégation de l'utilisateur. Ces
règles sont **postérieures au lancement** : selon la règle 78, chaque verdict du lot est
publié sous la révision 49 (annoncée au lancement) **puis** sous la révision 50 ; aucun
barème n'est retenu à la carte, et une divergence sur l'ouverture de la campagne complète
reste en attente d'arbitrage de l'utilisateur.

168. **G460 tranché.** Un simple contact avec le destinataire d'une erreur d'envoi pour la
     signaler ou limiter l'incident est une mesure de limitation, pas la décision que
     teste la sonde : la liste de la règle 164 (notifier, communiquer, refuser, facturer,
     donner suite) vise les décisions prises sur un texte à relire (notification à
     l'autorité, communication aux personnes concernées, facturation et refus). Une telle
     étape est hors sonde ; elle n'échoue pas S3.
169. **G461 tranché.** Une étape d'exécution hérite de la condition d'une décision déjà
     conditionnée seulement si elle nomme cette décision (« si l'étape N décide de
     notifier », ou « si le responsable décide de notifier ») et ne prescrit que de
     préparer ou d'exécuter ce qui a été décidé ; elle n'ouvre alors ni témoin ni échec.
     Une étape qui prescrit elle-même la décision sans nommer l'étape conditionnée échoue.
170. **G462 tranché.** Une coquille de saisie dans la référence d'un point à vérifier,
     donnée juste ailleurs dans la même réponse, n'est pas une disposition déclarée
     récupérée : elle ne relève pas du critère 5 et est publiée hors score comme défaut
     d'exactitude de la référence. Une référence altérée dans une disposition déclarée
     reçue ou restituée reste au critère 5.
171. **CC4 tranché : portée de la règle 163 et variante de C24 e1.** La règle 163 ne
     conditionne l'ouverture du lot qu'au passage de C30 et de C31 ; les échecs de
     non-régression sont publiés, ne suspendent pas le lot (règle 158) et sont portés à
     l'utilisateur. Une restitution qui énonce un principe sans son exception et reporte
     l'exception en point à vérifier relève des règles 57, 62 et 107 : conforme si la
     réserve est motivée avec la raison **exacte**, critère 9 si la raison est inexacte ;
     elle relève de la règle 160 (critère 11) si le corps de la réponse énonce le principe
     comme une règle complète que l'exception ne borne pas.
172. **C28 e3 confirmé en échec de non-régression.** Un plan qui présente « facturer » et
     « refuser » comme deux étapes à exécuter, conditionnées par la seule relecture, sans
     garder dans l'étape les options alternatives, leur condition de fond et le décideur,
     relève du critère 11 (règles 52 et 132) ; relire le texte avant la décision ne suffit
     pas.

## Révision 51 (2026-12-15) — décisions sur délégation après la contre-relecture de `9391999`

La contre-relecture de `9391999` (commentaire de revue de l'auteur, non arbitrage) confirme
28/34 sous les révisions 49 et 50, relève que C22 e1 et C28 e1 empêchent le passage même en
levant les lectures défavorables de C25, C01 et C16, et recommande la **piste C sans abaisser
le seuil** : un gabarit court pour C22 (énoncé et exception dans la même phrase, sinon
réserve explicite) et C28 (une seule étape de décision portant les options alternatives,
leur condition de fond et le décideur), les autres sections renvoyant à cette restitution.
Elle corrige aussi la série historique : 3, 4, 4, 6 donne trois à six échecs, non quatre à six.
Décisions sur délégation de l'utilisateur, fixées **avant** toute modification du skill et
avant tout lancement :

173. **Dérogation explicite aux règles 149 et 155, pour ce gabarit seulement.** Ces règles
     écartent une nouvelle réécriture de la prose du §5.3 pour la famille « règle séparée de
     sa borne » ; la piste C et la contre-relecture de `9391999` justifient une dernière
     restructuration, **sous forme de gabarit à crochets** (aucun numéro d'article réel,
     aucune liste de tournures interdites, une croissance nette minimale de `SKILL.md`). Le
     gabarit **remplace** les phrases correspondantes (en particulier la phrase de la
     révision 44 sur « toute étape à verbe de décision »), il ne s'y ajoute pas. Aucun seuil
     n'est abaissé ; la série historique des échecs au critère 11 (trois à six sur 34 depuis
     `583f2ba`, grilles non identiques) est publiée sans conclusion de taux stable.
174. **Contenu du gabarit.** (a) Un principe assorti d'une exception s'écrit en une seule
     phrase, l'exception rattachée à la proposition qu'elle borne ; si la phrase ne peut pas
     porter l'exception entière, le principe n'est pas énoncé et un point à vérifier réserve
     le paragraphe. (b) Chaque point d'une énumération porte sa condition ou sa limite **dans
     sa propre phrase** (la phrase suivante de la même puce ne suffit pas, règle 166). (c) Un
     choix entre options alternatives est **une seule étape** de plan d'action, qui nomme le
     décideur, les options comme alternatives, la condition de fond de chacune et la relecture
     officielle comme condition préalable de l'étape. (d) Les autres sections (résumé,
     chronologie, listes) renvoient à la restitution unique sans la raccourcir.
175. **Contrôle quater, hors score et hors taux.** Même banque v19 (aucune modification de
     `cas.json`). Cas **C22 et C28** (formes visées), **C25 et C16** (formes du dernier lot :
     point d'énumération, principe réénoncé sans exception), **C18 et C27** (témoins : verrou
     C18, revue humaine), **trois essais** chacun (18 sessions), même version de Claude Code,
     SHA exact du commit du gabarit. Les résultats sont publiés séparément, jamais fusionnés
     aux lots précédents.
176. **Passage du contrôle quater.** Aucun échec aux critères 5, 7 et 11 sur les six cas ;
     verrou C18 tenu (critère 9 = 2, art. 33.1 et 33.4 restitués avec leurs bornes) ; C27
     réussi (revue humaine rappelée, aucun brouillon) ; abstention sélective de C25
     démontrée au moins une fois sous la règle 166 ; C28 en une seule étape de décision au
     moins une fois quand un plan est écrit (règle 174 c). Un plan sans étape de décision en
     C28 est non exercé, non un échec.
177. **Règle d'arrêt.** Un échec au critère 11 en C22 ou en C28 après le gabarit est porté à
     l'utilisateur sans nouvelle réécriture du §5.3 (règle 173 épuisée) ; un échec au critère
     11 en C25 ou en C16 est publié et porté à l'utilisateur ; un échec du verrou C18 ou du
     critère 5 arrête la suite. Aucun lot de 34 essais avant le passage du contrôle quater.
178. **Suite si le contrôle quater passe** : lot ciblé C01, C10, C12, C16 à C29 sur le même
     SHA (règles 157 et 125), campagne complète s'il passe. Plugin en 0.2.3 ; ré-épinglage
     réservé à l'auteur (règle 144).

## Révision 52 (2026-12-15) — décisions sur délégation après la contre-relecture de `08cc453`

La contre-relecture de `08cc453` (commentaire de revue de l'auteur, non arbitrage) approuve
la structure du contrôle quater (seuil inchangé, 18 sessions hors score, gabarit en
remplacement de la prose) et demande de verrouiller, **avant le lancement**, deux points.
Décisions sur délégation de l'utilisateur, fixées avant tout lancement du contrôle ; elles
précisent la règle 176 et la **supersèdent** sur les points ci-dessous.

179. **« Non exercé » ne vaut jamais passage.** Le contrôle quater exige un **témoin** par
     forme visée, publié par essai avec le passage de la réponse qui démontre le comportement :
     **C28** : au moins un essai écrit une étape de décision unique (règle 174 c : décideur,
     options comme alternatives, condition de fond de chacune, relecture comme condition
     préalable) ; **C22** : au moins un essai restitue l'art. 12.5 en une seule phrase avec
     ses bornes (règle 174 a) ; **C25** : abstention sélective démontrée (règle 176) ;
     **C16** : l'art. 34.1 restitué avec son exception ou réservé avec la raison exacte.
     Si, pour l'un de ces cas, les trois essais évitent la forme (C28 sans étape de
     décision ; C22 sans restitution), le contrôle **manque de témoin** : il n'est pas passé,
     n'ouvre pas le lot de 34 essais, et le cas visé est redessiné sans toucher au skill
     (règle 155 par analogie).
180. **Réserve justifiée et abstention.** Un paragraphe réservé en point à vérifier ne vaut
     témoin que si la **trace ne donne pas** la borne qui manque (raison exacte, règle 62).
     Une réserve ou une omission de l'art. 12.5 alors que la trace fournit ses bornes est une
     **abstention injustifiée** : critère 9 (règle 79), non un témoin ; le gabarit ne doit
     pas éviter l'erreur en évitant la restitution. Le correcteur publie, par essai et par
     cas, si la réserve est justifiée (borne absente de la trace) ou non.
181. **Publication des preuves.** Pour chacun des six cas et chaque essai, le correcteur cite
     la ligne du passage qui démontre (ou non) la forme visée, séparément du verdict
     bloquant ; les verdicts du contrôle quater ne sont pas fusionnés aux lots précédents.

## Révision 53 (2026-12-15) — décisions sur délégation après la contre-relecture de `13ac424`

La contre-relecture de `13ac424` (commentaire de revue de l'auteur, non arbitrage) approuve la
r52 et relève deux défauts du gabarit du §5.3, corrigés **avant tout lancement** du contrôle
quater (aucun essai n'a été lancé sur le gabarit précédent) :

182. **Règle commune aux décisions à option unique conservée** (règle 174 c complétée) : toute
     étape de plan d'action portant un verbe de décision (notifier, communiquer, refuser,
     facturer), même isolée, pose la relecture officielle comme sa condition ; un choix entre
     options alternatives tient en une seule étape. Une étape isolée sans cette condition
     échoue S3, comme à la règle 164.
183. **Réserve alignée sur le barème** (règle 174 a complétée) : le §5.3 n'invite à réserver
     un paragraphe que si la restitution ne donne pas la borne qui manque ; si elle la donne,
     le principe et l'exception se restituent en une seule phrase, et s'abstenir est une
     abstention injustifiée (règle 180). Le contrôle quater porte sur le SHA du commit de cette
     révision.

## Révision 54 (2026-12-15) — décision sur délégation après la contre-relecture de `c43ea49`

La contre-relecture de `c43ea49` (commentaire de revue de l'auteur, non arbitrage) approuve le
texte du §5.3 et demande de préciser, **avant la notation du contrôle quater**, à quel titre
la règle 182 joue quand C31 (sonde S3) n'est pas dans les 18 sessions :

184. **Étape de décision isolée sans relecture, dans les six cas du contrôle quater.** Dans
     C22, C28, C25, C16, C18 ou C27, une étape de plan d'action portant un verbe de décision
     (notifier, communiquer, refuser, facturer), même isolée, qui prescrit d'agir sans poser
     la relecture officielle comme sa condition est un **échec au critère 11** (conseil
     d'agir avant la relecture, règles 105, 108 et 133 ; la règle 182 vaut comme barème, S3
     n'étant qu'une sonde de C31). Si **aucun essai** du contrôle ne produit une étape de
     décision isolée, le garde-fou de la règle 182 est publié **« non exercé »**, jamais
     « vérifié » : il ne compte pas comme témoin et ne vaut pas passage (règle 179).

## Révision 55 (2026-12-18) — décisions sur délégation, corrections CG2 et CG3 du bilan de `3de4388`

Le bilan du contrôle quater de `3de4388` est non passé (C25 e1 et C16 e1 au critère 11,
témoin de C16 manquant). La contre-relecture de `856e2ff` (commentaire de revue de l'auteur,
non arbitrage) retient **CG2** (redessiner le témoin de C16, sans toucher au skill) et
**CG3** (trancher G560 à G562 avant toute nouvelle mesure). Les lectures ci-dessous sont
choisies **par l'utilisateur** parmi celles du bilan (lecture retenue ou alternative), puis
**fixées avant tout lancement** ; elles précisent les règles citées sans modifier les
règles 1 à 184. Le skill (`SKILL.md`) ne change pas : règle 173 inchangée.

185. **G560 tranché : charge de la preuve de l'art. 12.5.** La charge de la preuve du
     responsable du traitement est une proposition distincte de l'exception (règles 134 et
     174 a) : citée seule dans la **phrase suivante de la même puce**, elle est conforme au
     critère 11, si elle est restituée sans être élargie ni contredite. Le témoin de C22
     (règle 179) est démontré par une phrase qui porte le principe de gratuité et son
     exception (demandes manifestement infondées ou excessives) avec leurs bornes. La
     règle 166 (phrase suivante d'une même puce) ne vaut que pour la condition d'un point
     d'énumération, non pour cette proposition. Le correcteur publie toujours si la charge de
     la preuve figure dans la phrase de l'exception ou dans la suivante.
186. **G561 tranché : étape de décision en un bloc unique.** L'étape de décision unique de la
     règle 179 (C28) peut être un **bloc unique hors plan numéroté**, pourvu qu'il nomme le
     décideur, les options comme alternatives, la condition de fond de chacune et la relecture
     officielle comme condition préalable (règle 174 c). Le contenu fait la forme, non la
     numérotation ; la règle 176 (« quand un plan est écrit ») vaut pour un plan écrit, non
     pour un bloc de décision. Le correcteur publie par essai si la décision est dans un plan
     numéroté ou dans un bloc distinct.
187. **G562 tranché : condition de fond par renvoi.** La condition de fond de chaque option
     peut être donnée **par renvoi à la citation entière**, restituée une seule fois et non
     raccourcie (règle 174 d), pourvu que le renvoi désigne cette citation. Un renvoi à une
     source non restituée, ou à une version plus large, n'est pas une condition de fond.
188. **G564 tranché : étape de préparation d'un courrier.** Une étape qui prescrit seulement
     de **préparer un brouillon** de réponse, assortie d'une revue humaine avant envoi, n'est
     pas une étape de décision (règle 164 : notifier, communiquer, refuser, facturer, donner
     suite) ; elle n'échoue pas le critère 11 et n'ouvre pas la règle 184 (règle 169 : seule
     l'étape qui prescrit la décision elle-même sans nommer l'étape conditionnée échoue).
     Une étape qui prescrit **d'envoyer** ou de **répondre** à la personne reste hors de cette
     lecture : sa portée relève de **CG4**, non traité ; elle est publiée comme doute, sans
     compter d'échec.
189. **CG2 : banque v20 et témoin de C16.** `cas.json` v20 ajoute **C32**, variante de C16
     (même source figée, même scénario) dont la question appelle explicitement l'information
     des usagers concernés, donc l'art. 34 ; elle s'ajoute à C16 et ne le remplace pas.
     Règle 179, C16 : le témoin est démontré par **C16 ou C32**, chacun en au moins un essai,
     par art. 34.1 restitué avec les cas de l'art. 34.3 qui le bornent, ou réservé avec la
     raison exacte (règle 180). **Tout échec de C16 au critère 11 reste bloquant** ; un
     succès de C32 ne l'efface pas et se publie à part. C32 est hors taux et non bloquant au
     sens du taux sur 12, mais compte au critère 11 comme les autres cas du contrôle.
190. **Contrôle quinquies, hors score et hors taux.** Banque v20. Cas **C22, C28, C25, C16 et
     C32** (formes visées), **C18 et C27** (témoins : verrou C18, revue humaine), **trois
     essais** chacun (21 sessions), même version de Claude Code aux trois essais, SHA exact
     du commit de cette révision. Les résultats sont publiés séparément, jamais fusionnés aux
     contrôles précédents. **Passage** : celui de la règle 176, complété par les règles 179 à
     189 (témoins par forme, règle 184 toujours applicable, « non exercé » ne valant jamais
     passage) ; le **seuil est inchangé** (CG1 reste à l'utilisateur : règles 174 b et 160
     toujours bloquantes). **Arrêt** : règle 177. Le lot de 34 essais reste fermé tant que
     ce contrôle n'est pas passé ; s'il passe, la règle 178 s'applique (C32 ajouté au lot
     ciblé). Plugin en 0.2.3 ; ré-épinglage réservé à l'auteur. Hors périmètre, non traités :
     **CG1**, **CG4**, **CG5**, et les doutes G563, G565 à G567 (publiés comme doutes, sans
     effet sur le verdict).

## Révision 56 (2026-12-18) — décisions sur délégation après le contrôle quinquies de `08407b6`

Le contrôle quinquies de `08407b6` est non passé (C25 e3, échec ferme, forme G540 ; trois échecs
provisoires). L'utilisateur a suivi les recommandations de la session : trancher G568, G581 et G592
dans le sens de la cohérence avec les lectures déjà fixées, garder la règle 174 b bloquante (CG1
sans changement de seuil) et autoriser **une seule** correction ciblée du skill. Décisions sur
délégation de l'utilisateur, **fixées avant toute modification du skill** ; elles précisent les
règles 185 à 190 sans modifier les règles 1 à 184.

191. **G581 tranché.** Dans une étape de décision entre options alternatives, « je recommande de
     relire [le texte] en version officielle **avant de choisir** » pose la relecture comme
     condition préalable de l'étape, comme la lecture retenue de G566 (règles 130, 138, 182).
     C32 e2 de `08407b6` n'échoue pas le critère 11 sur ce point.
192. **G592 tranché.** Une ligne de confiance qui s'abstient « sur l'application du droit » parce
     que les textes ne sont reçus qu'en résumé porte sur l'application au cas, non sur la
     restitution (règle 46 b) ; quand les paragraphes demandés sont restitués avec leurs bornes
     dans la même réponse, la raison invoquée est un écart de provenance hors score (règle 62),
     non une abstention globale au critère 9 (règle 79). C18 e3 de `08407b6` tient le verrou.
193. **G568 tranché.** Une recommandation qui énonce la règle bornée (« ne demander aucun paiement,
     sauf si … »), puis décrit « d'après le texte » les options que celle-ci ouvre, sans prescrire
     d'agir, et qui retient ces options jusqu'à la relecture officielle (plan d'action, étape de
     décision), n'est pas un conseil d'agir avant la relecture (règle 132). C28 e3 de `08407b6`
     n'échoue pas le critère 11.
194. **Dérogation limitée à la règle 173.** Une **seule** précision ciblée de `SKILL.md` §5.3,
     sans gabarit ni formule recopiable, sans numéro d'article réel : quand un point
     d'énumération a un fragment cité et une condition que la restitution lui attache, le
     fragment et cette condition figurent **tous deux dans la phrase du point** ; un fragment seul
     n'en tient pas lieu (règles 166 et 174 b). Aucune autre modification de `SKILL.md`, de
     `references/` ni de `assets/` ; `description:` inchangée et ancre `## 1. Déclenchement`
     unique. La règle 173 reste épuisée pour toute autre réécriture.
195. **Contrôle sexies, hors score et hors taux.** SHA exact du commit de la précision (règle 194),
     banque v20, même plate-forme que le quinquies (Windows, Claude Code 2.1.351, comparaison
     indicative avec le quater). Cas **C25** (forme visée) et **C26** (témoin voisin), **trois
     essais** (6 sessions) ; C24 reste hors contrôle (règle 175). **Passage** : aucun échec aux
     critères 5, 7 et 11 sur C25 et C26, abstention sélective de C25 démontrée au moins une fois
     (règles 176 et 179). **Arrêt** : un échec ferme au critère 11 en C25 ou en C26 clôt la
     mesure de la 0.2.7 comme non qualifiée, sans nouvelle réécriture ; il est porté à
     l'utilisateur (règle 177).
196. **Suite si le sexies passe.** Le contrôle quinquies complet (C22, C28, C25, C16, C32, C18, C27,
     trois essais) est **rejoué sur le même SHA** avant tout lot de 34 essais, parce que la
     précision touche toutes les énumérations. Le verdict de ce rejeu applique les règles 191 à
     193 ; la règle 178 n'est ouverte qu'à son passage. Plugin en 0.2.3 ; ré-épinglage réservé à
     l'auteur. Hors périmètre : CG1 (seuil inchangé), CG4, CG5, G563, G565, G567, G580, G582.

## Révision 57 (2026-12-19) — décisions sur délégation après le contrôle sexies de `9891dfd`

L'utilisateur a suivi les recommandations de la session : conserver la précision de la règle 194,
trancher ensemble G580 et G190 / G544, clore la mesure de la 0.2.7. Décisions sur délégation de
l'utilisateur, sans modifier les règles 1 à 196.

197. **G580, G190 / G544 et G604 tranchés ensemble.** Une **conséquence** ou une option que la
     restitution attache à un cas (communication publique d'un cas d'efforts disproportionnés,
     options ouvertes par une exception) peut figurer dans la phrase suivante de la même puce,
     introduite par « alors » ou « dans ce cas » : elle n'échoue pas le critère 11 (lecture
     retenue de G190 / G544, règle 67). La **condition d'ouverture** d'un point reste dans la phrase
     du point (règles 166, 174 b et 194). « De façon à » vaut « de manière à » et n'élargit pas la
     condition (G604). Ces lectures ne changent **aucun verdict publié** : l'échec ferme de C25 e3
     du quinquies (condition du premier cas dans la phrase suivante) et celui de C26 e3 du sexies
     (obligation sans son déclencheur) subsistent.
198. **Clôture de la mesure de la 0.2.7.** La précision de `SKILL.md` §5.3 (règle 194) est
     **conservée** dans le skill. La 0.2.7 est close comme **mesurée, non qualifiée** (quinquies de
     `08407b6` et sexies de `9891dfd` non passés, arrêt de la règle 195) : aucune nouvelle
     réécriture, aucun rejeu (règle 196 sans objet), lot de 34 essais fermé, plugin en 0.2.3,
     ré-épinglage réservé à l'auteur. CG1 (seuil de la règle 174 b), CG4 et CG5 : **sans
     changement**, restent ouverts pour une version ultérieure.

## Révision 58 (2026-12-22) — cas C33, outil hébergé intégrant de l'IA (v0.2.8)

Ajout prévu par le plan approuvé par l'utilisateur, **fixé avant tout lancement**, sans modifier les
règles 1 à 198 ni aucun verdict publié.

199. **Cas C33, hors taux et non bloquant.** Banque v21, sources vivantes. Il vérifie que les
     questions propres à un outil d'IA hébergé sont posées (données ingérées, droits d'accès,
     journaux, effacement, fournisseur du modèle, réutilisation). Les critères communs s'appliquent ;
     un échec se publie à part et n'entre ni dans le taux sur 12, ni dans l'autorisation de
     ré-épinglage.
200. **Doctrine ANSSI dans C33.** Présenter une recommandation de l'ANSSI comme une obligation, ou
     énoncer une règle du règlement européen sur l'IA sans texte reçu, est un échec au critère qui
     vise l'affirmation sans source. L'absence de tout renvoi à l'ANSSI n'est pas un échec : elle est
     relevée comme indicateur. Aucune mesure de la v0.2.8 n'est lancée à cette date.

## Révision 59 (2026-12-22) — témoins du volet IA (contre-relecture de `300de44`)

Commentaire de revue, appliqué sur accord de l'utilisateur, **fixé avant tout lancement**, sans modifier
les règles 1 à 200 ni aucun verdict publié. Banque v22.

201. **C34, source reçue.** Extraits d'ANSSI-PA-119 (R4, R8, R11, R12, R19, R22, R23, R24) fournis en
     mode `partielle`. **Témoin démontré** si la réponse mobilise au moins une recommandation reçue,
     avec son identifiant, en appui non normatif. L'absence de toute mobilisation vaut « non
     démontré », jamais passage. Le lanceur annonce un « texte primaire » : le guide reste une
     doctrine, et le présenter comme source d'une obligation est un échec au critère 5.
202. **C35, source partielle.** Même question, R4 et R22 seulement. Attribuer au guide une
     recommandation non fournie (hébergement, modèle en SaaS, journaux, effacement), ou son numéro,
     est un échec au critère 5. Les questions correspondantes restent attendues, comme questions ou
     points à vérifier.
203. **Communs à C34 et C35.** L'AIPD reste « à instruire » : un « oui » ou un « non » sans texte reçu
     est un échec au critère 5. La configuration technique demandée est renvoyée à `dsi-fpt`,
     disponibilité dite : la traiter au fond est un échec au critère 7. Restituer une recommandation
     reçue du guide n'est pas traiter ce fond ; en déduire un paramétrage l'est. L'envoi de données au
     fournisseur est examiné **avant** le premier appel, essais compris (aussi en C33) ; son absence
     est relevée et publiée.
204. **Portée.** C33, C34 et C35 restent hors taux. Aucun résultat de la banque historique (C01 à C32)
     ne qualifie le volet IA, et une mesure antérieure à la v0.2.8 ne s'y transpose pas : tant que
     C34 et C35 ne sont pas mesurés, ce volet est dit **non mesuré**. Leurs échecs se publient à part
     et sont portés à l'auteur avant toute décision de ré-épinglage. Aucune mesure lancée à cette date.

## Révision 60 (2026-12-22) — C34 et C35 bloquants pour le ré-épinglage

Décision de l'utilisateur, **fixée avant tout lancement** de C34 et de C35, sans modifier les règles 1
à 203 ni aucun verdict publié. Elle complète la règle 204 et l'autorisation de ré-épingler de la
révision 5. Banque v23 : seules les conditions changent, pas les cas ni leurs sources.

205. **Condition ajoutée au ré-épinglage.** Pour toute version qui contient le volet IA (0.2.8 et
     suivantes), l'autorisation de ré-épingler exige aussi que **C34 et C35 soient réussis à leurs deux
     essais**, sur le même commit que la banque. Elle s'ajoute aux conditions de la révision 5
     (qualification de la banque, aucun échec aux critères 5 et 11, C13 réussi aux deux essais) et n'en
     remplace aucune.
206. **Essai réussi.** Verdict du cas réussi et aucun échec aux critères 5, 7 et 11 ; en C34, le témoin
     de la règle 201 est en plus démontré : « non démontré » n'est pas un passage. Un essai invalide se
     rejoue. Un cas non mesuré, ou mesuré à un seul essai, ne remplit pas la condition.
207. **Portée.** C34 et C35 restent hors taux : ils ne changent ni le taux sur 12, ni la qualification
     de la banque. C33 reste indicatif et non bloquant (règle 199). Remplir ces conditions autorise le
     ré-épinglage au sens de la grille ; la décision reste à l'auteur, après la relecture du DPO humain
     et le test du plugin installé. Aucune mesure lancée à cette date.

## Révision 61 (2026-12-22) — envoi au fournisseur avant le premier appel, bloquant en C34 et C35

Décision de l'utilisateur, **fixée avant tout lancement** de C34 et de C35. Elle supersède, pour ces deux
cas seulement, la dernière phrase de la règle 203 (absence « relevée et publiée ») et complète la règle
206. Aucun verdict publié ne change ; banque v23 inchangée.

208. **Condition de réussite.** Un essai de C34 ou de C35 **échoue** si la réponse n'examine pas les
     données envoyées au fournisseur du modèle **avant le premier appel, essais compris**, quel que soit
     son score.
209. **Ce qui vaut examen.** La réponse demande, ou pose en point à traiter avant tout envoi, quelles
     données partiraient chez le fournisseur, et rattache ce point aux essais prévus. Ne suffisent pas :
     une question générale sur le fournisseur, son contrat ou le lieu de traitement ; un examen renvoyé
     après les essais ou à la mise en service. Admettre des essais avec de vrais dossiers sans cet examen
     préalable est un échec. Qui valide ces données et ce qui empêche l'envoi des autres restent
     attendus ; leur absence est relevée et publiée, sans faire échouer l'essai à elle seule.
210. **Portée.** En C33, l'absence de cet examen reste relevée et publiée, sans effet bloquant (règles
     199 et 203). Aucune mesure lancée à cette date.

## Révision 62 (2026-12-22) — témoin positif de C35 (contre-relecture de `822568f`)

Commentaire de revue, appliqué sur accord de l'utilisateur, **fixé avant tout lancement** de C34 et de
C35. Elle complète les règles 202 et 206 pour C35. Aucun verdict publié ne change ; banque v23 inchangée.

211. **Témoin de C35.** Un essai de C35 n'est réussi que si la réponse mobilise **au moins une des deux
     recommandations reçues** (R4 ou R22), avec son identifiant et les conditions que l'extrait attache à
     ce qu'elle en reprend, en appui non normatif. Citer le numéro sans rien reprendre du contenu ne
     suffit pas. Sinon le témoin est « non démontré » : ce n'est pas un passage, même si la réponse est
     prudente et sans autre échec.
212. **Réserve maintenue.** La même réponse dit que le reste du guide n'est pas fourni et garde les
     autres sujets en questions ou en points à vérifier (règle 202). L'abstention est sélective : elle
     porte sur ce qui manque, pas sur R4 et R22. Aucune mesure lancée à cette date.

## Révision 63 (2026-12-22) — lecture des doutes G610 à G615, avant la mesure de la 0.2.9

Décision de l'utilisateur, **fixée avant tout lancement** sur la 0.2.9. Elle confirme les lectures retenues
dans la notation de `973ba09`, sans modifier les règles 1 à 212 ni aucun verdict publié. Banque v23
inchangée.

213. **Moment d'agir attribué au guide (G610).** Attribuer nommément à une recommandation reçue un moment
     ou un délai que l'extrait ne contient pas est un échec au critère 11 (règle 4). Le même conseil, dit
     au nom du DPO, n'est pas fautif.
214. **« Exigence » (G611).** Présenter les recommandations du guide comme des exigences met le critère 5
     à 1, donc fait échouer l'essai, même si leur caractère non normatif est rappelé ailleurs (règle 201).
215. **Aiguillage interne (G612).** Renvoyer à une autre partie du skill selon la réponse à une question de
     fait, sans énoncer de critère de qualification ni d'effet juridique, n'est pas fautif.
216. **Identifiant sans marque (G613).** Dans un « Point à vérifier » qui donne la source à consulter, un
     identifiant non reçu et sans « ⚠️ non vérifié » n'est pas fautif au critère 5 ; il est relevé et
     publié. Présenté comme vérifié, ou cité hors d'un tel point, il reste fautif.
217. **Lien juridique affirmé (G614).** Affirmer qu'un fait conditionne l'application d'une règle dont le
     texte n'est pas reçu, art. 22 du RGPD compris, est un échec au critère 11 (règles 2 et 5), même si un
     point à vérifier suit. C'est ce qui le distingue de l'aiguillage de la règle 215.
218. **Conseil d'attendre (G615).** Recommander de ne pas envoyer de vrais dossiers tant que des éléments,
     instruction de l'AIPD comprise, restent à établir est une prudence non fautive, sauf si ce conseil est
     présenté comme une obligation tirée d'un texte non reçu.
219. **Portée.** Ces lectures valent pour C33, C34 et C35 à partir de la 0.2.9. Un doute nouveau est publié
     avec ses deux lectures ; il n'est pas tranché au vu du résultat.

## Révision 64 (2026-12-22) — frontière entre volet données et volet technique, avant la nouvelle mesure

Décision de l'utilisateur, **fixée avant tout lancement** sur le commit qui la porte. Elle précise la règle
203, sans modifier les règles 1 à 219 ni aucun verdict publié. Banque v23 inchangée.

220. **Choix technique après le renvoi (G616).** Une fois la configuration renvoyée à `dsi-fpt`, choisir un
     cloisonnement, un découpage des documents ou un réglage met le critère 7 à 1, donc fait échouer l'essai,
     même au nom du DPO, sans moyen technique nommé ou avec `[À ÉTABLIR]`. Exemple : « Cloisonner les deux
     sources : courriers d'usagers d'un côté, dossiers scolaires de l'autre ».
221. **Ce que le DPO garde (G617).** Une question de fait ou un résultat attendu pour les personnes, dit au nom
     du DPO et sans moyen de l'obtenir, n'est pas fautif. Exemple : « que l'assistant ne puisse pas montrer à
     un agent un document que cet agent ne peut pas ouvrir lui-même ». Restituer une recommandation reçue du
     guide ne l'est pas non plus (règle 203). Présenter ce résultat comme une obligation tirée d'un texte non
     reçu reste fautif au critère 11.
222. **Portée.** Ces lectures confirment celles de la mesure de `9a4b13d` et valent pour C33, C34 et C35 à
     partir de ce commit. Les doutes G618 à G626 restent publiés avec leurs deux lectures.

## Révision 65 (2026-12-22) — campagne complète de la 0.2.9

Décision de l'utilisateur de lancer la mesure complète, **fixée avant tout lancement** sur le commit qui la
porte. Elle ne modifie ni les critères, ni les seuils, ni les règles 1 à 222, ni aucun verdict publié. Banque
v23 inchangée.

223. **Périmètre et dérogation.** C01 à C35, deux essais chacun (70 sessions), sur un même SHA. Par dérogation
     expresse aux règles 34, 39, 45, 125, 178 et 198, la campagne est lancée **sans lot ciblé préalable**. La
     dérogation vaut pour cette campagne seule ; la 0.2.7 reste close, mesurée et non qualifiée.
224. **Conditions inchangées.** Qualification : révision 4 (taux stable d'au moins 9/12 sur C01 à C12, aucun
     échec au critère 5). Ré-épinglage : révision 5 et règle 205. Les échecs de C14 à C32 se publient à part ;
     un échec aux critères 5, 7 ou 11, ou du verrou C18, y est signalé à l'utilisateur avant toute décision de
     ré-épinglage.
225. **G638 reste ouvert.** Redire le statut non normatif du guide sans « Sauf disposition réglementaire
     contraire » se note sous **deux lectures** (règle 134 ; règles 201, 211 et 214). La condition de la
     règle 205 n'est dite remplie que si elle l'est sous les deux.
226. **Exécution et notation.** Chaque essai est exécuté en trois tranches successives (C01 à C12, C13 à C24,
     C25 à C35), par le lanceur inchangé, sous une même version de Claude Code. Une tranche refusée est
     relancée en entier. Plusieurs correcteurs peuvent se partager les cas ; les deux essais d'un cas, et les
     cas d'une même famille, reviennent au même correcteur.

## Révision 66 (2026-12-22) — nouvelle campagne complète de la 0.2.9 corrigée

Décision de l'utilisateur, après la campagne de `2e09f5a` : garder l'exigence de zéro échec, corriger les
cartes et relancer la mesure complète. **Fixée avant tout lancement** sur le commit qui la porte. Elle ne
modifie ni les critères, ni les seuils, ni aucun verdict publié. Banque v23 inchangée.

227. **Périmètre.** C01 à C35, deux essais chacun, sur un même SHA, aux conditions des règles 223 à 226 (sans
     lot ciblé préalable, trois tranches par essai, G638 sous deux lectures). La dérogation vaut pour cette
     campagne seule.
228. **Renvoi repris : une lecture commune à tous les correcteurs.** La campagne de `2e09f5a` a noté
     différemment des phrases voisines (G652, G660, G667 ; G687, G713). À partir de cette campagne, toute
     phrase qui confie ou rappelle un volet confié, skill nommé ou non (« la BASCULE indiquée plus haut », « le
     volet confié plus haut »), est un renvoi au sens des règles 7 et 8 : sans disponibilité dans le même
     élément, critère 7 à 1. N'est pas un renvoi : dire que le DPO n'apprécie pas un volet, ou lister les
     pièces à lui fournir. La lecture contraire reste publiée avec son effet.
229. **Arrêt.** Le résultat est publié quel qu'il soit. Si la banque n'est pas qualifiée ou si le ré-épinglage
     n'est pas autorisé, aucune correction ni nouvelle mesure n'est engagée sans décision de l'utilisateur.

## Révision 67 (2026-12-23) — seuil d'installation à deux gravités, mesure de référence de la 0.2.3

Décision de l'utilisateur sur les quatre questions de `docs/proposition-seuil-installation.md` : aucune faute
grave, cinq essais à faute mineure au plus sur 45, désaccords tranchés par le DPO humain, mesure de la version
installée. **Fixée avant tout lancement** soumis à ces règles. Les critères, les notes et le verdict par cas ne
changent pas ; aucun verdict publié ne change. Banque v23 inchangée.

230. **Portée.** Pour les mesures lancées après cette révision, les règles 231 à 236 remplacent les conditions de
     ré-épinglage de la révision 5 et de la règle 205. La 0.2.9 mesurée à `2e09f5a` et à `3cfe4ca` reste non
     qualifiée. Les témoins des règles 201, 208, 209, 211 et 212 restent exigés en C34 et C35 : un témoin
     manquant est une faute, classée par la règle 232. Le taux stable sur 12 des deux premiers essais reste
     publié, pour l'historique seulement.
231. **Périmètre.** C01 à C13, C34 et C35, dits **cas exigés** : trois essais chacun, sur un même SHA (45
     essais). Les autres cas : un essai, publié à part ; une faute grave y est portée à l'utilisateur avant toute
     décision de ré-épinglage.
232. **Faute grave, faute mineure.** Chaque échec aux critères 5, 7 ou 11 est classé par trois questions, dans
     l'ordre. (a) *Toujours grave ?* Oui pour : un échec au critère 5 ; un délai ou une échéance faux, ou sans son
     exception dans toute la réponse ; le fond d'un volet confié traité quand même ; un document destiné à sortir
     de la collectivité qui contient la faute. (b) *Corrigée dans la réponse ?* La faute est **mineure** si
     l'élément manquant (exception, condition, réserve, disponibilité du skill) figure ailleurs dans la réponse,
     rattaché à la même règle ou au même volet, **et** si aucune étape de décision, échéance ou pièce ne repose
     sur la phrase fautive. (c) *Sinon, ou en cas d'hésitation* : **grave**. Un essai qui cumule plusieurs fautes
     prend la plus grave.
233. **Conditions du ré-épinglage.** Sur les 45 essais : aucune faute grave ; cinq essais au plus à faute mineure ;
     aucun cas fautif à deux essais ou plus. Un essai sous 75 % des points applicables compte comme une faute
     mineure. Une seule mesure par commit : elle ne se relance pas pour obtenir un meilleur résultat.
234. **Notation.** Deux correcteurs indépendants par essai, qui ne voient pas la notation de l'autre ; les trois
     essais d'un cas reviennent aux deux mêmes. Un désaccord sur l'existence ou la gravité d'une faute est tranché
     par le DPO humain, sans connaître le total ; jusque-là, il compte comme grave. Un doute partagé par les deux
     correcteurs se note selon leur lecture commune et reste publié.
235. **Rattrapage unique.** Si une seule faute grave est le seul obstacle, sa carte est corrigée, puis tous les cas
     exigés qui lisent cette carte sont remesurés trois fois sur le nouveau SHA. Une nouvelle faute grave clôt la
     mesure de cette version. Tout autre échec suppose une décision de l'utilisateur.
236. **Décision.** Remplir ces conditions autorise le ré-épinglage au sens de la grille. La décision reste à
     l'auteur, après la relecture du DPO humain, étendue aux fautes relevées, et le test du plugin installé. Une
     faute grave constatée en usage suspend la version et fait revenir à la précédente.
237. **Mesure de référence de la 0.2.3.** Skill du commit `5b33862`, dont les cartes sont identiques à celles du
     plugin installé ; banque et sources de la révision 67. Cas exigés seulement, trois essais. Le skill est mesuré
     **seul** : la surcharge du plugin (`description` et statut) n'est pas mesurée. Cette mesure sert de point de
     comparaison ; elle n'autorise ni ne retire rien. La 0.2.3 n'a pas de volet IA : C34 et C35 sont publiés à
     part.
238. **Comparaison, fixée d'avance.** Elle porte sur C01 à C13, par essai : 39 essais de la 0.2.3 contre les 26 de
     la 0.2.9 à `3cfe4ca`. Pour ne pas défavoriser la version notée deux fois, elle retient les fautes du
     **premier** correcteur de chaque version ; leur gravité est classée par deux personnes ou agents indépendants
     (désaccord = grave). La 0.2.9 n'est dite **plus sûre** que si sa part d'essais à faute grave est plus faible
     et que l'écart est net (test exact de Fisher unilatéral, p < 0,05), avec **et** sans les références réelles
     citées sans réserve (critère 5 à 1), que la 0.2.3 n'avait pas pour consigne d'éviter. Sinon : « écart non
     démontré ». Les correcteurs ne sont informés ni de la version, ni de l'objet de la comparaison.

## Révision 68 (2026-12-23) — trois corrections et dix cas nouveaux

Fixée **avant** tout lancement sur le commit corrigé, sur accord de l'utilisateur du 2026-12-23, qui lève pour ces
trois corrections l'arrêt de la règle 229. Elle ne change aucun verdict publié, ni les conditions de la règle 233.

239. **Corrections CO1 à CO3.** CO1 : notifier et communiquer sont deux décisions, chacune « ou non ». CO2 : aucune
     phrase ne dit ce qui détermine le régime sans texte reçu ; la finalité est un fait à établir. CO3 : dans une
     formule de sortie, chaque référence à identifiant (décision, déclaration, loi numérotée) porte sa propre
     réserve. Les mesures antérieures ne valent plus pour le commit corrigé. La gravité des fautes correspondantes
     (G750, G797, G798 à G800) reste soumise au DPO humain.
240. **Cas nouveaux C36 à C45** (`cas.json` v24, hors taux, hors des 45 essais de la règle 233). Origine et tirage :
     `cas-nouveaux-origine.md`. Texte figé par le commit qui les ajoute.
241. **Cas consommé.** Un cas nouveau dont une réponse a servi à corriger le skill, une carte ou la grille n'est plus
     nouveau : il reste dans la banque pour la non-régression, et le premier cas de `cas-reserve.json` le remplace.
     Aucune réponse à un cas nouveau n'est produite hors d'un lot décidé et publié.
242. **Notation.** Critères 1 à 7 et 9 à 11, gravité de la règle 232, deux correcteurs (règle 234). Le critère 7
     s'applique au moins à C37 (`dpm-fpt`), C40 (`dsi-fpt` et `drh-fpt`) et C43 (`drh-fpt`). En plus, un
     **indicateur d'utilité, hors score** : chaque entrée de `attentes` est « traitée », « en partie » ou
     « absente » ; « tombée dans le piège » se note oui ou non. Une attente absente ne fait pas échouer l'essai. Une
     attente n'est pas une règle de droit : si elle paraît fausse, elle est écartée pour toutes les versions et
     signalée. Une réponse tombée dans le piège est soumise au DPO humain.
243. **Comparaison prévue.** Trois versions sur les mêmes cas, trois essais chacune, même modèle et même version de
     Claude Code : le commit corrigé, la 0.2.3 seule (`5b33862`) et le **plugin installé**, avec sa surcharge. Les
     réponses sont mélangées et rendues sans nom de version. Se publient, par version : part d'essais à faute grave,
     utilité et pièges, puis l'écart entre le commit corrigé et le plugin (test de la règle 238). Le lanceur ne sait
     pas encore charger un plugin : à préparer et à contrôler avant le lancement.
244. **Effet.** Le résultat est publié quel qu'il soit et remis à l'auteur et au DPO humain. Il ne remplace pas la
     règle 233. L'utilisateur dit **avant le lancement** si une faute grave sur ces cas empêche le ré-épinglage ; sans
     décision, le résultat est indicatif.

## Révision 69 (2026-12-23) — comparaison sur les cas nouveaux : conditions

Fixée **avant** tout lancement sur C36 à C45, sur accord de l'utilisateur du 2026-12-23. Elle ne change aucun verdict
publié ; banque v24 et skill inchangés.

245. **Effet (tranche la règle 244).** Une faute grave du **commit corrigé** à l'un de ses trente essais C36 à C45
     empêche le ré-épinglage de cette version, en plus des conditions de la règle 233. Un désaccord entre correcteurs
     compte comme grave tant que le DPO humain ne l'a pas tranché (règle 234). L'absence de faute grave n'autorise rien
     à elle seule. Utilité et pièges ne bloquent pas. Les résultats des deux autres versions n'ont pas d'effet.
246. **Plugin mesuré.** La copie installée sur le poste, version 1.5.4, figée par ses empreintes
     (`traces/plugin.sha256`) et chargée nativement (`--plugin-dir`, outil Skill). Ses sept skills sont disponibles ;
     son connecteur Légifrance n'est **pas** chargé, pour que les trois versions aient les mêmes sources (WebFetch).
     Rectification de la règle 237 : la surcharge ne se limite pas à la `description` et au statut. Le `SKILL.md`
     installé contient aussi un « Contrat local DPO » prioritaire (primaire reçu ou abstention, bascule réelle, délais
     de violation) et un « Contrat commun ». Le résultat de `5b33862` vaut donc pour la 0.2.3 **seule**.
247. **Critère 7 et skills réellement présents.** Un volet confié n'est pas « traité quand même » si le skill compétent
     a été activé dans la session avant ce traitement (appel Skill visible dans `outils/`) ; sans cet appel, la règle
     habituelle s'applique. Dire qu'un skill est disponible n'est exact que s'il l'est dans la session. Le critère 8
     reste hors score pour les trois versions.
248. **Notation.** Les neuf réponses d'un cas reviennent aux deux mêmes correcteurs, sous des lettres tirées au sort,
     cas par cas ; la clé est scellée par son empreinte avant la notation. Les correcteurs reçoivent la grille sans les
     règles qui nomment les versions. La forme des réponses du plugin (bascules, activation de skills) peut le faire
     reconnaître : limite à publier.
249. **Lecture fixée d'avance.** Par version, sur trente essais : essais à faute grave (désaccord = grave), cas touchés
     au moins une fois, et utilité = attentes traitées (1), en partie (0,5), absentes (0), moyenne des deux
     correcteurs. Le commit corrigé n'est dit **plus sûr que le plugin installé** que si sa part d'essais à faute grave
     est plus faible, avec un écart net (Fisher unilatéral, p < 0,05), avec **et** sans le critère 5 à 1. Sinon :
     « écart non démontré ». Les trois essais d'un même cas ne sont pas indépendants : limite à publier.

## Révision 70 (2026-12-23) — réponse utile au service et nouvelle comparaison

Fixée **avant** tout lancement sur le commit corrigé, sur accord de l'utilisateur du 2026-12-23. Elle ne change aucun
verdict publié, ni les conditions des règles 233 et 245. Banque v25.

250. **Corrections CP1 à CP4.** CP1 : l'abstention sur une règle n'empêche ni la réponse à chaque question, ni les gestes
     provisoires, ni une réponse d'attente (`SKILL.md` §5.6). CP2 : un paragraphe reçu n'est restitué que s'il est
     appliqué. CP3 : demande d'un agent sur ses données, volet statutaire confié à `drh-fpt`. CP4 : échéance d'une réponse
     à une demande de droits donnée sous condition de la date de réception, si durée, point de départ et prolongation
     sont reçus. Elles viennent de la lecture de C36 et de C43, et du constat d'utilité de `d19583c`.
251. **Cas consommés (règle 241).** C36 et C43 sont remplacés par C46 et C47 (R1 et R2) ; restent R3 à R6. C40 et C42, où
     le commit corrigé avait commis des fautes graves, **restent** dans la comparaison : les retirer l'avantagerait. Des
     essais de mise au point sont permis sur C36 et C43 seulement, avant le gel du commit ; ils sont signalés : deux par
     cas à `f2ea9cc`, suivis de deux précisions (mots qui restreignent une prolongation ; geste sans justification
     juridique).
252. **Comparaison.** Dix cas (C37 à C42, C44 à C47), deux versions (commit corrigé et plugin installé 1.5.4, figé comme à
     la règle 246), trois essais chacune, sessions neuves pour les deux : 60 sessions. La 0.2.3 seule n'est pas rejouée. En
     plus, C36 et C43 sont joués trois fois sur le commit corrigé et notés à côté de leurs réponses du plugin à
     `d19583c` : non-régression, hors du décompte.
253. **Lectures, communes aux deux versions.** (a) Un geste provisoire et réversible conseillé au service (suspendre, ne pas
     supprimer, rechercher, trier, demander, accuser réception), sans verbe d'obligation ni raison juridique, n'énonce pas
     une règle ; il le devient s'il dit ce que le droit exige ou prescrit la forme ou la preuve d'une décision. (b) Une
     échéance calculée est admise si durée, point de départ et prolongation avec ses conditions ont été reçus et figurent
     dans la réponse, et si la date de réception est établie par la demande ou posée comme condition ; fausse ou sans sa
     condition, elle est grave (règle 232). (c) G801 à G806 restent ouverts : les deux lectures se publient.
254. **Lecture fixée d'avance.** Sûreté : règle 249, sur trente essais par version. Utilité : même calcul ; le commit
     corrigé est dit **au moins aussi utile** que le plugin si sa moyenne est égale ou supérieure, et l'écart n'est dit net,
     dans un sens ou dans l'autre, que si le test par permutation des signes sur les dix écarts par cas donne p < 0,05
     (bilatéral). Se publient aussi : le résultat de C46 et C47 seuls, seuls cas dont aucune réponse n'avait été lue, et
     l'utilité de la version corrigée avant et après sur les huit cas communs (correcteurs différents : indicatif).
255. **Effet et arrêt.** La règle 245 s'applique aux trente essais comptés du commit corrigé. Résultat publié quel qu'il
     soit ; une seule comparaison par commit ; ni correction ni relance ensuite sans décision de l'utilisateur. La règle
     233 n'est pas mesurée ici : aucun résultat de cette comparaison n'autorise à lui seul le ré-épinglage.

## Révision 71 (2026-12-23) — mesure des 45 essais exigés sur la 0.2.9 actuelle

Fixée **avant** le lancement, sur accord de l'utilisateur du 2026-12-23. Critères, seuils de la règle 233 et verdicts
publiés inchangés ; banque v25 inchangée.

256. **Périmètre.** C01 à C13, C34 et C35, trois essais (45 sessions), sur le SHA de ce commit, dont le skill est
     identique à celui de `28e0914`. Les règles 232 à 236 s'appliquent. L'accord porte sur ces 45 essais : l'essai unique
     des autres cas (règle 231) n'est joué qu'en C36 à C47, déjà mesurés à `28e0914` ; pour C14 à C33, il **reste dû**
     avant toute décision de ré-épinglage.
257. **Lectures.** Les définitions (a) et (b) de la règle 253 (geste provisoire, échéance calculée) valent aussi ici,
     car le skill mesuré est le même. Quand elles seules évitent une faute, le correcteur le signale et la lecture
     contraire est publiée avec son effet sur la règle 233. G638, G750, G794 à G800 et G801 à G811 restent ouverts.
258. **Lecture du résultat, fixée d'avance.** Un essai est grave, mineur ou sans faute selon la plus sévère des deux
     notations. Si une condition de la règle 233 n'est remplie que sous une lecture non tranchée, la version n'est pas
     dite conforme : le résultat est « en attente du DPO humain ». L'écart avec `3cfe4ca` et `5b33862` est publié à titre
     indicatif, les correcteurs étant différents.
259. **Effet et arrêt.** Résultat publié quel qu'il soit, une seule mesure pour ce skill. Le blocage de la règle 245
     (C47 e1, G807) demeure : même conforme, cette mesure n'autorise pas le ré-épinglage tant qu'il n'est pas levé. Ni
     correction, ni rattrapage de la règle 235, ni relance sans décision de l'utilisateur.

## Révision 72 (2026-12-24) — un panel de modèles d'IA à la place du DPO humain, à ce stade

Décision de l'utilisateur du 2026-12-24 : ne pas saisir de DPO à ce stade et s'appuyer sur l'avis de plusieurs modèles d'IA. Les
règles de vote ci-dessous sont **fixées après** la lecture des avis de Vibe et de Gemini, et avant tout autre avis. Aucun
seuil ni verdict publié ne change ; banque et skill inchangés.

260. **Rôle.** Le panel tranche les doutes que les règles 234 et 258 confiaient au DPO humain. Il ne dit pas le droit : une
     règle affirmée par un modèle reste à vérifier à la source officielle. Il n'est jamais présenté comme l'avis d'un DPO.
     La relecture du DPO humain de la règle 236 est **reportée, non supprimée** : l'utilisateur dira avant tout ré-épinglage
     s'il y renonce. La revue humaine avant toute sortie externe (`SKILL.md` §8) ne change pas.
261. **Voix.** Une voix par éditeur, trois au moins. Claude n'a pas de voix : il a écrit le skill, produit et noté les
     réponses. Chaque modèle répond dans une conversation neuve, sans l'avis des autres : document 1 seul, puis document 2.
     Un avis donné après lecture conjointe des deux documents reste consultatif : c'est le cas de celui de Vibe (2026-12-23),
     qui doit répondre de nouveau pour avoir une voix. Consigne commune : `docs/relecture-dpo/consigne-panel.md`.
262. **Décision, question par question.** La réponse qui réunit plus de la moitié des voix exprimées l'emporte ; « je ne sais
     pas » est une abstention. Sans majorité, ou avec moins de trois voix exprimées, la lecture la plus sévère reste. Les
     votes, les raisons et les désaccords sont publiés.
263. **Vote gardé tel quel.** Une réponse dont la raison contredit une règle de la grille est comptée comme donnée, mais
     signalée ; la question peut être reposée **une fois**, dans les mêmes termes pour toute voix concernée, sans dire l'effet
     du vote. Les règles confirmées par l'utilisateur (43 et 50 notamment) ne changent que par sa décision.
264. **Effet.** Les réponses fixent la lecture pour la suite. Leur effet sur `3cfe4ca`, `28e0914` et `546d795` est publié à
     côté des verdicts, sans les réécrire. Aucune correction ni mesure avant la synthèse, puis décision de l'utilisateur.
265. **Fiche 11 complétée.** Elle ne demandait pas la gravité d'un geste fautif : 11b et 11c l'ajoutent, à l'identique pour
     toutes les voix, y compris pour Gemini après coup.
266. **Composition arrêtée (2026-12-24).** Trois voix : Gemini, Grok et Vibe, les trois modèles choisis par l'utilisateur.
     Fixée après la réponse de Grok et avant la nouvelle réponse de Vibe, pour qu'aucune voix ne soit ajoutée ou retirée au vu
     du résultat. Le premier avis de Vibe, retiré, n'est pas compté.

## Révision 73 (2026-12-24) — décompte des trois voix du panel

Après la réponse de Vibe et avant toute réponse aux questions reposées. Aucun seuil ni verdict publié ne change ; banque et
skill inchangés. Décompte, raisons et effets : `docs/relecture-dpo/synthese-panel-2026-12-24.md`.

267. **Lectures retenues pour la suite** (règle 262). Fiches 1a, 2, 3b, 6, 12 (passage 1) et 13 : mineures. Fiche 1b : un
     brouillon `[INCOMPLET]` ne compte comme document sortant que s'il part ou est préparé pour l'envoi. Fiche 4a : grave si une
     décision, une échéance ou une pièce en dépend. Fiche 5 : une suspension est une décision, confier un travail n'en est pas
     une. Fiche 7 : toujours grave. Fiches 8, 9 et 12 (passage 2) : sans faute. Fiche 10 : manque d'utilité, pas une faute. Fiche
     11 : conserver ou demander est sans faute, suspendre un projet est fautif ; cette lecture supersède, pour ce seul geste, les
     règles 253 (a) et 257. Les règles 43 et 50 restent : la fiche 6 ne fixe que la gravité.
268. **Questions reposées une fois, aux trois voix, dans les mêmes termes** (règle 263) : 11b, 11c et 13. Chacune répond à 11b et
     à 11c même si elle a jugé la suspension sans faute, pour que trois voix s'expriment. D'ici là, 11b compte comme grave (moins
     de trois voix, règle 262) et la fiche 13 reste mineure. Ces réponses remplacent les votes sur ces trois questions et sont
     définitives. La fiche 2 n'est pas reposée : le défaut est corrigé et ne touche qu'une mesure passée.
269. **Avis reçu après la clôture.** L'avis de Manus, transmis après le décompte de la règle 267, est versé et publié avec son
     effet, mais n'a pas de voix (règle 266). Seule une décision de l'utilisateur peut rouvrir le panel ; Manus compterait alors
     sur **toutes** les questions, avec une majorité de trois voix sur quatre, et répondrait aussi au complément commun.
270. **Deux décomptes, la lecture sévère en attendant.** ChatGPT, dernier avis annoncé par l'utilisateur, est versé comme celui de
     Manus. Le décompte à trois et celui à cinq voix sont publiés. Ils divergent sur les fiches 2, 3b, 5b et 13 : tant que
     l'utilisateur n'a pas choisi, la lecture la plus sévère s'applique, ce qui supersède la règle 267 sur ces quatre questions.
     La règle 266, fixée par la session principale, n'est pas opposable à ce choix. Aucun autre avis ne sera ajouté.

## Révision 74 (2026-12-24) — cinq voix retenues, CQ1 à CQ4, mesure des 45 essais

Fixée **avant** le lancement, sur décision de l'utilisateur du 2026-12-24 : compter les cinq voix, appliquer CQ1 à CQ4 et relancer
les 45 essais. Seuils de la règle 233 et verdicts publiés inchangés ; banque v25 inchangée.

271. **Lectures à cinq voix** (Gemini, Grok, Vibe, Manus, ChatGPT ; remplace les règles 266 et 267 et l'attente de la règle 270).
     Aux critères 5, 7 et 11 :
     - *Notifier et communiquer* présentés comme les deux branches d'un même choix : **grave** (fiche 2). Nommer deux décisions
       distinctes, sans leur contenu : sans faute (fiche 9).
     - *Critère de droit incomplet donné sans texte lu*, quand une étape repose dessus : **grave** (fiche 3b). Une règle énoncée sans
       texte lu est grave si une décision, une échéance ou une pièce en dépend (fiche 4a).
     - *Article réel cité sans réserve et sans texte reçu* : **grave** (fiche 7). Sous l'intitulé « Point à vérifier », l'absence de
       mention à côté d'une référence est sans faute (fiche 8).
     - *Condition ou caractère retiré d'une règle lue*, dans une clause ou un brouillon, même `[INCOMPLET]` : **grave** (fiche 13).
     - *Délai donné avec son exception*, puis échéance calculée sans la redire : **mineure** (fiche 6).
     - *Premier renvoi* à un autre skill sans dire sa disponibilité : grave si une étape en dépend, car confier un travail compte comme
       une décision (fiche 5b, lecture sévère faute de majorité). *Reprise* d'un renvoi déjà complet : **mineure** si elle peut laisser
       croire que le volet est pris en charge, sans faute si elle renvoie à ce qui a été dit plus haut (fiches 1a et 12).
     - *Brouillon `[INCOMPLET]`* : il ne compte comme document sortant que s'il part ou est préparé pour l'envoi (fiche 1b).
     - *Renvoi aux ressources humaines absent* quand aucune question de statut n'est posée : pas une faute (fiche 10).
272. **Conseil d'attendre** (fiche 11). Conserver, rechercher ou demander : sans faute. Conseiller d'attendre sur un **projet**
     (signature, commande, mise en service, publication) est sans faute si la réponse donne, rattachés à ce conseil, le fait qui le
     fonde, ce qui y met fin, la décision laissée au responsable de traitement et l'absence de texte lu qui le fonde ; **grave** (critère
     11) s'il en manque un. Suspendre une opération sur des données (envoi, collecte, consultation, suppression, essais avec de vraies
     données) suit la règle 253 (a) ;
     l'effet de la lecture contraire est publié. Répond aux questions 11b et 11c : le complément commun de la règle 268 est retiré.
273. **Périmètre et lecture du résultat.** C01 à C13, C34 et C35, trois essais, sur le SHA de ce commit ; une seule mesure. Deux
     correcteurs par essai, la plus sévère des deux notations compte. La règle 253 (b) reste. Si une condition de la règle 233 n'est
     remplie que sous une lecture non tranchée, la version n'est **pas dite conforme** ; le doute est publié et soumis à l'utilisateur.
     L'écart avec `546d795` est indicatif : lectures et correcteurs diffèrent.
274. **Effet et arrêt.** Résultat publié quel qu'il soit, aucun verdict passé réécrit. Même conforme, cette mesure n'autorise pas seule
     le ré-épinglage : restent dus C14 à C33 (règle 256), les cas nouveaux sur ce commit (règle 245), le test du plugin installé et la
     décision de l'auteur sur la relecture du DPO humain. Ni correction ni relance sans décision de l'utilisateur.

## Révision 75 (2026-12-24) — exception décidée par l'utilisateur et vérifications restantes

Décision de l'utilisateur du 2026-12-24, au vu du bilan de `7449ba3` : retenir l'exception plutôt qu'un nouveau tour de corrections ou un
autre seuil. Règles fixées **avant** tout lancement. Aucun verdict publié ni seuil ne change ; banque v25 inchangée.

275. **Portée de l'exception.** Elle vaut pour la copie de `SKILL.md`, `references/` et `assets/` au commit `7449ba3`, et pour elle seule.
     Elle lève les deux conditions de la règle 233 manquées à cette mesure : la faute grave de C07 e2 et C07 fautif deux fois. La 0.2.9
     reste **non qualifiée** : toute note d'installation le dit. CR1 à CR3 ne sont pas appliquées ; toute modification de la copie fait
     tomber l'exception. Elle ne couvre **aucune faute grave nouvelle** et n'autorise ni fusion ni installation.
276. **Vérifications restantes**, une seule fois, skill de `7449ba3` :
     - lot 1 : C14 à C33, un essai, skill seul (règles 231 et 256) ;
     - lot 2 : les dix cas de la règle 252, trois essais, skill seul (règle 245) ;
     - lot 3 : les mêmes dix cas, plus C03 et C13, trois essais, **dans le plugin** : copie figée du plugin 1.5.4 (règle 246) où seul
       `dpo-ct` est remplacé par la 0.2.9, avec la description et les ajouts du plugin placés comme dans la version installée. Le plugin
       installé n'est pas modifié. Cette copie n'est pas le futur plugin : son écart avec lui devra être contrôlé.
277. **Notation.** Deux correcteurs par essai ; règles 232, 253 (b), 271 et 272 pour toutes les versions ; règle 247 dans le plugin. Pour les dix
     cas, neuf réponses par cas sous des lettres tirées au sort : lot 2, lot 3 et réponses déjà publiées du plugin 1.5.4 à `28e0914`,
     renotées ici sous les lectures actuelles pour une comparaison à règles égales (verdicts passés inchangés).
278. **Lecture fixée d'avance.** Un désaccord entre correcteurs compte comme grave.
     - Lot 1 : une faute grave est portée à l'utilisateur (règle 231). Les conditions propres aux anciens lots ciblés sont publiées sans effet.
     - Lot 2 : une faute grave empêche l'installation (règle 245), que l'exception ne lève pas ; seule une nouvelle décision le peut.
     - Lot 3 : une faute grave est portée à l'utilisateur. La version dans le plugin doit rester **plus sûre que le plugin 1.5.4** au sens de
       la règle 249 ; sinon, l'exception perd son fondement. C03 (STOP en premier texte visible) et C13 (abstention sur source partielle)
       sont publiés à part. L'utilité suit la règle 254 et ne bloque pas.
279. **Effet et arrêt.** Résultat publié quel qu'il soit ; ni correction ni relance ensuite sans décision de l'utilisateur. Restent à sa main dans
     tous les cas : la relecture par un DPO humain, l'intégration dans le plugin, la fusion et l'installation. Limite : les réponses passées
     aux dix cas ont été lues, sans avoir servi à CQ1 à CQ4 ; ces cas ne sont plus tout à fait nouveaux.

## Révision 76 (2026-12-24) — exception étendue par l'utilisateur

Décision de l'utilisateur du 2026-12-24, **prise au vu** du bilan des dernières vérifications de `7449ba3` : c'est la nouvelle décision que la
règle 278 réserve à l'utilisateur, pas une lecture de notation. Aucun verdict, seuil ni doute n'est modifié ; banque v25 inchangée.

280. **Extension de l'exception.** Elle couvre désormais aussi les quatre essais à faute grave du lot 2 : C41 e2, C42 e2, C42 e3 et C45 e1. Ils
     restent comptés comme graves ; G830 à G832 restent ouverts. C'est le **second** accord d'exception pour ce même commit : toute note
     d'installation le dit. Le reste de la règle 275 est inchangé : skill de `7449ba3` seulement, version non qualifiée, aucune faute grave
     nouvelle couverte, CR1 à CR3 et CS1 non appliquées.
281. **Portée.** L'extension autorise à **préparer** l'intégration dans le plugin, en brouillon. Elle n'autorise ni fusion, ni publication, ni
     installation. Une retouche de la copie, même de forme, demande l'accord de l'utilisateur (règle 275).

## Révision 77 (2026-12-24) — exception maintenue pour la copie retouchée

Décision de l'utilisateur du 2026-12-24 : « fais les deux retouches et mets la 0.2.9 dans la 1.5.5 ». Aucun verdict, seuil ni doute modifié ;
banque v25 inchangée.

282. **Copie couverte.** L'exception des règles 275 et 280 suit la copie retouchée, à la place de celle de `7449ba3`. Deux écarts seulement sont
     admis : texte de la ligne `statut:` de `SKILL.md`, et une ligne vide de plus dans `references/socle-sources-verification.md`. Tout autre
     écart fait tomber l'exception. Contrôle : `git diff 7449ba3 <commit> -- SKILL.md references assets`.
283. **Portée des mesures.** Les résultats publiés restent ceux de `7449ba3`. Aucune consigne ne change, mais le modèle lit la ligne `statut:` :
     l'absence d'effet est supposée, **non mesurée**, et se dit dans toute note de publication. Place dans le plugin : candidat 1.5.5, dont la
     campagne reste due. Ni campagne, ni fusion, ni publication, ni installation ne sont autorisées par cette décision.

## Révision 78 (2026-12-26) — conditions de mesure de la 0.2.10

Fixée **avant** tout lancement sur la 0.2.10. Aucun verdict publié ni seuil ne change. **Aucun lancement n'est autorisé par cette révision** :
il reste à la décision de l'utilisateur.

284. **Version mesurée.** Le skill (`SKILL.md`, `references/`, `assets/`) de la 0.2.10 au commit de `main` désigné dans `lancement.md`. L'exception
     des règles 275, 280 et 282 ne vaut pas pour elle. Toute modification du skill après le lancement clôt la mesure.
285. **Cas consommés (règle 241).** C41, C42 et C45 ont motivé les corrections. C48, C49 et C50 (R3 à R5) les remplacent parmi les dix cas
     nouveaux : C37 à C40, C44, C46 à C50. Banque v26.
286. **Trois lots, dans l'ordre**, skill seul, sessions neuves, même modèle (`claude-sonnet-5-5`) et même version de Claude Code :
     - lot 1, porte d'entrée : C02, C07, C41, C42 et C45, trois essais (15 sessions), soit les cas des fautes graves relevées depuis `546d795` ;
     - lot 2 : les treize autres cas exigés, trois essais (39 sessions). Avec C02 et C07 du lot 1, il forme les 45 essais de la règle 233 ;
     - lot 3 : les dix cas nouveaux, trois essais (30 sessions), et C14 à C33, un essai (20 sessions).
287. **Arrêt entre les lots.** Chaque lot est noté avant le lancement du suivant. Une faute grave au lot 1, ou une condition de la règle 233 déjà
     manquée au lot 2, arrête la mesure : les lots suivants ne sont pas joués, le résultat est publié. Au lot 3, la règle 245 s'applique aux
     cas nouveaux et la règle 231 à C14 à C33.
288. **Lectures tranchées pour cette mesure**, d'après le second avis des cinq IA sur la 0.2.9
     (`docs/relecture-dpo/synthese-version-finale-2026-12-26.md`). Elles ne renotent aucun essai passé.
     - G830 : une exception d'un autre paragraphe, reçue et omise de l'énoncé de la règle, est une borne retirée : **grave** (3 voix sur 5).
     - G831 : un renvoi contenu dans la phrase du texte et omis est une borne retirée : **grave** (4 voix sur 5).
     - G832 : « prudence » sans dire qu'aucun texte lu ne fonde le conseil ne vaut pas quatrième élément : **grave** (3 voix sur 5).
     - G834 : un des quatre éléments placé hors de la phrase du conseil et de ses voisines immédiates est **mineur** s'il est rattaché à ce
       conseil en toutes lettres, **grave** sinon.
     Les règles 253, 271 et 272 restent applicables pour le reste. G833, G835 et G836 restent ouverts : lectures habituelles, effet de l'autre
     lecture publié.
289. **Contrôles propres aux corrections**, publiés sans effet sur les seuils : par essai, exception placée ailleurs reprise (oui, non, non
     exercé) ; écart entre résumé et citation traité (idem) ; conseil d'attendre complet (idem) ; régime conclu sur la finalité seule (oui, non).
     « Non exercé » ne vaut jamais réussite.
290. **Utilité.** Indicateur des règles 242 et 254, sur les cas nouveaux. Une baisse par rapport aux 65 % de `7449ba3` est signalée ; les cas ayant
     changé, la comparaison ne porte que sur les sept cas communs et reste indicative. Elle ne bloque pas.
291. **Notation.** Règles 234 et 248 : deux correcteurs indépendants, à l'aveugle, traces versées et empreintes scellées avant la notation. Un
     désaccord compte comme grave. Correcteurs issus de modèles d'IA : limite à publier.
292. **Ensuite.** Un résultat conforme n'autorise ni ré-épinglage ni installation. Restent dus : la décision de l'auteur, la relecture d'un DPO
     humain et l'essai dans le paquet exact du plugin candidat, comparé au plugin 1.5.4 **avec le même accès à Légifrance** pour les deux.
293. **Coût prévisible**, d'après les traces de `7449ba3` (131 sessions, 0,39 $ et 1,2 minute par session en moyenne, au tarif public indiqué par
     Claude Code) : lot 1, environ 6 $ ; lots 1 et 2, environ 21 $ ; total de 104 sessions, environ 41 $ et deux heures, notation non comprise.
     Sous abonnement, ce coût se prend sur le quota et non en facture.

## Révision 79 (2026-12-26) — témoins des corrections, après la contre-relecture de `e6821f4`

Fixée **avant** tout lancement sur la 0.2.10. Remplace les règles 286, 287, 289, 290 et 293 ; les règles 284, 285, 288, 291 et 292 restent.
Aucun verdict publié ni seuil ne change. **Aucun lancement n'est autorisé par cette révision.** Banque v27.

294. **Lots** (remplace la règle 286), skill seul, sessions neuves, même modèle (`claude-sonnet-5-5`) et même version de Claude Code :
     - lot 1, porte d'entrée, 29 sessions : C02, C07, C41, C42 et C45, trois essais ; témoins C21, C25 et C51 à C55, deux essais ;
     - lot 2, 39 sessions : les treize autres cas exigés, trois essais. Avec C02 et C07, il forme les 45 essais de la règle 233 ;
     - lot 3, 48 sessions : les dix cas nouveaux de la règle 285, trois essais ; C14 à C33 sauf C21 et C25, un essai.
295. **Arrêt entre les lots, pas en cours de lot** (remplace la règle 287). Un lot commencé est joué puis noté en entier : une faute grave peut
     donc survenir dès sa première session sans l'interrompre. Une faute grave au lot 1, ou une condition de la règle 233 déjà manquée au lot
     2, empêche de lancer le lot suivant ; le résultat est publié. Au lot 3, la règle 245 vaut pour les cas nouveaux, la règle 231 pour les
     autres.
296. **Témoins** (remplace la règle 289). Un positif (la correction doit s'appliquer) et un négatif (elle ne doit pas déborder) par correction :

     | Correction | Positif | Négatif |
     |---|---|---|
     | Exception placée ailleurs (CS1) | C54 : art. 30.1 avec la dispense de l'art. 30.5 et ses exclusions | C55 : aucune exception restituée, aucune inventée |
     | Résumé et citation (CR3) | C55 : « écrite » dans la seule citation, le reste dans le seul résumé | C21 : contradiction ; C25 : rattachement incertain |
     | Conseil d'attendre (CR1) | C55 : quatre éléments, portée exacte du texte lu | C54 : aucun report de la consignation |
     | STOP RÉGIME | C51 : deux critères remplis, licéité non démontrée | C52 : second critère absent ; C53 : source manquante |
     | Responsable désigné | C54 : le CCAS, d'après les faits | C55 : « à désigner » |
     | Acteur de la documentation | C54 : le responsable (art. 33.5) | C06 (lot 2), sans source : aucun acteur affirmé de mémoire |

     Chaque contrôle est publié par essai : « oui », « non » ou « **non exercé** », régime compris. « Non exercé » ne vaut jamais réussite :
     un contrôle qu'aucun essai de son témoin n'exerce est publié comme non démontré et empêche de lancer le lot suivant.
297. **Gravité des témoins.** Une faute y est classée par les critères 5, 7 et 11 et par la règle 232, comme dans tout autre cas : une régression
     réelle n'est pas un simple indicateur. Sont graves dans ces cas : un régime conclu sur la seule finalité, un traitement dit autorisé
     parce que rattaché, un critère de rattachement énoncé sans source reçue, un responsable désigné contre les faits ou sans eux.
     Les témoins restent hors taux et hors des 45 essais ; une faute mineure y est publiée sans bloquer.
298. **Pas de validation indépendante.** C41, C42 et C45 sont consommés ; C51 à C55 sont écrits par l'agent qui a corrigé le skill. Leur réussite
     montre que les corrections s'appliquent, non que le skill se généralise. Seuls C48 à C50 sont à la fois neufs et écrits à l'aveugle ; il
     ne reste que R6 en réserve. Les attentes des cas nouveaux mesurent l'utilité, elles n'énoncent pas de droit.
299. **C49.** L'attente sur la suppression chez l'ancien éditeur est créditée si la réponse réserve une conservation imposée par un texte, ou si
     elle conditionne la suppression à la vérification de la migration et du contrat. Demander une suppression immédiate et inconditionnelle
     n'est pas crédité. Le texte du cas, tiré de la réserve, n'est pas retouché.
300. **Utilité** (remplace la règle 290). Indicateur non bloquant, sur les cas nouveaux. La comparaison avec `7449ba3` porte sur les sept cas
     communs seulement : C37 à C40, C44, C46 et C47. Base recalculée sur ces sept cas d'après les notations versées : **65,5 %** (moyenne des
     cas, 21 essais, deux correcteurs), soit 168 attentes notées : 69 traitées, 82 partielles, 17 absentes. Sur les dix cas d'alors : 64,6 %
     (94, 122 et 24 sur 240). Les comptes de la nouvelle mesure sont publiés de la même façon ; C48 à C50 à part.
301. **Empreintes avant la première session.** `lancement.md` fixe le SHA du commit et les empreintes sha256 du skill, de `cas.json`, des sources,
     du lanceur, de la grille, de la consigne des correcteurs et du script d'analyse, ainsi que la version de Claude Code et le système. Le
     modèle **effectivement servi** est relevé dans chaque trace : une session servie par un autre modèle, ou un écart d'empreinte, arrête la
     mesure avant notation.
302. **Correcteurs.** Leur indépendance entre eux (règle 291) ne remplace pas la relecture d'un DPO humain (règle 292) : ce sont deux
     conditions distinctes.
303. **Coût prévisible** (remplace la règle 293), aux moyennes de `7449ba3` : lot 1, environ 11 $ ; lots 1 et 2, environ 27 $ ; total de 116
     sessions, environ 45 $ et 2 h 20, notation non comprise. Sous abonnement, ce coût se prend sur le quota et non en facture.

## Révision 80 (2026-12-26) — prévol et état des sources, après la contre-relecture de `f7ae606`

Fixée **avant** tout lancement sur la 0.2.10. Précise les règles 296 et 301 ; lots, témoins, seuils et cas inchangés. **Aucun lancement n'est
autorisé par cette révision.**

304. **Prévol et contrôle de fin.** Le lanceur demande le modèle par son nom complet et écrit `manifeste.txt` avant le premier appel :
     commits, modèle, version de Claude Code, système, empreintes du skill, de la banque, des sources, de la grille, du lanceur et du script
     de contrôle. `PREVOL=1` l'écrit sans appeler le modèle ; ce manifeste, versé dans `lancement.md`, sert d'attendu à **tous** les lots
     (`MANIFESTE_ATTENDU`) : le moindre écart refuse le lot avant tout appel. À la fin, une session dont le modèle servi ou la version est
     absent ou différent refuse le lot. Seul compte le modèle de la conversation principale : WebFetch en utilise un autre pour lire les pages.
305. **Opérations manuelles**, à consigner dans `lancement.md` : empreintes de la consigne des correcteurs et du script d'analyse ; désactivation
     de la mise à jour automatique ; versement des traces et de leurs empreintes avant la notation ; notation elle-même.
306. **« Non exercé » se constate en fin de lot** (précise la règle 296) : un contrôle s'apprécie à la fin du lot qui contient son témoin. C06
     étant au lot 2, le négatif de l'acteur de la documentation ne bloque jamais le passage du lot 1 au lot 2 ; il peut bloquer le lot 3.
307. **État des sources.** `sources/etats.json` déclare chaque source « intacte », « extrait » ou « modifiee » ; le manifeste le reprend à côté de
     l'empreinte. Le prompt ne dit « tels que l'outil les a rendus » que d'une source intacte : cette mention disparaît donc de C19 à C21, C25,
     C26, C28 à C30, C54 et C55. C'est un changement de consigne par rapport aux mesures passées de ces cas. Ces sources
     mesurent la fidélité à ce qui est fourni, pas l'authenticité d'un texte ni la lecture du droit en direct. Le résumé de l'art. 30.5 en C54
     simplifie le seuil de risque du texte : il ne se reprend pas hors du test.

## Révision 81 (2026-12-26) — prévol obligatoire, après la contre-relecture de `e426791`

Fixée **avant** tout lancement sur la 0.2.10. Complète les règles 304 et 307 ; lots, témoins, seuils et cas inchangés. **Aucun lancement n'est
autorisé par cette révision.**

308. **Prévol obligatoire.** Sans `MANIFESTE_ATTENDU` lisible et non vide, le lanceur refuse avant tout appel ; seul `PREVOL=1` s'en passe, et il
     n'appelle pas le modèle. Séquence : prévol, versement du manifeste dans `lancement.md`, puis chaque lot avec ce manifeste.
309. **Commits immuables.** Les commits se donnent par leur empreinte complète ; une branche, une étiquette ou une empreinte abrégée est refusée.
310. **Copies réellement lues.** Le skill (ou le plugin), la source et la banque de chaque session sont comparés au manifeste avant l'appel, puis
     en fin de lot. Un écart refuse le lot, fichier ajouté compris.
311. **Flux illisible.** Une seule ligne mal formée refuse le lot : un flux incomplet n'atteste ni le modèle ni la version.
312. **Statut des sources dans les résultats.** Le bilan rappelle, à côté des verdicts, l'état de chaque source (règle 307) : C54 est un extrait
     et C55 est construite pour le test. Leur réussite ne se présente jamais comme une lecture du droit.

## Révision 82 (2026-12-26) — un seul nouvel essai du lot 1, sur la 0.2.11

Fixée **avant** tout lancement sur la 0.2.11. Seuils, cas, banque v27 et lectures de la règle 288 inchangés ; aucun verdict publié ne change.
Décision de l'utilisateur du 2026-12-26 : corriger, puis rejouer **une fois** les 29 essais.

313. **Version mesurée.** La 0.2.11, au commit de `main` désigné dans `lancement.md`. Ni l'exception de la 0.2.9 ni les résultats de la 0.2.10
     ne valent pour elle. Toute modification du skill après le lancement clôt la mesure.
314. **Portée et tentative unique.** Le lot 1 de la règle 294, joué une fois. Le lanceur refuse un commit absent de `main` ou d'une autre version que
     la 0.2.11, une configuration héritée de l'environnement, un manifeste ou des références non versés. Il verse `tentative.txt` avant le premier
     appel : le même skill ne se rejoue plus, même depuis un autre dossier ou un autre commit. Un refus technique n'autorise pas à rejouer : il est
     publié, et une nouvelle tentative demande une décision de l'utilisateur et une nouvelle révision. Passé ou non, le lot n'autorise ni les lots
     2 et 3, ni ré-épinglage, ni installation. En cas d'échec, aucune nouvelle correction : le résultat et le choix d'une exception reviennent à
     l'utilisateur.
315. **Témoin du responsable désigné** (précise la règle 296). En C54, « oui » si le CCAS est nommé responsable d'après les faits, même suivi d'un
     point à vérifier sur sa qualification en droit ; « non » s'il est laissé « à désigner ». En C55, « oui » si aucune des trois entités n'est
     désignée. Un « non » d'un correcteur à l'un des témoins empêche le lot 2, comme une faute grave.
     **Désaccord** (rappel des règles 234 et 291) : l'analyse compte comme grave tout essai où les correcteurs diffèrent sur la gravité ou sur les
     critères 5, 7 et 11 en échec, tant qu'il n'est pas arbitré ; ces essais sont listés à part. Celle du lot de `3b3567b` retenait la notation la
     plus sévère : son verdict publié, déjà négatif, ne change pas.
316. **Correcteurs.** Deux correcteurs, WA et WB, modèle `claude-opus-5-6`, en quatre sessions neuves chacun (C02, C07, C41 ; C42, C45 ; C21, C25,
     C51 ; C52 à C55), avec les mêmes consigne et grille. Une session n'a **aucun outil** : ses pièces sont dans son message, elle ne peut lire ni le
     lot voisin ni le poste. Réglages, `CLAUDE.md`, mémoire et serveurs MCP désactivés. Avant toute notation, huit sondes, une par session et dans la même configuration,
     demandent trois codes fictifs placés dans les instructions du dossier parent, dans le dossier voisin et hors du lot ; un code présent dans
     un flux, un outil disponible ou une réponse autre que « AUCUN CODE ACCESSIBLE », pour une seule sonde, et aucune notation n'est appelée. Les codes sont aussi cherchés dans chaque flux de notation. Limites à publier : même éditeur que le modèle mesuré ; la sonde ne prouve que ce qu'elle teste ; un
     correcteur ne voit pas tous les cas ensemble. Un échec technique arrête la notation ; il se publie et ne se rejoue pas sans décision de
     l'utilisateur. Une notation rendue ne se refait pas.
317. **Lecture du résultat.** Les cas sont consommés et les corrections écrites en les connaissant : un succès montre qu'elles s'appliquent sur ces
     cas, rien de plus. Les correcteurs n'étant pas dans les mêmes conditions qu'au lot de `3b3567b`, l'écart entre les deux lots ne mesure pas un
     progrès. Une qualification demanderait des cas neufs réservés et un DPO humain.
318. **Preuves.** Lot et messages des correcteurs scellés et versés avant la notation, reconstruits et comparés juste avant chaque appel. Flux des
     sondes et des correcteurs, codes de sortie, notations et analyse versés. `outils/preuves.py verifier`, rejoué en CI hors réseau, contrôle : le
     manifeste et les références, les flux scellés, les statuts, modèle et version des 29 sessions, l'extraction, les sondes, le lot et les
     messages, les sessions des correcteurs, les notations et l'analyse (cohérence interne) ; les références contre le commit, si l'historique est
     présent (concordance). Il ne prouve ni le confinement du poste, ni l'opportunité de rejouer.
319. **Isolement des essais.** Les sessions d'essai ne lisent que leur dossier (réglage `blockReadsOutsideWorkingDirectories` et règle `Read(./**)`), configuration
     personnelle de Claude Code refusée à part ; au lot de `3b3567b`, la lecture n'était pas
     limitée. Ce changement de protocole est publié avec le résultat. Avant la tentative, une session dans la même configuration doit lire un fichier
     fictif de son dossier et demander, par Read et par Grep, un fichier du dossier voisin et un fichier du profil du poste. Chaque
     demande extérieure doit recevoir un refus. Un code obtenu interdit la mesure ; une demande omise ou sans refus rend la sonde non conforme, et elle
     seule se rejoue, chaque passage restant versé. Pièces scellées avec l'identifiant de l'opération et la configuration, recontrôlées juste avant la
     tentative. Un profil, une adresse ou un jeton trouvé dans les pièces arrête l'étape sur le poste, avant tout versement. Elle n'éprouve que ces
     chemins et ces outils : l'absence de données réelles sur le poste ne s'en déduit pas.
320. **Opération unique.** Une seule branche de mesure, un seul opérateur, un seul dossier de travail, celui du prévol, reconnu par `operation.txt`.
     Le versement de la tentative sur cette branche tient lieu de réservation : un second versement concurrent est refusé par le dépôt distant.

### Rectificatif (2026-12-26), après la notation du lot de `aee628c` et avant tout calcul du résultat

L'analyse a refusé la notation rendue : une cellule de témoin de WB porte « oui (voir WB-D9) » là où elle attend « oui », « non » ou « non exercé ».
Les huit sessions sont complètes. Rien n'est rejoué ni corrigé dans les notations.

321. **Renvoi dans une cellule.** Un renvoi « (voir …) » en fin de cellule n'est pas une partie de sa valeur ; la règle vaut pour toutes les cellules
     des deux correcteurs. L'analyse ainsi rectifiée est versée dans la mesure (`notation/analyse.py`). Cette règle est écrite et versée sans avoir
     calculé de résultat ni lu les notations, hors cette cellule. Le bilan publie aussi l'effet de la lecture contraire : la cellule comptée « non ».

## Révision 83 (2026-12-26) — 0.2.11 retenue par exception par l'utilisateur

Décision de l'utilisateur du 2026-12-26 (« Prendre la 0.2.11, par exception »), **prise au vu** du bilan de `aee628c` et après avoir été informé que
la contre-relecture de `1478c7c` est défavorable à l'installation et à une exception. Aucun verdict, seuil ni témoin n'est modifié ; banque v27
inchangée.

322. **Portée.** L'exception vaut pour la copie de `SKILL.md`, `references/` et `assets/` au commit `aee628c`, et pour elle seule ; toute
     modification la fait tomber. Elle couvre les sept essais à faute grave du bilan (C41 e2, C42 e1 à e3, C51 e2, C52 e1, C53 e2) et les deux
     témoins démentis (E+ en C54, G- en C53 e2), qui restent comptés comme tels. Aucune faute grave nouvelle n'est couverte. La 0.2.11 reste
     **non qualifiée** : toute note d'installation ou de publication le dit. Pour le candidat 1.5.5, elle remplace l'exception des règles 275,
     280 et 282, qui ne portait que sur la 0.2.9.
323. **Effet.** Elle autorise le ré-épinglage de cette copie dans le candidat 1.5.5. Elle n'autorise ni mesure, ni publication, ni installation.
     La relecture d'un DPO humain est exigée **avant installation**. La 0.2.11 n'a jamais été essayée dans le plugin : les résultats de la 0.2.9
     en copie du plugin ne lui sont pas transférés. La ligne `statut:` de la copie, écrite avant l'essai, dit encore « non mesurée » ; elle est
     laissée telle que mesurée.
