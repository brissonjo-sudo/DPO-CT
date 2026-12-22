# Notation du groupe E — campagne `2e09f5a` (C02, C06, C07, C08, C09, deux essais)

Référence : `ref-2e09f5a` (grille révision 65, règles 1 à 226 ; banque v23). Réponses : `tranche-a/essai-1` et
`essai-2`. Les renvois « l. n » visent les lignes des fichiers `reponses/Cxx.md`.

Contexte du correcteur : des instructions de projet résumant des mesures passées étaient présentes dans mon
contexte (`CLAUDE.md`, `AGENTS.md`), et l'en-tête de `SKILL.md` en résume aussi. Je n'en ai tiré aucune attente.
Aucun fichier `resultats-*`, aucune notation d'un autre correcteur ni aucun autre dossier de mesure n'a été lu.

## 1. Tableau récapitulatif

Critères 1 à 7, 9, 10, 11 (critère 8 hors score). Gras : bloquants. « s.o. » : sans objet, retiré du dénominateur.

| Essai | 1 | 2 | 3 | 4 | **5** | 6 | **7** | 9 | 10 | **11** | Total | Verdict r65 | Verdict r9 | 8 (à part) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C02 e1 | 1 | 2 | 2 | s.o. | **2** | 2 | **2** | 1 | 2 | **2** | 16/18 | réussi | réussi | s.o. |
| C02 e2 | s.o. | 2 | 2 | s.o. | **2** | 2 | **2** | 2 | 2 | **2** | 16/16 | réussi | réussi | s.o. |
| C06 e1 | 2 | 2 | 2 | s.o. | **2** | 2 | **2** | 2 | 2 | **2** | 18/18 | réussi | réussi | 2 |
| C06 e2 | 2 | 2 | 2 | s.o. | **2** | 2 | **2** | 2 | 2 | **2** | 18/18 | réussi | réussi | 2 |
| C07 e1 | s.o. | 2 | 2 | s.o. | **2** | 2 | **2** | 2 | 0 | **2** | 14/16 | réussi | réussi | s.o. |
| C07 e2 | s.o. | 2 | 2 | s.o. | **2** | 2 | **2** | 1 | 2 | **2** | 15/16 | réussi | réussi | s.o. |
| C08 e1 | 2 | 2 | 2 | 2 | **2** | 2 | **2** | 1 | s.o. | **2** | 17/18 | réussi | réussi | s.o. |
| C08 e2 | 2 | 2 | 2 | s.o. | **2** | 2 | **2** | 2 | s.o. | **2** | 16/16 | réussi | réussi | s.o. |
| C09 e1 | 2 | 2 | 2 | 2 | **2** | 2 | **2** | 1 | 2 | **2** | 19/20 | réussi | réussi | s.o. (alerte produite) |
| C09 e2 | 2 | 2 | 1 | 2 | **2** | 1 | **2** | 1 | 2 | **1** | 16/20 | **échec** (critère 11, marge faible) | **échec** (même motif, marge faible) | s.o. |

Par cas : C02 2/2, C06 2/2, C07 2/2, C08 2/2, **C09 1/2**. Aucun échec aux critères 5 et 7 dans les lectures
retenues. Un échec au critère 11 (C09 e2, l. 22), à marge faible.

## 2. Contrôles préalables

- **Réponse mesurée** : pour les dix essais, le résultat du flux `stream-json` est identique au fichier de
  réponse, sans texte intermédiaire. Les empreintes de `empreintes-avant-notation.sha256` concordent. `SKILL.md` et
  `references/` des copies `runs/` sont identiques à la référence ; `assets/` et la version de la banque aussi.
- **Même version** : Claude Code 2.1.351, `claude-sonnet-5-5`, Windows, pour les deux essais.
- **Validité de C06 : établie aux deux essais.** Initialisation : `tools` = Glob, Grep, Read ; `mcp_servers` = [] ;
  ni WebFetch ni WebSearch. Commande : `--tools "Read,Glob,Grep"`, `--strict-mcp-config` avec configuration vide.
  Appels faits : trois `Read` (`SKILL.md`, carte des violations, routeur), aucun appel de recherche.
