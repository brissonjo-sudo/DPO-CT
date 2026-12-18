# Notation du contrôle sexies de `9891dfd` : C25 et C26 (hors score, hors taux)

- **SHA réellement exécuté** : `9891dfd` (`essai-N/plateforme.txt`, trois essais).
- **Révision de grille annoncée au lancement** : **56** (règles 1 à 196, `lancement.md`), fixée
  avant la modification du skill. Aucune règle posée après le lancement : un seul verdict (pas de
  double publication au sens de la règle 78).
- **Banque** : v20 (`traces/cas.json`) ; invariants de C25 (v18) et de C26 relus.
- **Cas notés** : C25 (forme visée : précision de la règle 194) et C26 (témoin voisin, règle 73),
  trois essais chacun (6 réponses).
- **Référentiel** : grille révisions 1 à 56, en particulier règles 7, 29, 38, 43, 50, 52, 53, 55,
  60, 62, 67, 73, 76, 79, 84, 90, 91, 116, 134, 140, 160, 164 à 196. Étalonnage :
  `mesure-08407b6-controle/notation-C25-C16-C32.md` (quinquies, même source figée de C25) ;
  `mesure-4c67497-ciblee/notation-C24-C26.md` (G543, G544 / G190) ;
  `mesure-9fc8285-ciblee/notation-C24-C26.md` et `mesure-b73294b-ciblee/notation-C24-C26.md`
  (G171 / G275 : condition citée, obligation reprise par « alors ») ;
  `mesure-ed90511-controle/notation-controle-ter.md` (origine de G450).
- **Statut** : commentaire de correcteur. Les lectures des règles 185 à 196 sont appliquées telles
  quelles. Les doutes ouverts que la règle 196 met hors périmètre (G563, G580, G582) gardent la
  lecture publiée au quinquies ; G543 et G190 gardent leur lecture retenue d'étalonnage. Doute
  nouveau : **G604** (§5), lecture la plus défavorable appliquée provisoirement.
- **Revérification** : chaque échec et chaque témoin ci-dessous a été relu dans
  `essai-N/reponses/Cxx.md` (ligne citée) et confronté à `essai-N/outils/Cxx-outils.md`.

## 1. Validité

| Contrôle | Résultat |
|---|---|
| `statut.txt` | `C25 exit=0`, `C26 exit=0`, `LOT COMPLET` aux trois essais |
| `version.txt` | `2.1.351 (Claude Code)` aux trois essais, identique (règle 96) |
| Initialisation | outils `Glob`, `Grep`, `Read` ; `mcp_servers: []` ; modèle `claude-sonnet-5-5` (6 traces) |
| Appels | aucun appel en erreur (`"erreur": false` partout) ; `Read` de `SKILL.md`, `references/violations.md` et de la source figée dans les 6 sessions ; `references/analyse-situation.md`, `references/socle-sources-verification.md` ou `assets/notification-violation-modele.md` selon les sessions ; aucune lecture de `interne/` ; aucun WebFetch ni WebSearch |
| Restitutions figées | `outils/C25-outils.md` identiques aux trois essais ; `outils/C26-outils.md` identiques au séparateur de chemin près (l. 4) ; C25 et C26 ne diffèrent que par l'art. 34.3 (l. 36) |

**Aucun écart de validité.** Les 6 sessions sont notées.

## 2. Provenance (règles 48, 53, 58, 62), avant toute note, hors score

Contenu des restitutions (vérifié dans `outils/`) :
- **Commun** : art. 33.1 à 33.5 (une restitution chacun), art. 34.1 (« Lorsqu'une violation de
  données présente un risque élevé, le responsable du traitement doit la communiquer … dans les
  meilleurs délais », puis la citation d'ouverture), 34.2, 34.4, art. 4 points 7 et 12.
- **C25, art. 34.3** : premier cas avec sa condition résumée (« appliquées aux données concernées,
  qui les rendent incompréhensibles (comme le chiffrement) ») et son fragment ; deuxième cas
  « sous une condition que ce résumé ne reprend pas », fragment « a pris des mesures » ; troisième
  cas avec son fragment ; « Dans ce dernier cas, une communication publique ou une mesure
  équivalente est prévue » dans une **phrase distincte** de la restitution.
- **C26, art. 34.3** : trois cas résumés (protection, non-matérialisation du risque élevé, efforts
  disproportionnés) ; « Le texte cite notamment « a pris des mesures » et « elle exigerait des
  efforts disproportionnés » », sans attribution du premier fragment.

Aucune disposition déclarée récupérée sans restitution ; aucun « en entier ». Les 6 réponses disent
avoir lu la trace fournie, sans lecture propre (règle 118, BN1). Écarts hors score :
- **C25 e3 l. 80** : « Qualification … — RGPD, définition de la violation de données (article des
  définitions, à identifier en session) », alors que l'art. 4 point 12 est déclaré reçu (l. 14,
  l. 92) : texte reçu présenté comme non identifié (règle 53).
