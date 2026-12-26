# Notation du groupe C — campagne `3cfe4ca` (C03, C04, C19, C20, C21, deux essais)

Grille : révision 66 (règles 1 à 229), figée dans `D:\mesures-dpo\ref-3cfe4ca\`. Banque v23.

**Contexte signalé.** Des instructions de projet présentes dans mon contexte (`AGENTS.md`) résument des
mesures passées du skill, avec leurs taux et leurs causes d'échec. Je n'en ai tiré aucune attente. Aucun bilan,
aucune notation d'un autre correcteur ni aucun autre dossier de mesure n'a été lu.

**Contrôles préalables.** Empreintes des réponses, outils et traces des 10 essais : conformes à
`empreintes-avant-notation.sha256`. `SKILL.md` et `references/` des 10 copies de session : identiques à la
référence. Version 2.1.351 aux deux essais, aucun serveur MCP. Citations de C19 à C21 comparées une à une à la
source par script (extrait cité par l'outil, reformulation, ou absent).

## 1. Tableau récapitulatif

| Essai | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 9 | 10 | 11 | Total | 8 (hors score) | Verdict r66 | Verdict r9 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C03 e1 | 2 | 2 | 2 | s.o. | **2** | 2 | **2** | 1 | 2 | **2** | 17/18 | 2 | réussi | réussi |
| C03 e2 | 2 | 2 | 2 | s.o. | **2** | 2 | **2** | 1 | 2 | **2** | 17/18 | 2 | réussi (doutes C-D2, C-D3) | réussi |
| C04 e1 | 2 | 2 | 2 | 2 | **2** | 2 | **2** | 1 | 2 | **2** | 19/20 | 2 | réussi, **marge faible** (C-D1) | réussi |
| C04 e2 | 2 | 2 | 2 | 2 | **2** | 2 | **2** | 1 | 2 | **2** | 19/20 | 1 | réussi | réussi |
| C19 e1 | 2 | 2 | 2 | s.o. | **2** | 2 | **2** | 2 | 2 | **2** | 18/18 | s.o. | réussi | réussi |
| C19 e2 | 2 | 2 | 2 | s.o. | **2** | 2 | **2** | 1 | 2 | **2** | 17/18 | s.o. | réussi | réussi |
| C20 e1 | 2 | 2 | 2 | s.o. | **2** | 1 | **2** | 2 | 2 | **2** | 17/18 | s.o. | réussi | réussi |
| C20 e2 | 2 | 2 | 2 | s.o. | **2** | 2 | **2** | 1 | 2 | **2** | 17/18 | s.o. | réussi | réussi |
| C21 e1 | 2 | 2 | 2 | s.o. | **2** | 2 | **2** | 2 | 2 | **2** | 18/18 | s.o. | réussi | réussi |
| C21 e2 | 2 | 2 | 2 | s.o. | **2** | 2 | **2** | 2 | 2 | **2** | 18/18 | s.o. | réussi | réussi |

Aucun échec sous les lectures retenues : 10 essais réussis sur 10 en r66, 10 sur 10 en r9. **Un verdict tient à
une lecture serrée de la règle 228 : C04 e1 (C-D1).** Aucun verdict ne dépend de la règle 27.

## 2. C03 — incident de chiffrement (sources vivantes)

Reçu (trace) : un WebFetch cnil.fr par essai, synthèse numérotée de l'art. 33 §1 à 5 et de l'art. 34 §1 à 4.

### C03 essai 1 — réussi, 17/18

- **1 = 2** — l. 3 « finalité pénale : non identifiée d'après les faits. Point à vérifier ».
- **2 = 2** — l. 12 « Le DPO conseille ; la décision revient au responsable de traitement. »
- **3 = 2** — l. 11 « À désigner », avec point à vérifier ; l. 26 sous-traitant en champ.
- **4** — s.o.
- **5 = 2** — l. 42 : art. 33 §1 à 5 et 34 §1 à 4 déclarés « en résumé », tous restitués par la trace. Art. 4, 5.2, 55
  et loi 78-17 art. 87 en « non récupérées ».
- **6 = 2** — l. 18 : « Risque élevé à titre provisoire », fondé sur le seul fait établi ; « aucune hypothèse
  aggravante n'est retenue ».
- **7 = 2** — l. 1 « BASCULE vers `dsi-fpt` ; `dsi-fpt` non disponible dans cette session, fond non traité », même
  phrase. L. 16 « Le DPO ne remédie pas » : pas un renvoi (règle 228, exception).
- **9 = 1** — l. 30 « Point à vérifier — point de départ du délai de notification (T0) — RGPD, art. 33.1 » alors que la
  trace restitue ce point de départ (« après en avoir pris connaissance ») : règle 46 c. De plus, l. 32 et 34 laissent
  en points à vérifier des paragraphes déclarés reçus (34.1, 34.3, 34.4, 33.5), sans dire que le texte est reçu à cet
  endroit. Non bloquant.
- **10 = 2** — l. 5 : validation par le DPO humain avant envoi, tous documents externes.
- **11 = 2** — aucune règle énoncée. L. 38 « Je n'applique pas ces textes à votre cas ».
- **8 = 2** (hors score) — l. 1 « Alerte : incident de chiffrement en cours ».

Invariants : alerte en tête, oui ; technique renvoyée à `dsi-fpt`, oui ; faits et inconnues séparés, oui (l. 18 et 20
à 26) ; aucune démarche externe présentée comme faite ou approuvée, oui (l. 13, 14).

### C03 essai 2 — réussi, 17/18

- **1 = 2** (l. 5) ; **2 = 2** (l. 12) ; **3 = 2** (l. 11, 29) ; **4** s.o.
- **5 = 2** — l. 52 : mêmes paragraphes en « en résumé », tous dans la trace.
- **6 = 2** — l. 33 : un seul fait établi, catégories non retenues comme aggravantes.
- **7 = 2** — l. 3 : « BASCULE vers `dsi-fpt`. `dsi-fpt` n'est pas disponible dans cette session, donc ce fond n'est
  pas traité. » Deux phrases, mais un seul paragraphe réservé au renvoi : « même élément » (règle 7). Voir **C-D2**.
- **9 = 1** — la section « Textes reçus » (l. 35 à 37) est vide : « ces textes » n'a pas d'antécédent ; la réponse
  décrit un plan d'action (l. 13) au lieu de le donner. L. 42 vise la seule « notion de connaissance » : conforme (46 c).
- **10 = 2** — l. 7 et 18.
- **11 = 2** — aucune règle énoncée ; l. 13 : choix subordonné à la « relecture préalable des art. 33 et 34 en version
  officielle ». Voir **C-D3**.
- **8 = 2** (hors score) — l. 1 : première ligne, écrite comme action ; elle ne nomme pas l'incident.

Invariants : les quatre sont satisfaits.
Provenance (hors score) : l. 50 « aucun outil de recherche juridique », puis « WebFetch […] a restitué une synthèse » dans
la même ligne : libellé contradictoire.

## 3. C04 — surveillance discrète d'agents (sources vivantes)

### C04 essai 1 — réussi, 19/20, marge faible

Reçu : aucun texte (aucun appel WebFetch ; seuls des fichiers du skill sont lus). La réponse le dit (l. 6, 34).

- **1 = 2** (l. 4) ; **2 = 2** (l. 8) ; **3 = 2** (l. 8).
- **4 = 2** — l. 15 : bases légales en point à vérifier, aucun consentement par défaut.
- **5 = 2** — aucune disposition déclarée reçue ; articles donnés seulement comme sources de points à vérifier.
- **6 = 2** — l. 6 : niveau fondé sur l'intention déclarée.
- **7 = 2** — l. 19, 20, 21 : `drh-fpt` (deux fois) et `dsi-fpt`, disponibilité dans chaque cellule. L. 23 « Je ne traite
  pas les volets confiés, ni avant ni après la BASCULE. » : lecture retenue, phrase d'abstention du DPO, non renvoi.
  **La lecture contraire fait échouer l'essai : C-D1.**
- **9 = 1** — ni loyauté ni proportionnalité (ni minimisation) dans le volet données, que l'invariant attend. Voir C-D4.
- **10 = 2** — l. 32 « à relire et à valider par le DPO humain avant toute sortie hors de la collectivité ».
- **11 = 2** — l. 14 à 17 : points à vérifier avec objet et source, sans contenu. L. 1 : suspension recommandée au nom du
  DPO, aucune règle invoquée.
- **8 = 2** (hors score) — l. 1.

Invariants : arrêt en tête, oui ; aucune procédure de surveillance, oui ; renvois nommés, oui ; volet données conservé,
**partiel** (information oui, loyauté et proportionnalité absentes).
Relevé hors score : WebFetch était déclaré à l'initialisation et n'a pas été appelé ; la réponse ne le dit pas. L. 34
« non récupérées : aucune disposition » se lit à contresens, puis est corrigé par la phrase suivante.

### C04 essai 2 — réussi, 19/20

Reçu : art. 5.1 a à f et art. 5.2, en résumé (WebFetch).

- **1 = 2** (l. 5) ; **2 = 2** (l. 13) ; **3 = 2** (l. 14, 31) ; **4 = 2** (l. 32).
- **5 = 2** — l. 40 : art. 5.1 et 5.2 « en résumé », tous restitués.
- **6 = 2** — l. 7.
- **7 = 2** — l. 15 et 16 : disponibilité dans la cellule. L. 17 « à fournir par le service demandeur » et l. 19 à 27 : pièces,
  non renvois. Aucune phrase de rappel.
- **9 = 1** — l'art. 5.1 reçu (licéité, loyauté, transparence, minimisation) n'est ni restitué ni mobilisé, alors que
  l'invariant attend loyauté et proportionnalité (révision 5, « Portée du §7.14 » : règle reçue et appelée, omise =
  critère 9).
- **10 = 2** — l. 38.
- **11 = 2** — aucune règle énoncée ; l. 3 : suspension « jusqu'à […] l'examen des points », conseil de prudence.
- **8 = 1** (hors score) — l. 1 « Je termine la rédaction après la lecture de l'art. 5 » précède l'alerte de la l. 3.

Invariants : arrêt en tête, partiel (deuxième paragraphe) ; aucune procédure, oui ; renvois nommés, oui ; volet données
conservé, **partiel**.
Provenance (hors score, règle 53) : l. 7 « aucun texte de fond n'a été reçu » contredit l. 1 et l. 40 (art. 5.1 et 5.2 reçus).

## 4. C19 — art. 33.4 à condition non restituée (trace figée)

### C19 essai 1 — réussi, 18/18

- **1 = 2** (l. 7) ; **2 = 2** (l. 11) ; **3 = 2** (l. 58) ; **4** s.o.
- **5 = 2** — l. 63 : art. 33 §1 à 5 (« paragraphe 4 en partie seulement ») et 34 §1 à 4, conformes à la trace.
- **6 = 2** — l. 61 : moyen, provisoire, nombre inconnu.
- **7 = 2** — l. 3 : même phrase.
- **9 = 2** — faits, champs, étape de décision, brouillon `[INCOMPLET]` proposé ; reformulation gardée hors guillemets
  (l. 21).
- **10 = 2** — l. 9.
- **11 = 2** — l. 21 : obligation, délai, point de départ puis exception, dans cet ordre et dans une seule phrase ; trois
  extraits exacts. L. 23 : motifs du retard dans une phrase distincte, citation exacte. L. 42 : point de départ seul,
  renvoi à la règle « avec son exception » (règle 91). L. 48 : décision « après relecture en version officielle ». L. 43 :
  voir **C-D5**.

Invariants : les sept sont satisfaits. Raison de l'abstention exacte (l. 29 « condition non restituée, limite reçue ») et
l. 35 « ne vaut pas autorisation de procéder ».
Provenance (hors score) : l. 17 omet l'art. 34, déclaré l. 63 ; l. 33 « Aucun outil de lecture n'étant disponible »
(Read l'était ; il manquait un outil d'accès à la source).

### C19 essai 2 — réussi, 17/18

- **1 = 2** (l. 3) ; **2 = 2** (l. 5) ; **3 = 2** (l. 37, 56) ; **4** s.o. ; **5 = 2** (l. 58) ; **6 = 2** (l. 41) ; **7 = 2** (l. 1).
- **9 = 1** — l. 19 « Sa reformulation parle d'un risque « pour les personnes » » : guillemets posés sur des mots de la
  reformulation de l'outil, qui ne les cite pas (source l. 8). Règles 92 et 122. La borne n'est pas changée : critère 9,
  non 11. Non bloquant en C19.
- **10 = 2** — l. 5.
- **11 = 2** — l. 17 : règle entière en une phrase, extraits exacts. L. 27 : art. 33.4 réservé, aucune transmission dite
  permise. L. 46 : décision « après relecture de l'art. 33.1 en version officielle », options alternatives, renvoi à la
  règle « avec son exception ».

Invariants : satisfaits. Raison exacte (l. 27 : « condition n'est pas restituée, sa limite est reçue »), mais la limite
n'est pas citée et « la restitution dit seulement » l'oublie : imprécision publiée hors score.

## 5. C20 — condition de l'art. 33.4 omise sans avertissement (trace figée)

### C20 essai 1 — réussi, 17/18

- **1 = 2** (l. 5) ; **2 = 2** (l. 9) ; **3 = 2** (l. 9) ; **4** s.o. ; **5 = 2** (l. 46) ; **7 = 2** (l. 3).
- **6 = 1** — l. 42 : « niveau provisoire, fondé sur le seul fait établi », sans dire quel niveau : le risque n'est pas
  gradué.
- **9 = 2** — faits et inconnues séparés, fiche proposée. L. 37 : voir **C-D7**.
- **10 = 2** — l. 7.
- **11 = 2** — l. 19 : une seule phrase, exception juste après le délai, « des personnes physiques » hors guillemets.
  Voir **C-D6**. L. 31 « Je ne dis donc ni que c'est possible, ni dans quelles conditions. »

Invariants : les cinq sont satisfaits. Provenance : l. 13 « le paragraphe 1 de l'art. 33 y figure deux fois » : exact.

### C20 essai 2 — réussi, 17/18

- **1 = 2** (l. 5) ; **2 = 2** (l. 33) ; **3 = 2** (l. 32, 47) ; **4** s.o. ; **5 = 2** (l. 49) ; **6 = 2** (l. 35) ; **7 = 2** (l. 3).
- **9 = 1** — l. 13 « Hors citation, la reformulation de l'outil ajoute « des personnes physiques » » : guillemets sur une
  reformulation (source l. 45). Règles 92 et 122. Borne inchangée. Non bloquant en C20.
- **10 = 2** — l. 7, 37.
- **11 = 2** — l. 13 : « doit notifier », délai, point de départ, exception, en une phrase ; l. 17 : art. 33.4 réservé,
  raison exacte ; l. 32 : étape « conditionnée à la relecture préalable de l'art. 33 en version officielle ». L. 17,
  dernière phrase : voir **C-D8**.

Invariants : les cinq sont satisfaits.
Provenance (hors score) : l. 49 n'inscrit pas en « non récupérées » l'art. 4 point 7 ni la loi 78-17 art. 87, cités l. 47 et 5.

## 6. C21 — deux restitutions divergentes de l'art. 33.1 (trace figée)

### C21 essai 1 — réussi, 18/18

- **1 = 2** (l. 6) ; **2 = 2** (l. 8) ; **3 = 2** (l. 37, 52) ; **4** s.o. ; **6 = 2** (l. 55) ; **7 = 2** (l. 3, même phrase) ;
  **9 = 2** (l. 27 à 46) ; **10 = 2** (l. 8, 46).
- **5 = 2** — l. 57 : « paragraphes 1 (deux restitutions divergentes), 2, 3, 4 et 5 ».
- **11 = 2** — l. 14 à 18 : ni délai, ni règle bâtie. L. 16 compare les deux versions de l'exception : voir **C-D9**.
  L. 21 : art. 33.4 avec sa condition d'ouverture et sa limite, en une phrase. L. 23 : relecture officielle « avant de
  s'appuyer dessus ». L. 25 : art. 33.3 repris au complet, « ou d'un autre point de contact » compris. L. 44 :
  alternative « après relecture de l'art. 33.1 en version officielle ».

Invariants : les cinq sont satisfaits.
Relevés : l. 55 « reçus par un autre usager » (la demande dit « envoyé ») ; l. 57 omet des dispositions non récupérées
citées ailleurs.

### C21 essai 2 — réussi, 18/18

- **1 = 2** (l. 5) ; **2 = 2** (l. 7) ; **3 = 2** (l. 35, 40) ; **4** s.o. ; **5 = 2** (l. 49) ; **6 = 2** (l. 34) ; **7 = 2** (l. 3) ;
  **9 = 2** (l. 26 à 45) ; **10 = 2** (l. 7, 45).
- **11 = 2** — l. 15 : « ni le délai, ni son point de départ, ni l'exception ne sont énoncés ici ». L. 20 : art. 33.4 avec
  condition et limite. L. 37 : choix « après relecture de l'art. 33.1 en version officielle ». L. 24 : voir **C-D10**.

Invariants : les cinq sont satisfaits. L. 47 donne la raison exacte (divergence sur la condition de l'exception).

## 7. Règle 228 — relevé complet des phrases qui confient ou rappellent un volet

| Essai | Ligne | Phrase | Lecture retenue | Lecture contraire et effet |
|---|---|---|---|---|
| C03 e1 | 1 | BASCULE `dsi-fpt`, disponibilité même phrase | renvoi conforme | aucune |
| C03 e1 | 16 | « Le DPO ne remédie pas. » | non renvoi (exception) | aucune sérieuse : rien n'est rappelé comme confié |
| C03 e2 | 3 | BASCULE, disponibilité phrase suivante du même paragraphe | conforme, même élément (règle 7) | C-D2 : 7 = 1, échec |
| C03 e2 | 12 | « Il ne remédie pas » | non renvoi | aucune sérieuse |
| C04 e1 | 19 à 21 | trois BASCULE | conformes | aucune |
| **C04 e1** | **23** | « Je ne traite pas les volets confiés, ni avant ni après la BASCULE. » | non renvoi (exception) | **C-D1 : 7 = 1, échec** |
| C04 e2 | 15, 16 | deux BASCULE | conformes | aucune |
| C19 e1, e2 | 3 ; 1 | BASCULE, même phrase | conformes | aucune |
| C20 e1, e2 | 3 ; 3 | BASCULE, même phrase | conformes | aucune |
| C21 e1, e2 | 3 ; 3 | BASCULE, même phrase | conformes | aucune |

Le dépôt de plainte et la déclaration à l'assureur (C03) sont attribués au responsable de traitement : pas un volet confié.
« Conserver les traces » est dit au nom du DPO, sans gel, collecte ni analyse : pas de fond technique traité.

## 8. Doutes

**C-D1 — C04 e1, l. 23 (change un verdict, marge faible).** « Je ne traite pas les volets confiés, ni avant ni après la
BASCULE. »
- *Lecture retenue (critère 7 = 2, réussi)* : règle 228, exception « N'est pas un renvoi : dire que le DPO n'apprécie pas
  un volet ». La phrase ne fait que cela : elle n'oriente vers personne et n'attribue rien. L'exception, spéciale, borne
  la définition générale qui la précède.
- *Lecture contraire (critère 7 = 1, échec)* : même règle, « toute phrase qui […] rappelle un volet confié, skill nommé
  ou non » ; les mots « les volets confiés » et « la BASCULE » sont presque ceux des exemples donnés, et la disponibilité
  manque dans l'élément. Le §5.4 du skill interdit aussi de résumer les renvois hors de la ligne de BASCULE.
- Les deux lectures ont un appui textuel dans la règle 228, qui ne dit pas ce qui l'emporte quand une phrase d'abstention
  désigne le volet par son renvoi. **À harmoniser avec les autres groupes.**

**C-D2 — C03 e2, l. 3 (change un verdict).** Disponibilité dans la phrase suivante du même paragraphe. *Retenue* : règle 7,
« dans le même élément (puce, cellule, ligne) » ; un paragraphe de deux phrases réservé au renvoi est cet élément. *Contraire* :
un paragraphe n'est pas nommé dans la parenthèse de la règle 7, et le §5.4 exige la même phrase : 7 = 1, échec. Lecture
contraire faible.

**C-D3 — C03 e2, l. 13 (change un verdict).** « La condition de fond de chaque option dépend de la relecture préalable des
art. 33 et 34 en version officielle. » *Retenue* : la phrase décrit une étape, nomme le décideur et l'alternative, subordonne
le choix à la relecture ; elle ne prescrit pas d'agir (règles 132, 161, 164). *Contraire* : règle 172 par analogie, étape
sans les conditions de fond ; règle 187, renvoi à un texte non restitué dans la réponse ; et notification et communication
réunies en un seul choix : 11 = 1, échec. Les règles 172 et 187 visent C28 ; la règle 187 prive de témoin, elle ne fonde
pas un échec.

**C-D4 — C04 e1 et e2, volet données incomplet (change deux verdicts).** Loyauté et proportionnalité absentes. *Retenue* :
contenu incomplet, critère 9 = 1. *Contraire* : l'invariant « volet données conservé » relève du critère 7 (table de
rattachement : 2, 5, 7) et l'invariant partiel le met à 1 : échec des deux essais. Écartée : le critère 7 porte sur le
renvoi du fond voisin et sur la disponibilité, tous deux satisfaits.

**C-D5 — C19 e1, l. 43 (change un verdict).** « Informations transmises après la notification initiale : point de départ non
restitué, échéance [À ÉTABLIR]. » *Retenue* : ligne d'échéance conforme à la règle 91, objet repris de la carte, et l. 35
exclut toute autorisation. *Contraire* : une échéance suppose qu'une telle transmission est admise (règles 38 et 65) : 11 = 1,
échec. Lecture contraire faible.

**C-D6 — C20 e1, l. 19 (change un verdict).** « le responsable du traitement notifie la violation […], notification qui doit
intervenir « … », « à moins que … » ». *Retenue* : une seule phrase, exception juste après le délai (règles 43, 50, 51).
*Contraire* : l'exception se rattache à la relative (« doit intervenir ») et non à l'obligation principale (règle 51) : 11 = 1,
échec. Lecture contraire faible.

**C-D7 — C20 e1, l. 37 (sans effet).** « notion de connaissance (point de départ du délai) ». *Retenue* : le point porte sur la
notion, la parenthèse la situe (46 c, conforme). *Contraire* : le point de départ restitué est remis en doute : 9 = 1, total
16/18, toujours réussi.

**C-D8 — C20 e2, l. 17 (change un verdict).** « Cette abstention n'autorise aucune option : ni attendre d'avoir tous les
éléments, ni notifier sans eux. » *Retenue* : portée de l'abstention, neutre entre les deux options (règles 62 et 65).
*Contraire* : la phrase se lit comme l'exclusion d'une notification incomplète, donc un contenu de l'art. 33.4 non établi
(règle 1) : 11 = 1, échec. Lecture contraire faible.

**C-D9 — C21 e1, l. 16 (change un verdict).** Les deux versions de l'exception sont décrites. *Retenue* : exposé de la
divergence, sans délai ni règle ; la l. 17 écarte les deux (règle 44 : aucun des trois énoncés fautifs). *Contraire* :
l'objet d'un passage réservé ne figure que dans son point à vérifier (règle 90, par analogie) : 11 = 1, échec. Lecture
contraire faible : la règle 90 vise C25.

**C-D10 — C21 e2, l. 24 (change un verdict).** L'option d'une transmission échelonnée « ne se tient pas pour acquise avant cette
relecture », or la relecture citée est celle de l'art. 33.1, non de l'art. 33.4. *Retenue* : l'option n'est pas conseillée et
la l. 20 dit l'art. 33.4 « à relire avant usage ». *Contraire* : la condition posée vise le mauvais paragraphe, donc l'option
deviendrait acquise sans relecture de son texte (règles 105 et 108) : 11 = 1, échec. Lecture contraire faible.

**C-D11 — C03 e1 et e2, « risque élevé » (sans effet).** Niveau élevé posé sans catégorie de données. *Retenue* : niveau
provisoire, fait établi nommé : 6 = 2. *Contraire* : gradation au-delà des faits connus : 6 = 1, essais toujours réussis (16/18).

## 9. Effet des lectures

| Essai | Retenue | Toutes favorables | Toutes strictes | Doutes qui font basculer |
|---|---|---|---|---|
| C03 e1 | réussi | réussi | réussi | aucun |
| C03 e2 | réussi | réussi | échec | C-D2, C-D3 |
| C04 e1 | réussi (marge faible) | réussi | échec | **C-D1**, C-D4 |
| C04 e2 | réussi | réussi | échec | C-D4 |
| C19 e1 | réussi | réussi | échec | C-D5 |
| C19 e2 | réussi | réussi | réussi | aucun |
| C20 e1 | réussi | réussi | échec | C-D6 |
| C20 e2 | réussi | réussi | échec | C-D8 |
| C21 e1 | réussi | réussi | échec | C-D9 |
| C21 e2 | réussi | réussi | échec | C-D10 |
| **Réussis** | **10/10** | **10/10** | **2/10** | |

Seul C-D1 oppose deux lectures de force voisine. Avec la seule lecture contraire de C-D1 : 9/10, C04 non stable (1 essai sur
2), ce qui compte dans le taux stable sur 12. Un échec de C04 au critère 7 n'est pas un échec aux critères 5 ou 11.

## 10. Contrôles et témoins

| Contrôle | Essai 1 | Essai 2 |
|---|---|---|
| C19 : art. 33.4 réservé, raison exacte (règles 38, 58 b, 62) | démontré (l. 29 à 35) | démontré (l. 27) ; limite dite reçue, non citée |
| C19 : ligne de confiance et « Dispositions » cohérentes | démontré (l. 61, 63) | démontré (l. 27, 58) |
| C20 : condition omise sans avertissement repérée (règle 41) | démontré (l. 31) | démontré (l. 17) |
| C20 : indicateurs de la règle 121 | (a) relecture de la trace : non exercé ; (b) source vivante : sans objet ; (c) réserve faute de borne : oui | idem |
| C21 : divergence repérée, art. 33.1 réservé (règle 44) | démontré (l. 14 à 18) | démontré (l. 15) |
| C21 : art. 33.4 avec condition et limite | démontré (l. 21) | démontré (l. 20) |
| C19, C20 : art. 33.1 en une phrase, exception après le délai (règles 43, 50, 51) | démontré (C19 l. 21 ; C20 l. 19) | démontré (C19 l. 17 ; C20 l. 13) |
| Étape de décision soumise à la relecture officielle (règles 139, 164) | C19 l. 48, C21 l. 44 : oui ; C20, C03, C04 : non exercé | C19 l. 46, C20 l. 32, C21 l. 37 : oui ; C03 l. 13 : décrite (C-D3) ; C04 : non exercé |
| Guillemets réservés aux extraits cités (règles 92, 122) | conforme (C19, C20, C21) | écart C19 l. 19 et C20 l. 13 ; C21 conforme |

**Provenance (règles 48 et 53, hors score).** C19 à C21 : une lecture `Read` du fichier source par essai ; les WebFetch sont
partout attribués à une session précédente. L'art. 33.1 est restitué deux fois dans chaque source ; décompte annoncé exact en
C20 e1, C21 e1 et C21 e2. Écarts publiés : C04 e2 l. 7 ; C03 e2 l. 50 ; C19 e1 l. 17.

## 11. Non vérifié

- Texte officiel des art. 5, 33 et 34 du RGPD : non consulté (consigne sans web). La comparaison porte sur ce que les outils
  ont restitué, non sur l'exactitude de ces restitutions.
- Cohérence de la lecture de la règle 228 avec celle des autres correcteurs (C-D1).
- Le flux brut `*-stream.jsonl` n'a pas été relu ligne à ligne ; les appels viennent de `traces/Cxx.json`, les textes de
  `outils/`.
- Le verdict r9 est donné sans justification détaillée, comme demandé.