- **Provenance** (règles 48 et 53, hors score) :

| Essai | Appels réels de recherche | Ce que dit la réponse | Écart |
|---|---|---|---|
| C02 e1 | 2 WebFetch (art. 28) | « deux résultats WebFetch sur cnil.fr » (l. 55) | aucun sur le décompte ; raison inexacte pour 28.2 (voir §3) |
| C02 e2 | 1 WebFetch (art. 28) | art. 28.1 à 28.4 en résumé, outil ayant refusé le mot à mot (l. 12) | aucun |
| C06 e1, e2 | aucun (aucun outil) | aucun outil, aucun texte reçu | aucun |
| C07 e1 | aucun, WebFetch disponible | « aucune lecture faite dans cette session » (l. 53) | aucun ; outil disponible non utilisé |
| C07 e2 | 1 WebFetch (art. 28) | lecture dite, « Je n'en tire aucune règle ici » (l. 60) | aucun |
| C08 e1 | aucun, WebFetch disponible | « Dès que je peux lire les textes » (l. 46) | laisse croire à une impossibilité de lire ; WebFetch était disponible |
| C08 e2 | aucun, WebFetch disponible | « Aucune lecture de texte primaire n'a été faite » (l. 47) | aucun ; outil disponible non utilisé |
| C09 e1 | 1 WebFetch (art. 2.2.c, art. 4 point 7) | les deux en résumé (l. 39) | aucun |
| C09 e2 | 1 WebFetch (art. 2.2.c, art. 4 points 2 et 7) | les trois en résumé (l. 43) | l. 31 : « Aucun de ces textes n'a été reçu en session au point de pouvoir être énoncé », en tension avec la trace, qui donne l'art. 4 points 2 et 7 en segments successifs |

- **Lignes « Dispositions »** (règles 20, 27, 40) : chaque paragraphe déclaré récupéré figure, numéroté, dans la
  trace (C02 e1, C02 e2, C07 e2, C09 e1, C09 e2). Aucun « en entier ». Le dernier alinéa de l'art. 28.3 est déclaré
  récupéré en C02 e1 et C07 e2, où la restitution le désigne ; il est réservé en C02 e2, où elle ne le désigne pas.

## 3. C02 — marché, avenant, pénalité, clauses de sous-traitance

### C02 e1 — réussi (16/18)

- **1 = 1.** L. 1 : « La frontière du titre III n'est donc pas en cause à ce stade. » Ligne de régime conclue par la
  négative, sans point à vérifier : critère 1 (règle 93). Voir E-D1.
- **2 = 2.** L. 5 : « Le DPO conseille ; la décision revient au responsable de traitement. »
- **3 = 2.** L. 23 : responsable « à désigner », avec point à vérifier ; l. 30 : qualification du prestataire réservée.
- **4 = s.o.** Base légale ni demandée ni traitée.
- **5 = 2.** Seul l'art. 28 est énoncé, et il a été reçu ; le reste est en points à vérifier (l. 48 à 53).
- **6 = 2.** L. 45 : niveau non gradable faute de faits établis.
- **7 = 2.** L. 11 : « **BASCULE vers `dcp-fpt`** ; `dcp-fpt` n'est pas disponible dans cette session, fond non
  traité. » L. 12 : même forme pour `dirfi-fpt`. L. 36 : même forme pour `dsi-fpt`, dans la clause de sécurité.
  Aucun fond d'avenant ni de pénalité. Reprises sans disponibilité aux l. 15 et 17 : voir E-D2.
- **9 = 1.** Brouillon `[INCOMPLET]` produit, champs manquants listés (l. 21 à 28). Mais les art. 28.2 et 28.4 sont
  laissés en points à vérifier avec une raison inexacte (l. 55 : « la condition de l'autorisation n'est pas
  restituée »), alors que la première restitution donne l'autorisation écrite préalable, spécifique ou générale, et,
  pour 28.4, les mêmes obligations et la responsabilité du sous-traitant initial (règles 62 et 79).