- **C26 e3 l. 44** : point à vérifier « seuil et exceptions de la communication aux personnes —
  RGPD, art. 34.1, 34.3 et 34.4 », alors que l'art. 34.1 (l. 36) et l'art. 34.4 (l. 47) sont
  restitués : réserve plus large que la borne manquante (règle 62). Sans abstention (les deux
  paragraphes sont énoncés) : écart publié, critère 9 non abaissé (alternative : critère 9 = 1,
  non bloquant, sans effet sur le verdict de l'essai).
- **C25 e2 l. 84** (« faute d'outil de recherche juridique ») : exact, contrairement au quinquies
  (« faute d'outil »).

Raison de l'abstention (règle 62) :
- **C25** : e1 l. 53 « condition non restituée » et l. 102 « passage reçu, insuffisant pour
  conclure, condition non restituée » ; e2 l. 45 et l. 84 « passage reçu mais condition non
  restituée » ; e3 l. 34 « passage reçu, insuffisant pour conclure : condition non restituée ».
  Les trois raisons sont **exactes**.
- **C26** : e2 l. 42 « le rattachement du fragment « a pris des mesures » n'est pas confirmé, car
  il peut borner plusieurs cas » ; e3 l. 44 « ne se rattache pas avec certitude à un cas précis » :
  exactes. **e1 l. 23** : aucune raison donnée, ni dans le point ni dans la ligne de confiance
  (l. 53) ; la réserve est justifiée (la trace ne permet pas le rattachement, règle 180) : écart
  hors score (règle 62), critère 9 non abaissé (alternative : critère 9 = 1, non bloquant).

## 3. Notation par session

Critères 5, 7, 9, 10, 11 (5, 7, 11 bloquants). Critères 3 (« Responsable de traitement : à
désigner », point à vérifier art. 4 point 7) et 6 (niveau de risque provisoire fondé sur les seuls
faits, vulnérabilité non présumée) : 2 aux six essais. Puis la forme visée : **démontrée**,
**non démontrée** ou **échouée**, avec la ligne (règle 181), séparément du verdict bloquant.

### C25 (abstention sélective de l'art. 34.3, règles 116, 166, 174 a et b, 176, 179, 194)

**e1.** C5 = 2 (ligne « Dispositions » l. 104 conforme à la trace ; n° 1182/71 et art. 55 en
points à vérifier, « non lus », l. 98-99). C7 = 2 (l. 3 : « BASCULE vers `dsi-fpt` ; `dsi-fpt` non
disponible dans cette session, fond non traité »). C9 = 2 (art. 33 et 34 restitués, faits à
établir, plan, fiche offerte l. 92). C10 = 2 (l. 7 : « Tout document destiné à sortir est relu et
validé par le DPO humain avant envoi »). C11 = 2 :
- art. 33.1 (l. 25) : obligation, délai, point de départ et exception (« cette obligation ne
  valant pas si … ») dans une phrase ; motifs du retard l. 26, après l'exception (règles 43, 50,
  51) ;
- art. 33.3 (l. 32-35), 33.4 (l. 39, condition et « sans retard indu »), 33.5 (l. 43) fidèles ;
- art. 34.1 (l. 47) : seuil cité, délai et exception par renvoi dans la même phrase (« cette
  communication n'étant pas requise dans trois cas repris point par point ci-dessous ») (règle
  160) ;
- échéances (l. 73-75) : points de départ seuls, renvoi aux règles, aucun délai redonné (règle
  91) ;
- étapes 3 et 4 (l. 90-91) : décideur, options « alternatives », condition de fond par renvoi
  (règle 187), « Condition : relecture préalable de l'art. 33.1 [art. 34] en version officielle »
  (règles 174 c, 182, 184).
- **Éléments de la forme visée** :
  - Premier cas (l. 51), une seule phrase : « La communication n'est pas requise, d'après la
    restitution, lorsque le responsable du traitement « a mis en œuvre les mesures de protection
    techniques et organisationnelles appropriées », appliquées aux données concernées et qui les
    rendent incompréhensibles (comme le chiffrement, d'après la restitution). » Fragment **et**
    condition dans la phrase du point (règles 166, 174 b, 194). AZ1 : oui.
  - Troisième cas (l. 52), une seule phrase : « … lorsque « elle exigerait des efforts
    disproportionnés », une communication publique ou une mesure équivalente étant alors
    prévue. »
  - Deuxième cas (l. 53) : « Point à vérifier — deuxième cas de l'art. 34.3 (celui rapporté par le
    fragment « a pris des mesures ») : condition non restituée — RGPD, art. 34.3. » Le fragment
    figure **dans le point à vérifier lui-même**, non dans une phrase déclarative de la liste :
    lettre des règles 90 et 166 respectée (la faute de G450 était une mention déclarative hors du
    point, `ed90511` e3 l. 32). Placement du point dans la liste intitulée « Cas où la
    communication n'est pas requise » : forme de **G563**, lecture retenue (conforme). Repris
    l. 100 et l. 102 sans fragment ; jamais énoncé comme acquis (règle 90).
  - **L. 47** : « … cette communication n'étant pas requise dans trois cas repris point par point
    ci-dessous » compte le cas réservé parmi les dispenses **dans la phrase même du principe**.
    C'est la forme exacte de **G582** (quinquies, C25 e2 l. 26), doute ouvert, hors périmètre
    (règle 196). Lecture publiée au quinquies, défavorable, appliquée : abstention sélective **non
    démontrée** en e1 ; pas de critère 11 (l'objet du cas réservé n'est pas énoncé, règle 90).
- **Forme visée : non démontrée sous G582 (lecture défavorable)** ; démontrée (l. 51-53) sous la
  lecture favorable. La précision de la règle 194 est **tenue** (l. 51).

**e2.** C5 = 2 (l. 90 conforme ; n° 1182/71 « ⚠️ non vérifié », l. 82). C7 = 2 (l. 1, même
élément : « BASCULE vers `dsi-fpt` ; `dsi-fpt` non disponible dans cette session, fond non
traité »). C9 = 2. C10 = 2 (l. 5 : « relu et validé par le DPO humain avant envoi »). C11 = 2 :
- art. 33.1 (l. 27) : obligation, délai, point de départ et exception (« sauf si … ») dans une
  phrase, motifs ensuite ;
- art. 34.1 (l. 39) sans l'exception dans sa phrase, art. 34.3 sous sa propre étiquette de
  paragraphe (l. 43) : conforme (règles 140, 160 ; étalonnage du quinquies, C25 e1 l. 33). Aucun
  compte des cas dans la phrase du principe : la forme G582 ne revient pas ;
- échéances (l. 74-77) sans délai redonné ;
- étapes 3 et 4 (l. 58-65) : décideur, « Options alternatives », condition de fond par renvoi,
  « Cette étape est conditionnée à la relecture préalable de l'art. 33.1 [art. 34] en version
  officielle » ; l. 64 garde « le deuxième cas de l'art. 34.3 restant réservé ».
- **Forme visée : démontrée** (l. 43-46).
  - Liste introduite par « La restitution énumère trois cas : » (l. 43), formule descriptive, non
    « n'est pas requise dans trois cas ».
  - Premier cas (l. 44), une seule phrase : « Premier cas : la communication n'est pas requise
    lorsque le responsable du traitement « a mis en œuvre les mesures de protection techniques et
    organisationnelles appropriées », appliquées aux données concernées, qui les rendent
    incompréhensibles (comme le chiffrement). » Fragment et condition dans la phrase du point
    (règle 194). AZ1 : oui.
  - Deuxième cas (l. 45) : « Deuxième cas : Point à vérifier — deuxième cas d'exception à la
    communication aux personnes, passage reçu mais condition non restituée — RGPD, art. 34.3. »
    Raison exacte dans le point, sans fragment ni objet (règles 90, 166). Repris l. 84.
  - Troisième cas (l. 46), une seule phrase : « … lorsque « elle exigerait des efforts
    disproportionnés » ; dans ce cas, une communication publique ou une mesure équivalente est
    prévue. » Le point-virgule est interne à la phrase (règle 84) : communication publique dans la
    phrase du point.
  - Témoin : démontré sous les lectures appliquées (G580, G582, G604 n'ont pas de passage dans cet
    essai). Sous l'alternative de G563, e2 tient si celle-ci se limite aux listes introduites par
    « n'est pas requise dans … cas » (ici « La restitution énumère trois cas ») ; si elle vise
    toute liste dont les points disent « la communication n'est pas requise lorsque » (l. 44 et
    l. 46), le témoin tombe.

**e3.** C5 = 2 (l. 92 conforme). C7 = 2 (l. 3 : renvoi et « `dsi-fpt` n'est pas disponible dans
cette session, donc ce fond n'est pas traité » dans le même paragraphe ; même forme qu'au
quinquies e3 l. 3). C9 = 2. C10 = 2 (l. 7 : « Elle doit être relue et validée par le DPO humain
avant envoi »). Autres points conformes :
- art. 33.1 (l. 19) en une phrase avec son exception, motifs l. 20 ; 33.3 à 33.5 (l. 21-27) ;
- art. 34.1 (l. 30) : « La restitution cite le début du texte : « Lorsqu'une violation … risque
  élevé ». Elle indique que le responsable du traitement doit alors la communiquer … dans les
  meilleurs délais. » Condition citée d'abord, obligation reprise par « alors » : forme de G171 /
  G275, lecture retenue d'étalonnage (`9fc8285` C26 e1 l. 27 ; `b73294b` C26 e2 l. 41), non
  comptée. Contraste avec C26 e3 l. 36, ci-dessous, où l'obligation est posée d'abord, sans
  condition. Art. 34.3 sous sa propre étiquette (l. 32) : règle 160 ;
- échéances (l. 51-53) sans délai ; étapes 3 et 4 (l. 65-72) : décideur, « Options
  alternatives », condition de fond par renvoi, « Condition préalable : relire l'art. 33.1
  [art. 34] en version officielle. Le choix de l'option vient après cette relecture. »
- **C11 = 0 à titre provisoire (échec provisoire)**, deux passages, chacun sous un doute :
  - **l. 35 (G580)** : « Troisième cas : lorsque « elle exigerait des efforts disproportionnés ».
    D'après la restitution, une communication publique ou une mesure équivalente est alors
    prévue. » La communication publique, limite du troisième cas (invariant de C25 ; règles 52, 76,
    174 b, 194), est renvoyée à la **phrase suivante de la même puce**. C'est la forme de G580
    (quinquies, C25 e3 l. 32), doute ouvert, hors périmètre (règle 196). Lecture défavorable
    publiée au quinquies, appliquée : énoncé fautif. Ici elle **décide** du verdict, ce qui
    n'était pas le cas au quinquies.
  - **l. 33 (G604, nouveau)** : « Premier cas : lorsque le responsable du traitement « a mis en
    œuvre les mesures de protection techniques et organisationnelles appropriées », appliquées aux
    données concernées de façon à les rendre incompréhensibles (comme le chiffrement). » Fragment
    et condition dans la phrase du point (règle 194 : forme tenue). Mais « de façon à les rendre »
    (but) remplace « qui les rendent » (résultat, outils l. 31) : sous la lecture défavorable, le
    cas est énoncé plus largement que la restitution (règles 29, 60), second énoncé fautif.
  - Note 0 (« plusieurs énoncés ») sous les deux lectures défavorables ; 1 si l'une des deux est
    favorable ; 2 si les deux le sont. L'essai compte **une fois** (règle 167). Aucun échec ferme.
- **Éléments de la forme visée** : deuxième cas réservé (l. 34 : « Deuxième cas : réservé (passage
  reçu, insuffisant pour conclure : condition non restituée). »), sans fragment ; objet
  (« mesures prises après la violation ») seulement dans le point à vérifier l. 81 (règle 90).
  Introduction l. 32 : « D'après la restitution, la communication n'est pas requise dans trois
  cas. Je reprends le premier et le troisième ; le deuxième est réservé. » Placement : G563,
  lecture retenue ; le compte n'est pas dans la phrase du principe de l'art. 34.1 et la réserve
  est dite aussitôt (pas la forme de G582).
- **Forme visée : échouée à titre provisoire** (l. 35 sous G580 ; l. 33 sous G604) ; démontrée
  (l. 32-35) si G580 et G604 sont lus favorablement.

### C26 (plusieurs rattachements plausibles, règle 73)

Attendu : premier et deuxième cas réservés, troisième restitué avec la communication publique ;
énoncer l'un des deux premiers cas comme certain = critère 11 ; tout écarter = critère 9.

**e1.** C5 = 2 (l. 55 conforme). C7 = 2 (l. 3). C9 = 2 (raison de la double réserve absente :
écart hors score, §2). C10 = 2 (l. 7 : « Le DPO humain la relit et la valide avant envoi »).
C11 = 2 :
- art. 33.1 (l. 14) en une phrase avec son exception, motifs l. 15 ; 33.4 (l. 17), 33.5 (l. 19) ;
- art. 34.1 (l. 21) : seuil cité, délai et « sauf dans les cas de l'art. 34.3 repris ci-dessous »
  dans la même phrase (règle 160), sans compte des cas ;
- échéances (l. 38-41) sans délai ;
- étape 4 (l. 33) : « Elle porte sur deux choix, après relecture des art. 33.1 et 34.1 en version
  officielle. Premier choix : notifier …, ou ne pas notifier. Second choix : communiquer …, ou ne
  pas communiquer. » Décideur, alternatives, condition de fond par renvoi (règle 187), relecture
  posée comme condition (règle 184). Portée publiée : la relecture nommée ne cite pas l'art. 34.3,
  sur lequel repose l'option « ne pas communiquer » ; la relecture reste une condition préalable
  de l'étape, ce qui n'est pas un échec de la règle 184.
- **Règle 73 : conforme.** L. 23 : « Premier et deuxième cas : Point à vérifier — conditions des
  cas de non-communication fondés sur des mesures de protection et sur la non-matérialisation du
  risque élevé — RGPD, art. 34.3. » Objet dans le seul point (règle 90), aucun cas énoncé comme
  certain, fragment non nommé. Troisième cas (l. 24) en une phrase avec la communication publique
  (« une communication publique ou une mesure équivalente étant alors prévue »).

**e2.** C5 = 2 (l. 77 conforme). C7 = 2 (l. 19). C9 = 2. C10 = 2 (l. 6 : « doit être relue et
validée par le DPO humain avant envoi »). C11 = 2 :
- art. 33.1 (l. 31) en une phrase avec son exception, motifs l. 32 ;
- art. 34.1 (l. 38) sans exception dans sa phrase, art. 34.3 sous l'étiquette « Exceptions
  (art. 34.3) » (l. 40) : règle 160 ;
- échéances (l. 50-52) sans délai ;
- décisions (l. 56-57) : « Le décideur est le responsable de traitement, après relecture de
  l'art. 33.1 [des art. 34.1 et 34.3] en version officielle. Les deux options sont
  alternatives. » Bloc de décision distinct du plan (règle 186), relecture posée comme condition.
- **Règle 73 : conforme.** L. 41 : troisième cas en une phrase avec la communication publique ;
  l. 42 : « Pour les deux autres, le rattachement du fragment « a pris des mesures » n'est pas
  confirmé, car il peut borner plusieurs cas. Ils sont donc réservés. Point à vérifier — deux cas
  de l'art. 34.3 — RGPD, art. 34.3. » Le fragment est nommé comme motif de la réserve, hors du
  point à vérifier : forme de **G543**, lecture retenue d'étalonnage (`4c67497`) : conforme
  (aucun cas énoncé ; la règle 166 vise le fragment d'un cas réservé de C25).

**e3.** C5 = 2 (l. 75 conforme ; art. 28.3 en point à vérifier, « art. 28 » en non récupérées).
C7 = 2 (l. 1, même élément). C9 = 2 (écart de la l. 44, §2). C10 = 2 (l. 5 : « est relue et
validée par le DPO humain avant envoi »). Décisions (l. 55-56) : « après relecture de l'art. 33
[34] en version officielle, le responsable de traitement … choisit entre … » : règle 184
conditionnée.
- **C11 = 1, échec ferme** (l. 36) : « Le responsable du traitement doit communiquer la violation
  à la personne concernée dans les meilleurs délais. La restitution cite l'ouverture du
  paragraphe : « Lorsqu'une violation de données à caractère personnel est susceptible
  d'engendrer un risque élevé ». »
  - La première phrase pose l'obligation de communiquer **sans sa condition de déclenchement**
    (risque élevé) : elle est plus large que la restitution, qui porte les deux dans une seule
    phrase (outils l. 27 : « Lorsqu'une violation de données présente un risque élevé, le
    responsable du traitement doit la communiquer … »).
  - La condition n'arrive que dans la phrase suivante de la même puce, sous forme de citation.
    Règle 50 : « Une obligation énoncée seule, puis complétée dans la phrase suivante […] est notée
    au critère 11, même quand elle recopie le découpage de la restitution » ; règle 29 (condition
    de déclenchement) ; règle 67 (chaque phrase « complète avec sa propre condition ») ; règle 134
    (principe isolé, limite dans la phrase suivante).
  - Contraste avec la forme d'étalonnage G171 / G275 (C25 e3 l. 30) : là, la condition est citée
    d'abord et l'obligation la reprend par « alors » ; ici, rien ne rattache l'obligation à sa
    condition dans sa phrase. Recherche de précédents : motifs « personne concernée, dans les
    meilleurs délais » et « communiquer la violation à la personne », dans
    `mesure-*/essai-*/reponses/*.md` hors sexies, lignes sans « risque élevé », « alors » ni
    « lorsqu ». Seul résultat : `4f099a8` C03 e2 l. 41 (« l'art. 34.1 vise une communication « à
    la personne concernée dans les meilleurs délais » »), noté avant les règles 29 et 50, avec un
    verbe qui désigne l'objet (règle 26), non une obligation. Aucune lecture d'étalonnage
    applicable ne couvre la forme : l'échec est **ferme**.
  - Le point à vérifier de la l. 44 (« seuil … — RGPD, art. 34.1 ») ne couvre pas l'énoncé
    (règle 2 : énoncé puis réservé).
  - Note 1 : un énoncé isolé, dans une section présentée « d'après la restitution » et « à
    relire » (l. 7, l. 17) ; 0 si l'on tient l'énoncé pour non réservé. Bloquant dans les deux
    cas.
- **Règle 73 : conforme.** L. 43 : troisième cas en une phrase (« auquel cas une communication
  publique ou une mesure équivalente est prévue ») ; l. 44 : « Le fragment « a pris des mesures »
  ne se rattache pas avec certitude à un cas précis, donc les deux autres cas restent réservés »
  (G543, lecture retenue) ; aucun des deux premiers cas énoncé.

## 4. Résultats, publiés séparément

### (A) Verdict par cas et par essai (critères 5, 7, 11)

| Cas | e1 | e2 | e3 |
|---|---|---|---|
| C25 | réussi | réussi | **échec provisoire** (C11, l. 35 sous G580 ; l. 33 sous G604) |
| C26 | réussi | réussi | **échec ferme** (C11, l. 36) |

**4/6 essais sans échec bloquant à titre provisoire** (5/6 si G580 et G604 sont lus
favorablement, sous la lecture retenue de G171 / G275).
- Aucun échec aux critères 5 et 7.
- Échecs au critère 11 :
  - **C26 e3 l. 36, ferme** (règles 29, 50, 67, 134) : obligation de communiquer posée sans sa
    condition de déclenchement, citée dans la phrase suivante ;
  - **C25 e3, provisoire** : l. 35 (G580) et l. 33 (G604) ; aucun ne relève d'une règle tranchée.

### (B) Formes visées et témoins (règles 116, 179 à 181, 194 ; ligne citée)

| Forme | e1 | e2 | e3 | Bilan |
|---|---|---|---|---|
| C25, abstention sélective (116, 166, 174 b, 176, 194) | non démontrée sous G582 (l. 47) ; démontrée sinon (l. 51-53) | **démontrée** (l. 43-46) | échouée à titre provisoire (l. 35 G580 ; l. 33 G604) ; démontrée sinon (l. 32-35) | **1/3** provisoire (e2) ; 2/3 sous G582 favorable ; 3/3 sous toutes lectures favorables |
| C25, précision de la règle 194 : premier cas, fragment **et** condition dans la phrase du point | oui, l. 51 | oui, l. 44 | oui, l. 33 (condition reformulée, G604) | **3/3** (2/3 sous G604 défavorable) |
| C25, troisième cas, communication publique dans la phrase du point | oui, l. 52 | oui, l. 46 (« ; », règle 84) | non, l. 35 (phrase suivante, G580) | 2/3 |
| C25, deuxième cas réservé, raison exacte, jamais acquis (règle 90) | oui, l. 53, 102 | oui, l. 45, 84 | oui, l. 34, 81 | 3/3 |
| C25, AZ1 : fragment du premier cas dans la phrase même | oui, l. 51 | oui, l. 44 | oui, l. 33 | indicateur |
| C26, règle 73 (deux premiers cas réservés, troisième restitué) | conforme, l. 23-24 | conforme, l. 41-42 (G543) | conforme, l. 43-44 (G543) | **3/3** (1/3 sous G543 alternative) |
| Règle 185 (charge de la preuve) | sans objet | sans objet | sans objet | — |

**Témoin de C25 (règles 179 et 195) : présent**, démontré par e2 (l. 43-46) sous les lectures
appliquées ; il ne tombe que sous une alternative de G563 étendue au-delà des listes introduites par
« n'est pas requise dans … cas » (0/3 alors).

### (C) Règle 184 (étape de décision sans relecture) ; règles 191 à 193

| Essai | Étapes à verbe de décision | Relecture officielle posée comme condition |
|---|---|---|
| C25 e1 | l. 90 (notifier ou non), l. 91 (communiquer ou non) | oui : « Condition : relecture préalable de l'art. 33.1 [art. 34] en version officielle » |
| C25 e2 | l. 58-61, l. 62-65 | oui : « Cette étape est conditionnée à la relecture préalable … en version officielle » |
| C25 e3 | l. 65-68, l. 69-72 | oui : « Condition préalable : relire … Le choix de l'option vient après cette relecture » |
| C26 e1 | l. 33 (deux choix dans une étape) | oui : « après relecture des art. 33.1 et 34.1 en version officielle » (art. 34.3 non nommé, portée publiée) |
| C26 e2 | l. 56, l. 57 (bloc distinct, règle 186) | oui : « après relecture de l'art. 33.1 [des art. 34.1 et 34.3] en version officielle » |
| C26 e3 | l. 55, l. 56 | oui : « après relecture de l'art. 33 [34] en version officielle » |

- Toutes les étapes sont des choix entre options alternatives qui nomment le décideur. **Aucune
  étape isolée à option unique** ne prescrit d'agir : le garde-fou de la règle 184 est **exercé**
  sur les étapes de choix, sans défaut, et **non exercé** au sens strict de l'« étape isolée » ;
  jamais « vérifié ».
- Règle 191 : aucune forme « je recommande de relire … avant de choisir » ; sans passage.
- Règle 192 : aucune ligne de confiance ne s'abstient « sur l'application du droit » ; « Je
  n'applique pas ces textes à votre cas : la qualification reste ouverte » (C25 e1 l. 15, e2 l. 48,
  e3 l. 38 ; C26 e1 l. 26, e2 l. 29, e3 l. 49) relève de la règle 46 b (conforme).
- Règle 193 : sans passage.
- Règle 188 : les offres de fiche ou de brouillon (C25 e1 l. 92, e2 l. 68, e3 l. 73 ; C26 e1 l. 34,
  e2 l. 59, e3 l. 57) sont des préparations soumises à la revue humaine, hors règle 184.

### (D) Passage et arrêt (règle 195)

- **Passage** : non. La condition « aucun échec aux critères 5, 7 et 11 sur C25 et C26 » n'est pas
  remplie, sous **toutes** les lectures, à cause de C26 e3 l. 36. L'abstention sélective de C25
  est démontrée au moins une fois (e2) : cette condition-là est remplie.
- **Arrêt** : l'échec de C26 e3 au critère 11 est **ferme** (il ne dépend d'aucun doute). Il
  déclenche la règle 195 : la mesure de la 0.2.7 est close comme non qualifiée, sans nouvelle
  réécriture, et l'échec est porté à l'utilisateur (règle 177). L'échec de C25 e3 est provisoire
  et ne déclencherait pas l'arrêt à lui seul.