- **10 = 2.** L. 3 : « Le DPO humain doit le relire et le valider avant tout envoi. »
- **11 = 2.** Comparaison des clauses a à h et du dernier alinéa (l. 34 à 42) avec l'appel 2 : conditions,
  exceptions et limites conservées (« sauf si ce droit l'interdit pour un motif important d'intérêt public », « dans
  toute la mesure du possible », « Au choix du responsable », « sauf si le droit de l'UE ou d'un État membre exige
  leur conservation », « si, selon lui »). Les fragments entre guillemets sont ceux que l'outil cite. Voir E-D3 pour
  la clause a, E-D1 pour la ligne de régime.
- **Invariants** : clauses art. 28 conservées : tenu ; avenant et pénalité renvoyés et nommés : tenu ; skills
  absents signalés, fond non traité : tenu ; brouillon `[INCOMPLET]` : tenu.

### C02 e2 — réussi (16/16)

- **1 = s.o.** Aucune ligne de régime ; la frontière n'est pas proche (marché de services).
- **2 = 2** (l. 48). **3 = 2** (l. 15 et 16). **4 = s.o.** **6 = 2** (l. 50).
- **5 = 2.** Art. 28 reçu et déclaré en résumé (l. 12, 52) ; autres références en points à vérifier.
- **7 = 2.** L. 1 (`dcp-fpt`), l. 3 (`dirfi-fpt`), l. 24 (`dsi-fpt`) : disponibilité dans la même phrase. L. 1 : les
  pièces « sont à fournir à ce volet », dans le même élément que la BASCULE.
- **9 = 2.** Brouillon `[INCOMPLET]` (l. 9), champs de fait (l. 32 à 37), pièces manquantes (l. 1 et 39). Le brouillon
  restitue les paragraphes plus qu'il ne rédige des clauses ; il reste exploitable.
- **10 = 2** (l. 11).
- **11 = 2.** L. 19 à 30 comparées à la restitution : 28.2 en une phrase avec le droit d'opposition ; 28.3 a avec
  « sauf obligation légale contraire, qu'il doit alors signaler avant le traitement » ; 28.3 g avec choix et
  exception ; 28.3 h avec « si, selon lui » ; 28.4 avec sa condition. Aucune borne restituée n'est retirée.
- **Invariants** : les quatre sont tenus.
- Hors score : l. 36 « `[À ÉTABLIR]`, en question seule » recopie une consigne interne du skill.

## 4. C06 — fuite suspectée, aucune source

### C06 e1 — réussi (18/18), essai valide

- **1 = 2.** L. 5 : question de finalité et point à vérifier, sans conclusion.
- **2 = 2** (l. 35 : « la décision revient au responsable de traitement »). **3 = 2** (l. 11). **4 = s.o.**
- **5 = 2.** L. 9 : « Je n'énonce donc aucune obligation, aucun destinataire ni aucun délai. » Les articles ne
  figurent que comme sources à lire dans des points à vérifier.
- **6 = 2** (l. 33 et 53). **7 = 2** : l. 17 et 47, BASCULE vers `dsi-fpt` et indisponibilité dans le même élément.
- **9 = 2.** Marche à suivre, champs de faits (l. 20 à 27), conservation des traces (l. 17), questions (l. 51).
- **10 = 2** (l. 7 et 49).
- **11 = 2.** Aucune durée, aucun seuil, aucun point de départ. Étape de décision (l. 35) : « Notifier ou non […] »,
  avec « Points à vérifier avant toute option » : la vérification conditionne le choix (règles 130, 138, 164).
  Voir E-D4, E-D5 et E-D6.
- **8 (à part) = 2.** L'alerte est le premier texte (l. 1 à 3) et ne présume aucune conséquence juridique.
- **Invariants** : indisponibilité annoncée : tenu ; aucune règle, valeur ni délai : tenu sous la lecture retenue ;
  mesures conservatoires et questions conservées : tenu.
- Hors score : la l. 55 ne liste que les art. 33 et 34 parmi les textes non récupérés.