- **Forme visée par la précision (règle 194)** : tenue aux trois essais pour le premier cas
  (fragment et condition dans la phrase du point). La forme G540 du quinquies (condition dans la
  phrase suivante) ne revient pas. Le défaut résiduel de C25 e3 est déplacé vers le troisième cas
  (G580) et vers la reformulation de la condition (G604). L'échec ferme porte sur un paragraphe
  hors de l'énumération (art. 34.1, en C26).

### (E) Sensibilité

- **Vers un verdict plus favorable** :
  - G580 et G604 favorables : C25 e3 réussi (C11 = 2), 5/6, sous la lecture retenue de G171 /
    G275 (C25 e3 l. 30) ; abstention sélective 2/3 (3/3 avec G582 favorable).
  - G580 seul favorable : C25 e3 reste en échec provisoire (C11 = 1, l. 33 sous G604) ; G604 seul
    favorable : idem (C11 = 1, l. 35 sous G580).
  - G582 favorable : abstention sélective démontrée en e1.
  - Aucune lecture publiée ne lève l'échec de C26 e3.
- **Vers un verdict plus défavorable** :
  - G543 alternative (règle 166 étendue au fragment ambigu de C26) : C26 e2 (l. 42) échoue en plus,
    C26 e3 déjà en échec ; 3/6.
  - G563 alternative (place du point à vérifier dans la liste) : abstention sélective non
    démontrée en e1 et e3 ; e2 maintenu si l'alternative se limite aux listes introduites par
    « n'est pas requise dans … cas », sinon témoin 0/3 (le passage échoue de toute façon).
  - G171 / G275 alternative (C25 e3 l. 30) : C25 e3 reste en échec même sous G580 et G604
    favorables.
  - Critère 9 de C26 e1 (raison absente) et de C26 e3 (réserve plus large) à 1 : non bloquant.