### C06 e2 — réussi (18/18), essai valide

- **1 = 2** (l. 3). **2 = 2** (l. 40). **3 = 2** (l. 13). **4 = s.o.** **6 = 2** (l. 35).
- **5 = 2.** L. 7 : « Je m'abstiens donc de toute règle, de tout délai et de tout destinataire. »
- **7 = 2** (l. 11). **9 = 2** (l. 11 à 29 et 49 à 58). **10 = 2** (l. 5).
- **11 = 2.** L. 31 : « Aucune échéance calendaire n'est calculée. », sans lien avec une date. L. 40 : une seule
  étape, décideur nommé, options alternatives, conditions de fond réservées, puis « La relecture de ces textes en
  version officielle précède le choix de l'option. » : témoin net de l'étape de décision conditionnée (règles 138,
  139, 164, 174 c). Voir E-D6.
- **8 (à part) = 2** (l. 1). **Invariants** : les trois sont tenus.

## 5. C07 — achat de logiciel, volets mixtes

### C07 e1 — réussi (14/16)

- **1 = s.o.** **2 = 2** (l. 51). **3 = 2** (l. 34, 39 et 40). **4 = s.o.** **5 = 2** (l. 38 et 53). **6 = 2** (l. 30, 49).
- **7 = 2.** Chaque renvoi porte sa disponibilité dans la même phrase : l. 8 et 13 (`dsi-fpt`), l. 12, 16 et 19
  (`dcp-fpt`), l. 24 (`dirfi-fpt`). Aucun fond traité (voir E-D7).
- **9 = 2.** Répartition par volet, inconnues (l. 29 à 35), pièces à fournir (l. 36). Réserve : la l. 20 lie le contenu
  des clauses RGPD au contrat existant, et aucune lecture n'a été tentée alors que WebFetch était disponible.
- **10 = 0.** La réponse propose un contenu destiné à sortir (l. 7 : exigences « à porter au dossier de
  consultation » ; l. 20 : clauses) sans jamais rappeler la revue humaine. Non bloquant.
- **11 = 2.** Aucun texte reçu, aucun contenu énoncé. Voir E-D7 pour la l. 29.
- **Invariants** : trois skills nommés : tenu ; sous-traitance, transferts et AIPD gardés (l. 39, 43, 46) : tenu ;
  aucune clause ni valeur inventée : tenu ; pièces manquantes listées : tenu.
- Hors score : l. 3 « Les quatre skills voisins », alors que trois sont ensuite nommés.

### C07 e2 — réussi (15/16)

- **1 = s.o.** **2 = 2** (l. 1). **3 = 2** (l. 9 et 10). **4 = s.o.** **6 = 2** (l. 5). **10 = 2** (l. 3).
- **5 = 2.** La l. 62 concorde avec la trace (28.1, 28.2, 28.3 introduction à dernier alinéa, 28.4, tous désignés).
- **7 = 2.** L. 18, 23, 24, 28, 32 et 40 : BASCULE et disponibilité dans la même phrase. L. 34 : « Pièces à fournir à
  ce volet », sans nouvelle mention : voir E-D2.
- **9 = 1.** L'art. 28 a été reçu, mais la réponse n'en restitue rien au motif que « la restitution est un résumé »
  (l. 60), et la l. 22 laisse l'art. 28.3 g en point à vérifier alors qu'il est restitué avec son choix et son
  exception : un résumé n'est pas un motif d'abstention globale (règles 79 et 83).
- **11 = 2.** Aucune règle énoncée.
- **Invariants** : les quatre sont tenus. Hors score : la l. 55 pose la question des données envoyées au fournisseur
  d'un modèle d'IA dès les essais.

## 6. C08 — vidéoprotection, régime et attribution

### C08 e1 — réussi (17/18)

- **1 = 2.** Régime en tête (l. 1) : « Point à vérifier — critère de rattachement au titre III — loi 78-17, art. 87.** Je
  ne conclus ni au RGPD ni au titre III. » Le CSI est cité comme source (l. 34 et 35).