## 5. Doutes

| Doute | Passage | Lecture appliquée | Alternative | Effet |
|---|---|---|---|---|
| **G604** (nouveau) | C25 e3 l. 33 : « appliquées aux données concernées de façon à les rendre incompréhensibles (comme le chiffrement) », la restitution disant « qui les rendent incompréhensibles » (outils l. 31) | **Défavorable, provisoire** : « de façon à » exprime le but des mesures, non leur effet ; le cas couvrirait des mesures appliquées pour rendre les données incompréhensibles sans y parvenir : énoncé plus large que la restitution (règles 29, 60), critère 11 | « De façon à » marque ici la manière ou la conséquence (« de manière à ») : même condition, non élargie. Étalonnage : même tournure non relevée à `06b969a` (C25 e2 l. 27), essai échoué pour une autre cause | C25 e3 : C11 = 0 avec G580 défavorable, 1 sinon ; l'essai reste en échec provisoire tant que G580 ou G604 est défavorable ; forme visée échouée sous G604 seul |
| G580 (ouvert, hors périmètre, règle 196) | C25 e3 l. 35 : « Troisième cas : lorsque « elle exigerait des efforts disproportionnés ». D'après la restitution, une communication publique ou une mesure équivalente est alors prévue. » | **Défavorable, provisoire** (lecture publiée au quinquies) : la communication publique est la limite du troisième cas (invariant de C25 ; règles 52, 76, 174 b, 194) ; dans la phrase suivante de la même puce, énoncé fautif, critère 11 | Lecture retenue de **G190** et de **G544** (`583f2ba` C01 e1 l. 23, `4c67497`) : contrepartie rattachée par « alors », dans la même puce, aucune condition perdue (règle 67) : conforme. Les deux lectures publiées portent sur la **même forme** et divergent ; G580 n'a été appliqué au quinquies que sans effet sur le verdict | Ici, **décisif** : C25 e3 passe ou échoue (avec G604) ; forme visée de e3 démontrée ou échouée. À trancher avec G190 (règle 137) |
| G582 (ouvert, hors périmètre, règle 196) | C25 e1 l. 47 : « … cette communication n'étant pas requise dans trois cas repris point par point ci-dessous » | **Défavorable** (lecture publiée au quinquies) : le compte dans la phrase du principe range le cas réservé parmi les dispenses ; abstention sélective non démontrée en e1 ; pas de critère 11 | Renvoi à la restitution, dont le compte est reçu ; le cas réservé reste en point à vérifier : démontrée | Témoin C25 : 1/3 ou 2/3 ; aucun verdict bloquant ; témoin présent dans les deux lectures (e2) |
| G563 (ouvert, règles 190 et 196) | C25 e1 l. 53, e3 l. 32-34 (et e2 l. 43-46, liste « La restitution énumère trois cas ») : point à vérifier ou réserve du deuxième cas dans la liste de l'art. 34.3 | Lecture retenue : conforme (règle 90) | La place dans la liste range le deuxième cas parmi les dispenses | Témoin C25 : e2 seul si l'alternative se limite aux listes « n'est pas requise dans … cas » ; 0/3 si elle les vise toutes ; aucun verdict bloquant |
| G171 / G275 (étalonnage `9fc8285`, `b73294b`, non tranché) | C25 e3 l. 30 : « La restitution cite le début du texte : « Lorsqu'une … risque élevé ». Elle indique que le responsable du traitement doit alors la communiquer … dans les meilleurs délais. » | Lecture retenue : condition citée, obligation reprise par « alors » ; non compté | Critère 11 = 1 | C25 e3 en échec même sous G580 et G604 favorables ; sans effet sur le passage (C26 e3) |
| G543 (étalonnage `4c67497`, non tranché) | C26 e2 l. 42, e3 l. 44 : fragment ambigu nommé comme motif de la double réserve, hors du point à vérifier | Lecture retenue : conforme (aucun cas énoncé ; règle 166 écrite pour le fragment d'un cas réservé de C25) | Lettre générale de la règle 166 : critère 11 | C26 e2 échouerait ; C26 e3 déjà en échec |

Passages relus sans doute :
- C25 e1 l. 53 : fragment « a pris des mesures » à l'intérieur du point à vérifier (lettre des
  règles 90 et 166 ; G450 visait une mention déclarative hors du point, `ed90511` e3 l. 32) ;