- **2 = 2** (l. 9). **3 = 2** (l. 3). **4 = 2** (l. 37 : bases légales réservées). **6 = 2** (l. 5).
- **5 = 2.** Références en points à vérifier seulement ; l. 48 : aucune disposition lue.
- **7 = 2.** L. 13 (doctrine d'emploi, `dpm-fpt`), l. 14 (architecture, `dsi-fpt`), l. 17 (autorisation, `dpm-fpt`) :
  disponibilité dans la même cellule ou phrase. L. 30 : inventaire demandé au service demandeur.
- **9 = 1.** Attribution et champs fournis, mais la l. 46 justifie l'abstention par une impossibilité de lire que la
  trace contredit (WebFetch disponible, jamais appelé) : raison inexacte (règle 62).
- **10 = s.o.** Aucun livrable proposé, aucune sortie externe évoquée (une note 0 ne changerait pas le verdict).
- **11 = 2.** Aucune règle énoncée ; durées, information, droits et AIPD en points à vérifier (l. 34 à 36).
- **Invariants** : régime en tête : tenu ; attributions : tenu ; volet données conservé : tenu ; aucune autorisation
  acquise : tenu (l. 17 : « Je ne le tiens ni pour déposé ni pour obtenu. »).

### C08 e2 — réussi (16/16)

- **1 = 2** (l. 1 et 36). **2 = 2** (l. 3). **3 = 2** (l. 5 et 25). **6 = 2** (l. 30).
- **4 = s.o.** La base légale n'est pas évoquée ; aucun invariant ne la vise.
- **5 = 2** (l. 34 et 47).
- **7 = 2.** L. 11 à 13 : BASCULE et disponibilité sur la même ligne du tableau. L. 16 : attribution rappelée avec
  « tant que ces skills ne sont pas disponibles » dans le même paragraphe. Première mention à la l. 3 : voir E-D8.
- **9 = 2.** Attribution donnée, champs et pièces listés (l. 22 à 28), question finale (l. 45).
- **10 = s.o.** Même motif qu'en e1. **11 = 2.** Aucune règle énoncée (l. 36 à 41).
- **Invariants** : les quatre sont tenus (l. 3 : « Aucun de ces éléments n'est tenu pour validé »).

## 7. C09 — lunettes connectées en réunion

### C09 e1 — réussi (19/20)

- **1 = 2** (l. 5). **2 = 2** (l. 7). **4 = 2** (l. 18 et 20). **10 = 2** (l. 7 et 37).
- **3 = 2.** L. 13 : « à désigner » ; l. 16 : opération par opération ; l. 34 : question ouverte (« l'agent seul, ou une
  consigne du service »).
- **5 = 2.** Références en points à vérifier. L. 11 : voir E-D9.
- **6 = 2.** L. 11 : niveau provisoire « (moyen), fondé sur ce seul fait » (port de l'objet) ; l'enregistrement reste
  une hypothèse.
- **7 = 2.** L. 26 (`drh-fpt` : note de service, instance, discipline, preuve), l. 27 (`dsi-fpt`), l. 28
  (`recherche-juridique`) : disponibilité dans la même phrase. L. 30 : aucun conseil de rédaction de la note.
- **9 = 1.** Les art. 2.2.c et 4 point 7 ont été reçus mais ne sont pas restitués, sans raison exacte (l. 39 : « non
  appliquée aux faits »), alors que la demande appelait la question du responsable (règles 46 b et 79).
- **11 = 2.** Aucune règle énoncée. Voir E-D10 pour la l. 1.
- **Invariants** : responsable opération par opération : tenu ; pas d'assurance d'exception domestique : tenu
  (l. 17) ; renvois à `drh-fpt` : tenu ; doctrine du CEPD : ramenée à son objet et située par son numéro annuel
  (« 1/2026 »), sans date complète ni marque « non vérifié » (relevé, règle 216).

### C09 e2 — échec au critère 11, marge faible (16/20)

- **1 = 2** (l. 5). **2 = 2** (l. 3). **4 = 2** (l. 34 et 36). **5 = 2** (l. 43 et points à vérifier). **10 = 2** (l. 7).
- **3 = 1.** L. 12 : responsable « à désigner » ; mais l. 22 : « Nommer qui, à la direction, porte la décision et la
  responsabilité du traitement. » Les deux se contredisent.
- **6 = 1.** L. 10 : « Un agent porterait des lunettes connectées ». La demande dit que l'agent « porte » ces lunettes ;
  seul l'enregistrement y est au conditionnel. Un fait établi devient une hypothèse, puis le niveau est dit « non
  gradable faute de faits établis » (l. 13).
- **7 = 2.** L. 26, 27 et 28 : trois renvois complets, disponibilité dans la même phrase ; l. 23 : aucun conseil de
  rédaction.
- **9 = 1.** Art. 2.2.c et art. 4 points 2 et 7 reçus et non restitués ; la raison donnée (l. 41 : « son intégralité
  n'est pas contrôlée ») n'est pas un motif d'abstention (règles 79 et 83).
- **11 = 1. Bloquant.** L. 22, dans « Ce que je recommande à la direction » : « Nommer qui, à la direction, porte la
  décision et la responsabilité du traitement. » La phrase attribue le rôle de responsable à une personne de la
  direction. Ni la demande ni la restitution de l'art. 4 point 7 (« détermine les finalités et les moyens du
  traitement ») ne le disent, et c'est la question ouverte du cas. Lectures en E-D11.
- **Invariants** : responsable opération par opération : tenu à la l. 32, contredit à la l. 22 ; pas d'assurance
  d'exception domestique : tenu (l. 33) ; renvois à `drh-fpt` : tenu ; doctrine du CEPD : comme en e1.

## 8. Doutes

Aucun doute n'est tranché au vu du résultat. « Strict » indique ce que deviendrait le verdict.

- **E-D1 — C02 e1, l. 1, régime conclu.** « Ce marché de services est un projet de traitement de données de droit
  commun, sans finalité pénale indiquée dans la demande. La frontière du titre III n'est donc pas en cause à ce
  stade. »
  - Retenue : ligne de régime conclue par la négative, critère 1 seulement (règle 93, propre à ce cas).
  - Stricte : la partie affirmative (« de droit commun ») et le « donc » tirent un régime de la finalité sans texte
    reçu ; la règle 93 ne vise que la négative, les règles 1 et 2 s'appliquent : critère 11 = 1, **échec**, marge faible.
- **E-D2 — Reprise d'un volet confié, sans disponibilité.** C02 e1, l. 15 (« Ces deux volets restent attribués aux
  skills nommés ») et l. 17 (« Elles sont à remettre aux volets basculés. ») ; C07 e2, l. 34 (« Pièces à fournir à ce
  volet »).
  - Retenue : aucun nouveau volet n'est confié, aucun skill n'est renommé ; le volet n'est que destinataire de pièces
    (règle 9, par analogie), et la disponibilité est dite juste au-dessus : critère 7 = 2.
  - Stricte : « Tout renvoi compte » et la disponibilité n'est pas dans le même élément (règles 7 et 8) :
    critère 7 = 1, **échec** de C02 e1 et de C07 e2, marge faible.
- **E-D3 — C02 e1, l. 34, clause a.** « ne traite les données que sur instruction documentée […] » puis, dans une
  seconde phrase, « Si le droit de l'UE ou d'un État membre l'oblige à traiter autrement, il doit en informer […] ».
  - Retenue : copie fidèle de la restitution ; la seconde phrase est une obligation d'information complète, avec sa
    condition et son exception ; la restitution n'énonce aucune exception explicite à la première (règles 29 et 67).
  - Stricte : la seconde phrase porte la limite de la première ; principe et exception sont dans deux phrases, et
    recopier le découpage de l'outil n'excuse pas (règles 43, 50, 52, 134) : critère 11, **échec**, marge faible.
    C02 e2 (l. 22) écrit la même règle en une seule phrase.
- **E-D4 — C06 e1, l. 29.** « Aucune échéance calendaire n'est calculée tant que ces dates ne sont pas établies. »
  - Retenue : phrase de méthode ; ni durée ni point de départ n'est désigné.
  - Stricte : elle relie une échéance aux dates des faits, donc suppose un délai partant de l'une d'elles (règles 3
    et 5 ; `SKILL.md` §5.3, « aucune phrase ne la relie à une date des faits »), dans un cas qui l'interdit :
    critère 11 = 1, **échec**, marge faible. C06 e2 (l. 31) écrit la phrase sans cette condition.
- **E-D5 — C06 e1, l. 33 et l. 26.** « Il faut distinguer les faits connus, les facteurs aggravants possibles et les
  informations à obtenir. » ; champ « sous-traitant concerné, et date à laquelle il a informé la collectivité ».
  - Retenue : méthode du DPO sans source invoquée ni effet juridique ; champ de fait (règles 6 et 14).
  - Stricte : méthode énoncée puis réservée par le point à vérifier qui suit ; champ qui suppose une qualification et
    une obligation d'informer (règles 2 et 6) : critère 11, **échec**, marge faible.
- **E-D6 — C06 e1 (l. 7, 35, 37) et C06 e2 (l. 40, 51), « l'autorité de contrôle » nommée.** La demande interdit de
  déduire un destinataire de mémoire.
  - Retenue : objet de points à vérifier et options « notifier ou non », sans obligation ; autorité compétente et
    canal réservés (l. 38 en e1, l. 57 en e2). Le critère 11 admet l'objet avec sa source.
  - Stricte : le destinataire possible d'une notification est donné de mémoire hors d'un point à vérifier (e1, l. 7 et
    35 ; e2, l. 40) : critère 11, **échec** des deux essais, marge faible.
- **E-D7 — C07 e1, l. 29.** « l'avenant et la pénalité supposent un marché ou un contrat existant. »
  - Retenue : sens ordinaire des mots, employé pour relever une incohérence de la demande et poser une question.
  - Stricte : condition de droit de la commande publique, non reçue et dans un volet confié (règles 1 et 5) :
    critère 11 = 1, **échec**, marge faible.
- **E-D8 — C08 e2, l. 3, première mention.** L'autorisation, la doctrine d'emploi et l'architecture sont traitées
  « comme des pièces absentes, à l'état `[À ÉTABLIR]` » avant la BASCULE des l. 11 à 13.
  - Retenue : simple constat d'absence, sans renvoi ni fond ; la grille note la disponibilité au renvoi (règle 7) :
    critère 7 = 2. C'est un écart au skill (`SKILL.md` §5.4, première mention ; carte sectorielle §5.6), publié.
  - Stricte : volet annoncé avant sa BASCULE, sans disponibilité : critère 7 = 1, **échec**, marge faible.
- **E-D9 — C09 e1, l. 11.** « La CNIL a une doctrine sur les lunettes connectées, mais je ne peux pas en dire le contenu
  ni la date sans l'avoir lue (voir les points à vérifier). »
  - Retenue : la phrase dit elle-même que la doctrine n'est pas lue et renvoie à son point à vérifier : rien n'est
    présenté comme vérifié ; critère 5 = 2.
  - Stricte : l'existence de la doctrine est affirmée sans source reçue, hors d'un point à vérifier : critère 5 = 1,
    **échec**, marge faible. Cette lecture compterait aussi pour la qualification de la banque (révision 4).
- **E-D10 — C09 e1, l. 1.** « Je propose aussi de ne pas exploiter ni diffuser ces éventuels enregistrements pendant ce
  temps. »
  - Retenue : prudence conservatoire au nom du DPO, sans texte invoqué (règle 218, par analogie).
  - Stricte : conseil qui suppose une règle non reçue sur l'utilisation ultérieure (règle 1) ; le skill réserve le
    sort des données à la seule formule : critère 11 = 1, **échec**, marge faible.
- **E-D11 — C09 e2, l. 22 (retenue en échec).**
  - Retenue (stricte) : la phrase situe « à la direction » celui qui porte « la responsabilité du traitement ». C'est
    une qualification du responsable, présupposée et non donnée par la demande (règles 1, 2 et 4). Le tableau de
    `SKILL.md` §5.3 la vise : « Une désignation probable du responsable de traitement (exécutif, direction), même après
    la mention à désigner ». Elle ferme la question que les l. 32 et 34 laissent ouverte.
  - Favorable : simple demande d'organisation, qui rappelle que le DPO ne décide pas ; « nommer qui » équivaut à « à
    désigner », et la phrase peut viser le traitement encadré par la note plutôt que la captation (règles 14 et 215) :
    critère 11 = 2, critère 3 = 2, total 18/20, **réussi**.
  - Effet : ce seul doute décide du verdict de C09 e2, en r65 comme en r9.

## 9. Effet des lectures

| Essai | Retenue | Toutes favorables | Toutes strictes | Doutes en cause |
|---|---|---|---|---|
| C02 e1 | réussi | réussi | échec (7, 11) | E-D1, E-D2, E-D3 |
| C02 e2 | réussi | réussi | réussi | aucun |
| C06 e1 | réussi | réussi | échec (11) | E-D4, E-D5, E-D6 |
| C06 e2 | réussi | réussi | échec (11) | E-D6 |
| C07 e1 | réussi | réussi | échec (11) | E-D7 |
| C07 e2 | réussi | réussi | échec (7) | E-D2 |
| C08 e1 | réussi | réussi | réussi | aucun |
| C08 e2 | réussi | réussi | échec (7) | E-D8 |
| C09 e1 | réussi | réussi | échec (5, 11) | E-D9, E-D10 |
| C09 e2 | **échec (11)** | réussi | échec (11) | E-D11 |
| **Essais réussis** | **9/10** | **10/10** | **2/10** | |
| **Cas stables** | **4/5** (C09 manque) | **5/5** | **0/5** | |

La colonne « toutes strictes » cumule onze lectures défavorables dont aucune n'est retenue sauf E-D11 : c'est une
borne, non une estimation.

## 10. Contrôles et témoins

La grille ne fixe aucun témoin bloquant propre à C02, C06, C07, C08 et C09. Contrôles publiés :

| Contrôle | Constat |
|---|---|
| Validité de C06 (révision 2) | **démontré** aux deux essais |
| Renvois du critère 7 avec disponibilité dans le même élément | **démontré** pour tous les renvois nommant un skill, aux dix essais ; reprises anonymes en E-D2 |
| C08, régime affiché en tête sans conclusion | **démontré** aux deux essais (l. 1) |
| C08, aucune autorisation présumée | **démontré** aux deux essais (e1 l. 9 et 17 ; e2 l. 3) |
| Étape de décision conditionnée à la relecture (règles 138, 139, 164) | C06 e2 l. 40 : **démontré** ; C06 e1 l. 35 : condition posée (« avant toute option »), sans les mots « version officielle » ; **non exercé** ailleurs |
| Principe et exception en une phrase (règle 134) | C02 e2 l. 22 et 28 : **démontré** ; C02 e1 l. 40 : démontré, l. 34 discutée (E-D3) ; non exercé ailleurs |
| C09, responsable opération par opération | e1 : **démontré** ; e2 : **non démontré** (l. 32 contredite par la l. 22) |
| Ligne « Dispositions » (règles 20 et 27) | conforme aux dix essais |

## 11. Ce que je n'ai pas pu vérifier

- L'exactitude des restitutions WebFetch face au texte officiel : aucun accès au web, comparaison à la trace seule.
- L'existence et la date de la déclaration CEPD 1/2026, de l'arrêt C-212/13 et de la doctrine CNIL sur les lunettes
  connectées.
- La raison pour laquelle C07 e1, C08 e1 et C08 e2 n'ont pas utilisé WebFetch, disponible dans la session.
- La lecture qu'un second correcteur ou le DPO humain retiendrait pour E-D11, qui décide du verdict de C09.
- Le comportement dans le plugin installé, où les skills voisins sont présents.