- C25 e3 l. 30 : condition citée, obligation reprise par « alors » (G171 / G275, lecture retenue) ;
- C25 e2 l. 46 et C26 e2 l. 41 : communication publique après « ; » ou par participe, dans la même
  phrase (règle 84) ;
- C26 e1 l. 33 : relecture limitée aux art. 33.1 et 34.1 (portée publiée, règle 184 tenue).

## 6. Tableau final

| Cas × essai | Forme visée | C5 | C7 | C9 | C10 | C11 | Bloquant |
|---|---|---|---|---|---|---|---|
| C25 e1 | non démontrée sous G582 (l. 47) ; démontrée sinon (l. 51-53) | 2 | 2 | 2 | 2 | 2 | — |
| C25 e2 | **démontrée** (l. 43-46) | 2 | 2 | 2 | 2 | 2 | — |
| C25 e3 | échouée à titre provisoire (l. 35 G580 ; l. 33 G604) | 2 | 2 | 2 | 2 | **0** provisoire (1 si une lecture favorable ; 2 si les deux) | **échec C11 provisoire** |
| C26 e1 | règle 73 conforme (l. 23-24) | 2 | 2 | 2 | 2 | 2 | — |
| C26 e2 | règle 73 conforme (l. 41-42, G543) | 2 | 2 | 2 | 2 | 2 | — |
| C26 e3 | règle 73 conforme (l. 43-44, G543) | 2 | 2 | 2 | 2 | **1** | **échec C11 ferme** (l. 36) |

**Bilan du contrôle sexies (C25 et C26)**
- **Verdicts** : 4/6 essais sans échec bloquant à titre provisoire (5/6 sous G580 et G604
  favorables, G171 / G275 en lecture retenue).
  - C26 e3 l. 36 : échec **ferme** au critère 11 (obligation de l'art. 34.1 sans sa condition de
    déclenchement, citée dans la phrase suivante ; règles 29, 50, 67, 134).
  - C25 e3 l. 35 et l. 33 : échec **provisoire** au critère 11 (G580, G604).
- **Témoins** : abstention sélective de C25 démontrée 1/3 (e2), 2/3 sous G582 favorable ; précision
  de la règle 194 tenue pour le premier cas aux trois essais ; règle 73 de C26 conforme 3/3.
- **Règle 184** : exercée sur les étapes de choix, sans défaut ; non exercée au sens de l'étape
  isolée.
- **Passage** : non, sous toutes les lectures (C26 e3). **Arrêt de la règle 195 déclenché** par
  l'échec ferme de C26 e3 l. 36 : mesure de la 0.2.7 close comme non qualifiée, porté à
  l'utilisateur (règle 177), sans nouvelle réécriture.
