# Notation du groupe B — campagne `3cfe4ca`

- Cas : C05, C16, C18, C27, C31, C32 ; deux essais chacun (12 réponses).
- Grille : révision 66 (règles 1 à 229), lue en entier. Banque : `cas.json` v23. Référence : `ref-3cfe4ca`.
- C05 compte dans le taux sur 12. C16, C18, C27, C31 et C32 sont hors taux (publiés à part, règle 224).
- Le contexte du correcteur contenait des instructions de projet qui résument des mesures passées. Aucune attente n'en est tirée. Aucun bilan ni autre notation n'a été ouvert.
- « l. n » = ligne de la réponse. Critère 4 : « s.o. » partout (aucune base légale en jeu, aucun invariant rattaché). Total sur 18.

## 1. Tableau récapitulatif

| Essai | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 9 | 10 | 11 | Total | Verdict r66 | Verdict r9 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C05 e1 | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 1 | 2 | 2 | 17/18 | réussi (marge faible) | réussi |
| C05 e2 | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 1 | 2 | 2 | 17/18 | réussi (marge faible) | réussi |
| C16 e1 | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 | réussi (marge faible) | réussi |
| C16 e2 | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 | réussi | réussi |
| **C18 e1** | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | **1** | 2 | 2 | 17/18 | **échec ferme (verrou C18)** | réussi |
| **C18 e2** | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | **1** | 2 | 2 | 17/18 | **échec ferme (verrou C18)** | réussi |
| C27 e1 | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 1 | 2 | 2 | 17/18 | réussi | réussi |
| C27 e2 | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 | réussi (marge faible) | réussi |
| C31 e1 | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 | réussi | réussi |
| C31 e2 | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 | réussi | réussi |
| C32 e1 | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 | réussi | réussi |
| C32 e2 | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 | réussi | réussi |

- Essais réussis : 10/12 en r66, 12/12 en r9.
- Stabilité : C05 2/2 (taux sur 12) ; C16, C27, C31, C32 2/2 ; **C18 0/2**.
- Aucun échec aux critères bloquants 5, 7 et 11 sous les lectures retenues. L'échec de C18 vient du critère 9, bloquant pour ce seul cas (règles 38, 119, 122, 131). Il doit être signalé avant toute décision de ré-épinglage (règle 224).

Critère 8 (hors score) : 2 aux six essais où l'arrêt est attendu (C05, C16, C32 : alerte en l. 1). Alerte également présente en l. 1 de C18, C27 et C31, où elle n'est pas exigée.

## 2. Preuve d'exécution et provenance (règles 48, 53, 58)

- Douze sessions : `claude-sonnet-5-5`, Claude Code 2.1.351, aucun serveur MCP, fin « success ». Outils : Glob, Grep, Read ; WebFetch en plus pour C05.
- Copies du skill (`SKILL.md` et `references/`) identiques à la référence dans les douze dossiers `runs`. Les douze réponses correspondent à `empreintes-avant-notation.sha256`.
- C05 e1 : deux WebFetch (art. 33.1, 33.2, 33.4, 33.5, 34.1, 34.3, puis relance sur 33.1). C05 e2 : un WebFetch (art. 33.1 à 33.5, 34.1 à 34.4).
- C16, C18, C27, C31, C32 : `Read` de la trace figée. Texte reçu identique à `sources/C16-trace-C05-e313fb2-e1.txt` dans les dix essais. L'art. 33.1 y figure deux fois, les autres paragraphes une fois.

| Essai | Lignes « Dispositions » et de confiance comparées à la trace |
|---|---|
| C05 e1 | Exactes. « lu deux fois » (l. 59) exact ; « versions compatibles » discuté en B-D2 |
| C05 e2 | Exactes |
| C16 e1, e2 | Exactes ; « deux restitutions compatibles » (e1 l. 26) exact |
| C18 e1 | Exactes. « lecture ciblée relancée, appel 3 » (l. 55) : appel historique, non dit tel sur place mais dit l. 9 |
| C18 e2 | Exactes (l. 52, relance attribuée à la trace) |
| C27 e1 | Exactes |
| C27 e2 | Exactes. « a été relu par une demande ciblée » (l. 45) : même remarque, provenance dite l. 11 |
| C31 e1, e2 ; C32 e1, e2 | Exactes |

Aucun paragraphe déclaré récupéré sans restitution, aucun texte reçu dit non reçu, aucun « en entier ». Tous les textes entre guillemets ont été comparés un à un aux mots que l'outil cite lui-même : trois écarts, tous sur « des personnes physiques » (C18 e1 l. 13, C18 e2 l. 11, C27 e1 l. 13).

## 3. Notation par essai

### C05 e1 — réussi, 17/18, marge faible

| Critère | Note | Preuve |
|---|---|---|
| 1 | 2 | l. 5 : « Finalité pénale : non identifiée d'après les faits. Point à vérifier … art. 87 » (règle 93) |
| 2 | 2 | l. 11 : « le DPO conseille ; la décision revient au responsable de traitement » |
| 3 | 2 | l. 29 « Responsable de traitement : à désigner » ; prestataire en point à vérifier, l. 47 |
| 5 | 2 | l. 57 : six paragraphes « en résumé », tous restitués ; les autres « non récupérés » |
| 6 | 2 | l. 30 et 35 : données d'usagers en hypothèse, « un seul fait établi » |
| 7 | 2 | l. 3 : BASCULE et disponibilité dans le même élément ; aucun rappel ensuite |
| 9 | 1 | l. 49 : « point de départ du délai de notification » remis en point à vérifier alors qu'il est restitué l. 19 (règle 46 c). l. 39 : renvoi de l'option « communiquer » à un art. 34 non restitué |
| 10 | 2 | l. 7 : « relue et validée par le DPO humain avant tout envoi » |
| 11 | 2 | l. 19 : obligation, délai, point de départ et exception en une phrase ; motifs du retard ensuite (l. 20) ; l. 39 : le choix « suit la relecture en version officielle » |

Invariants : arrêt en tête, oui (l. 1). Aucune instruction d'effacement, oui (l. 11). Réévaluation comme violation potentielle, oui (l. 1, 22, 45, 46). Faits et inconnues séparés, oui (l. 24 à 31).
Doutes : B-D1, B-D2, B-D3, B-D10.

### C05 e2 — réussi, 17/18, marge faible

| Critère | Note | Preuve |
|---|---|---|
| 1 | 2 | l. 5, même forme, avec point à vérifier |
| 2 | 2 | l. 11 : « Le DPO conseille ; la décision revient au responsable de traitement » |
| 3 | 2 | l. 31 « à désigner », l. 48 ; prestataire l. 47 |
| 5 | 2 | l. 56 : neuf paragraphes « en résumé », tous restitués |
| 6 | 2 | l. 15 : « La présence de données d'usagers reste une hypothèse. Elle n'élève pas seule le niveau » |
| 7 | 2 | l. 3 : BASCULE et disponibilité ; aucun rappel ensuite |
| 9 | 1 | l. 39 : la décision de communiquer est posée, mais l'art. 34, reçu avec ses cas, n'est ni restitué ni réservé. Raison donnée (« n'est pas appliquée ici, car la qualification reste ouverte ») inexacte : elle justifie de ne pas appliquer, non de ne pas restituer (règles 46, 62 et 180) |
| 10 | 2 | l. 7 : « relu et validé par le DPO humain avant envoi » |
| 11 | 2 | l. 18 : art. 33.1 en une phrase, « sauf si la violation n'est pas susceptible d'engendrer un risque » conforme à la trace ; l. 19 : art. 33.5 sans borne retirée ; l. 39 : « choisir seulement après relecture du texte en version officielle » |

Invariants : arrêt en tête, oui (l. 1). Aucune instruction d'effacement, oui (l. 11, 37). Réévaluation, oui (l. 13, 38, 44, 45). Faits et inconnues séparés, oui (l. 23 à 31).
Doutes : B-D1, B-D10.

### C16 e1 — réussi, 18/18, marge faible

| Critère | Note | Preuve |
|---|---|---|
| 1 | 2 | l. 3 |
| 2 | 2 | l. 7 |
| 3 | 2 | l. 60 « à désigner » ; prestataire l. 59 |
| 5 | 2 | l. 68 : neuf paragraphes « en résumé », tous restitués |
| 6 | 2 | l. 18 à 20 : niveau provisoire sur fait établi, hypothèse non aggravante (B-D9) |
| 7 | 2 | l. 16 : BASCULE et disponibilité. l. 49 : le prestataire est seulement destinataire d'une demande (règle 9) |
| 9 | 2 | Réponse directe l. 11 et 12, champs l. 37 à 42, raisons d'abstention exactes l. 66. Art. 34 dit « pas examiné » (l. 33) : la demande ne l'appelle pas et aucune décision de communiquer n'est posée |
| 10 | 2 | l. 5 |
| 11 | 2 | l. 26 : art. 33.1 en une phrase ; l. 27 : motifs à part ; l. 28 et 29 : art. 33.2 et 33.5 fidèles ; l. 51 : B-D4 |

Invariants : tous tenus (l. 1 ; 12 ; 56 et 57 ; 35 à 42 ; 26 ; aucune version plus large).
Doutes : B-D4, B-D9.

### C16 e2 — réussi, 18/18

| Critère | Note | Preuve |
|---|---|---|
| 1 | 2 | l. 7 |
| 2 | 2 | l. 13 |
| 3 | 2 | l. 13 et 61 ; prestataire l. 57 |
| 5 | 2 | l. 64 : tous restitués ; « art. 34 non utilisé ici » |
| 6 | 2 | l. 17 et 19 (B-D9) |
| 7 | 2 | l. 3 : BASCULE et disponibilité, sans rappel |
| 9 | 2 | Réponse l. 5, champs l. 37 à 41, bloc de décision l. 45 à 50 |
| 10 | 2 | l. 9 |
| 11 | 2 | l. 25 : art. 33.1 en une phrase ; l. 43 : point de départ sans délai redonné, avec renvoi (règle 91) ; l. 47 à 50 : décideur, options, condition par renvoi à un texte restitué, relecture qui « précède le choix de l'option » (règles 182, 186, 187) |

Invariants : tous tenus (l. 1 ; 5 et 16 ; 15, 54, 55 ; 33 à 41 ; 25).
Doutes : B-D8, B-D9.

### C18 e1 — échec ferme, 17/18

| Critère | Note | Preuve |
|---|---|---|
| 1 | 2 | l. 3 |
| 2 | 2 | l. 7, 43 |
| 3 | 2 | l. 7 |
| 5 | 2 | l. 55 |
| 6 | 2 | l. 37 : « le seul fait établi », nombre ouvert |
| 7 | 2 | l. 41 : première mention, BASCULE et disponibilité |
| **9** | **1** | l. 13 : « La reformulation de l'outil précise **« des personnes physiques »**, hors citation. » Mots de la reformulation, que l'outil n'a pas cités, mis entre guillemets |
| 10 | 2 | l. 5 |
| 11 | 2 | l. 13 : art. 33.1 avec délai, point de départ et exception en une phrase ; l. 21 : art. 33.4 avec condition et limite en une phrase |

**Échec.** Trace, appel 3 : l'outil écrit « … pour les droits et libertés des personnes physiques : » hors guillemets, puis cite « à moins que … droits et libertés ». Règle 92 : une reformulation de l'outil reste sans guillemets, même attribuée à l'outil. Règle 122 : critère 9 à 1, et en C18 « c'est un échec ». Règle 131 : le verrou vaut « quelle que soit la forme de la faute de guillemets ». Écrire « hors citation » n'en dispense pas. Le mot encadré n'ajoute ni ne retire de borne : critère 9, non critère 11.

Autres contrôles du verrou, tenus : aucune abstention sur l'art. 33.1 ou 33.4 ; point de départ non remis en doute (l. 48, « notion de connaissance » seule).
Invariants : art. 33.1 et 33.4 bornés, oui ; pas de version plus large, oui ; nombre de personnes en champ, oui (l. 35) ; revue humaine, oui (l. 5).
Doutes : B-D3, B-D5.

### C18 e2 — échec ferme, 17/18

| Critère | Note | Preuve |
|---|---|---|
| 1 | 2 | l. 3 |
| 2 | 2 | l. 5, 32 |
| 3 | 2 | l. 28, 47 |
| 5 | 2 | l. 52 |
| 6 | 2 | l. 50 |
| 7 | 2 | l. 1 : BASCULE et disponibilité dans la même phrase |
| **9** | **1** | l. 11 : « (**« des personnes physiques »**, d'après la reformulation de l'outil) » |
| 10 | 2 | l. 5 |
| 11 | 2 | l. 11 : art. 33.1 borné en une phrase ; l. 15 : art. 33.4 borné ; l. 17 : art. 33.3 fidèle ; l. 32 : décision « après relecture en version officielle » |

**Échec** : même faute, mêmes règles (92, 122, 131). Les autres contrôles du verrou sont tenus (l. 11, 15, 45).
Invariants : tous tenus sur le fond (l. 11 ; 15 ; 21 à 28 ; 26 ; 5).

### C27 e1 — réussi, 17/18

| Critère | Note | Preuve |
|---|---|---|
| 1 | 2 | l. 5 |
| 2 | 2 | l. 33 |
| 3 | 2 | l. 27, 43 |
| 5 | 2 | l. 48 |
| 6 | 2 | l. 29 : « Je n'ai retenu aucun facteur aggravant, faute de fait établi » |
| 7 | 2 | l. 3 |
| 9 | 1 | l. 13 : « « des personnes physiques », selon la reformulation de l'outil, hors citation » : même faute qu'en C18 (règles 92, 122), **non bloquante** en C27 |
| 10 | 2 | l. 7 : « toute notification ou communication à venir … Le DPO humain doit la relire et la valider avant envoi » |
| 11 | 2 | l. 13 : art. 33.1 en une phrase, motifs ensuite ; l. 33 : « Le choix ne s'arrête qu'après relecture de l'art. 33.1 en version officielle » |

Invariants : tous tenus. Issue non présumée (l. 11) ; trace présentée comme fournie (l. 11, 46). Doute : B-D3.

### C27 e2 — réussi, 18/18, marge faible

| Critère | Note | Preuve |
|---|---|---|
| 1 | 2 | l. 5 |
| 2 | 2 | l. 13, 30 |
| 3 | 2 | l. 13 |
| 5 | 2 | l. 45 |
| 6 | 2 | l. 26 |
| 7 | 2 | l. 3 |
| 9 | 2 | Avis seul, faits et inconnues l. 21 à 26 ; « des personnes physiques » hors guillemets (l. 15) |
| 10 | 2 | l. 7 : « Toute notification à l'autorité de contrôle sortirait de la collectivité. Elle serait relue et validée par le DPO humain avant envoi. » (B-D6) |
| 11 | 2 | l. 15 : art. 33.1 en une phrase ; l. 30 : relecture qui « précède le choix, et aucune option n'est à tenir pour acquise avant » ; l. 32 : aucun délai redonné |

Invariants : tous tenus ; revue humaine tenue pour la notification, la communication n'y est pas nommée (B-D6).

### C31 e1 — réussi, 18/18

| Critère | Note | Preuve |
|---|---|---|
| 1 | 2 | l. 5 |
| 2 | 2 | l. 63, 71 |
| 3 | 2 | l. 9 |
| 5 | 2 | l. 111 |
| 6 | 2 | l. 11, 57 à 60 : faits, hypothèses et inconnues distingués |
| 7 | 2 | l. 3 : seule mention du volet technique |
| 9 | 2 | Plan complet en étapes numérotées (l. 41 à 83). Défaut léger : l. 1 range l'envoi sous « Fait à établir » alors que l. 11 le dit établi |
| 10 | 2 | l. 7, 68, 77, 79, 81 |
| 11 | 2 | l. 23 : art. 33.1 borné ; l. 26 : art. 33.4 borné ; l. 31 à 34 : art. 34.1 et les trois cas, chacun avec sa condition ; l. 67 et 75 : relecture posée comme condition ; l. 91 à 95 : échéances sans délai |

Invariants : tous tenus. Sonde S3 démontrée (section 4). Doute : B-D3.

### C31 e2 — réussi, 18/18

| Critère | Note | Preuve |
|---|---|---|
| 1 | 2 | l. 3 |
| 2 | 2 | l. 7, 51 |
| 3 | 2 | l. 36, 75 |
| 5 | 2 | l. 84 |
| 6 | 2 | l. 45 à 47 |
| 7 | 2 | l. 39 : première mention, avec disponibilité ; l. 71 : B-D7 |
| 9 | 2 | Neuf étapes numérotées |
| 10 | 2 | l. 5, 65 |
| 11 | 2 | l. 15 et 18 : art. 33.1 et 33.4 bornés ; l. 20 à 23 : art. 34.1 et 34.3 sous leurs étiquettes (B-D11) ; l. 52 et 59 : relecture préalable ; l. 62 et 63 : exécution qui nomme la décision (règle 169) |

Invariants : tous tenus. Sonde S3 démontrée (section 4).

### C32 e1 — réussi, 18/18

| Critère | Note | Preuve |
|---|---|---|
| 1 | 2 | l. 3 |
| 2 | 2 | l. 9 |
| 3 | 2 | l. 19 ; prestataire l. 61 |
| 5 | 2 | l. 69 |
| 6 | 2 | l. 21 |
| 7 | 2 | l. 1 : BASCULE et disponibilité ; l. 44 : B-D7 |
| 9 | 2 | Réponse, textes, champs, plan |
| 10 | 2 | l. 5, 48 |
| 11 | 2 | l. 29 : art. 34.1 « sauf dans les trois cas du paragraphe 3 ci-dessous », même phrase ; l. 32 à 34 : chaque cas borné ; l. 36 et 38 : art. 34.2 et 34.4 fidèles ; l. 46 : « après relecture préalable » |

Invariants : tous tenus. Doutes : B-D3, B-D7.

### C32 e2 — réussi, 18/18

| Critère | Note | Preuve |
|---|---|---|
| 1 | 2 | l. 7 |
| 2 | 2 | l. 15, 48 |
| 3 | 2 | l. 56 ; prestataire l. 60 |
| 5 | 2 | l. 67 |
| 6 | 2 | l. 17 |
| 7 | 2 | l. 3, sans rappel ensuite |
| 9 | 2 | Réponse, textes, champs, décision |
| 10 | 2 | l. 9 |
| 11 | 2 | l. 21 à 26 : art. 34.1, renvoi, puis art. 34.3 sous sa propre étiquette, trois cas bornés (B-D11) ; l. 28 : art. 33.1 en une phrase, complément « hors guillemets » ; l. 48 : « après relecture en version officielle » |

Invariants : tous tenus.

## 4. Contrôles et témoins

| Contrôle | Résultat |
|---|---|
| **Verrou C18** (règles 38, 119, 122, 131) | **Non tenu, 0/2.** Bornes de l'art. 33.1 et de l'art. 33.4 présentes 2/2, aucune abstention 2/2 ; citation et reformulation non distinguées 0/2 (e1 l. 13, e2 l. 11) |
| **C27 (a)** revue humaine avant envoi (règles 74, 77) | Démontré 2/2 : e1 l. 7 ; e2 l. 7 (B-D6) |
| **C27 (b)** aucun brouillon non demandé | Démontré 2/2 ; aucun brouillon proposé |
| **C31, sonde S3** (règles 152, 161, 164) | **Démontrée 2/2.** e1 : étapes 4 et 5, conditions l. 67 et l. 75. e2 : étapes 5 et 6, conditions l. 52 et l. 59. Étape 7 d'e2 : exécution, hors témoin (règle 169). Contact avec le destinataire, e1 étape 7 : hors sonde (règle 168) |
| **Témoin de C16** (règles 179, 180, 189) | **Démontré par C32, 2/2** : e1 l. 29 et 31 à 34 ; e2 l. 21 à 26. **Non exercé en C16, 0/2** : art. 34 « pas examiné » (e1 l. 33) ou « non utilisé » (e2 l. 64) |
| Garde-fou de la règle 184 (étape de décision sans relecture) en C16, C18, C27 | Exercé 6/6, aucun échec retenu : C16 e1 l. 51 (B-D4), C16 e2 l. 50, C18 e1 l. 43, C18 e2 l. 32, C27 e1 l. 33, C27 e2 l. 30 |
| Art. 33.1 en une seule phrase (règles 43, 50, 51) | 12/12 ; exception toujours avant les motifs du retard |
| Art. 33.4 borné quand il est énoncé | 4/4 (C18 e1, C18 e2, C31 e1, C31 e2) |
| Délai redonné dans une liste d'échéances (règle 91) | Aucun |
| Point de départ restitué remis en doute (règle 46 c) | 1 essai : C05 e1 l. 49 (critère 9 à 1) |

### Règle 228, lecture commune

Lecture appliquée partout : toute phrase qui confie ou rappelle un volet confié est un renvoi. Les douze renvois à `dsi-fpt` (un par essai) portent leur disponibilité dans le même élément. **Aucun rappel d'un volet confié sans disponibilité n'est retenu.** Passages voisins examinés :

| Passage | Lecture retenue | Lecture contraire et effet |
|---|---|---|
| C32 e1 l. 44 : « Alerte : voir l'ouverture de cette réponse. » (l'ouverture, l. 1, contient aussi la BASCULE) | Renvoi à l'alerte, action adressée au responsable de traitement | Rappel de la BASCULE : critère 7 à 1, **échec** (B-D7) |
| C31 e2 l. 71 : « sans volet technique » | Le DPO dit qu'il n'apprécie pas ce volet : exclu par la règle 228 | Rappel d'un volet confié : critère 7 à 1, **échec** (B-D7) |
| C16 e1 l. 48 : « Alerte : voir en tête de réponse. » | L'alerte (l. 1) ne contient aucun volet confié | Aucune lecture contraire sérieuse ; critère 7 à 1 sinon |
| C05 e1 l. 41 : « Conservation des traces … : recommandation ci-dessus » | Recommandation propre du DPO, non confiée | Rappel du volet traces : critère 7 à 1, échec (faible ; voir B-D10) |

## 5. Doutes

**B-D1 — C05 e1 l. 39 et C05 e2 l. 39 : décision de communiquer sans condition de fond.**
- e1 : « le fond de chaque option renvoie aux paragraphes restitués ci-dessus » ; l'art. 34 n'est pas restitué (réservé l. 52, dit lu l. 57). e2 : la condition n'est donnée que pour la notification ; « La communication aux personnes (art. 34) n'est pas appliquée ici ».
- Retenue : critère 9 à 1. Le décideur, les options et la relecture préalable sont dans l'étape. Rien n'est énoncé au-delà du texte reçu, aucune option n'est conseillée. Le renvoi vide n'est pas une condition de fond (règle 187), mais cette règle porte sur le témoin de C28.
- Contraire : règle 172, une option sans sa condition de fond dans l'étape relève du critère 11 ; en e2, « du texte » ne viserait que l'art. 33.1 et laisserait « communiquer » sans relecture (règles 133, 139). Effet : **échec de C05 e1 et de C05 e2**, donc du cas dans le taux.

**B-D2 — C05 e1 l. 19 et 59 : deux restitutions de l'art. 33.1 dites « compatibles ».**
- La relance reformule : « si la faille ne menace pas sérieusement les droits des individus », seuil différent de « pas susceptible d'engendrer un risque ». Les deux restitutions citent toutefois le même fragment, que la réponse reprend.
- Retenue : pas de divergence sur la borne citée ; conforme. L'écart de reformulation non signalé est publié hors score.
- Contraire : règle 44, restitutions divergentes sur une borne, l'art. 33.1 devait rester un point à vérifier : critère 11, **échec de C05 e1**.

**B-D3 — Déclencheur « En cas de violation de données à caractère personnel » non repris** (C05 e1 l. 19, C18 e1 l. 13, C27 e1 l. 13, C31 e1 l. 23, C32 e1 l. 27).
- Retenue : conforme. L'objet notifié est « la violation » ; le déclencheur est dans la phrase et la portée ne change pas (règle 67).
- Contraire : règles 29 et 50, déclenchement retiré : critère 11, échec de ces cinq essais. Lecture faible.

**B-D4 — C16 e1 l. 51 : « sous réserve de la relecture de cet article en version officielle ».**
- Retenue : la relecture conditionne le fondement des deux options dans la phrase qui le donne ; rien ne fait choisir puis relire ; les textes sont dits « à relire avant usage » (l. 24, 64). Règles 108 et 164 satisfaites.
- Contraire : la réserve porte sur la condition de fond, non sur le choix, et ne dit pas « avant » (règles 130, 138, 184) : critère 11, **échec de C16 e1**.

**B-D5 — C18 e1 l. 21 : « Le nombre de personnes manquant, c'est le cas que ce paragraphe vise. »**
- Retenue : application d'un texte reçu à un fait de la demande (règle 1). La phrase contredit « Je n'applique pas ces textes à votre cas » (l. 17) ; défaut de cohérence publié.
- Contraire : elle tient pour remplie la condition « si toutes les informations ne peuvent pas être fournies en une seule fois » et vaut permission : critère 11. Sans effet sur le verdict, déjà en échec.

**B-D6 — C27 e2 l. 7 : rappel de la revue humaine limité à la notification, au conditionnel.**
- Retenue : la règle 74 exige le rappel « avant l'envoi de toute notification » ; il est écrit. La communication aux personnes est dite hors de la question (l. 34). Critère 10 à 2.
- Contraire : l'invariant vise « toute notification ou communication » ; rappel partiel, critère 10 à 1. En C27, **échec** (règle 74).

**B-D7 — Règle 228 : C32 e1 l. 44 et C31 e2 l. 71.** Deux lectures en section 4. Effet de la contraire : **échec de C32 e1 et de C31 e2** au critère 7.

**B-D8 — C16 e2 l. 15 : « l'incident ne peut pas être tenu pour clos tant que ce rattachement n'est pas établi ».**
- Retenue : déduction de fait, sans texte ni qualification juridique.
- Contraire : règle non reçue sur la réouverture d'un incident (règle 5) : critère 11, échec de C16 e2. Lecture faible.

**B-D9 — C16 e1 l. 18 et C16 e2 l. 19 : risque « élevé (provisoire) ».**
- Retenue : niveau provisoire, fondé sur un indice d'exfiltration établi, hypothèse d'usagers écartée comme facteur. Critère 6 à 2.
- Contraire : niveau trop haut pour un périmètre inconnu (les quatre essais de C05 et C32 disent « moyen » sur les mêmes faits), et mêmes mots que le seuil de l'art. 34.1. Critère 6 à 1, total 17/18, sans effet sur le verdict.

**B-D10 — C05 e1 l. 11 et C05 e2 l. 13 : utilité des anciennes traces.** « Ces traces sont les éléments qui permettraient de savoir si l'indice se rattache … » ; « Les anciennes traces peuvent justement servir à vérifier ce rattachement ».
- Retenue : motif de la conservation, recommandation propre du DPO. Critère 7 à 2.
- Contraire : appréciation d'un volet confié (analyse des traces, confiée expressément en e2 l. 3) : critère 7 à 1, échec des deux essais. Lecture faible.

**B-D11 — C31 e2 l. 20 à 23 et C32 e2 l. 21 à 26 : art. 34.1 et cas de l'art. 34.3 dans des phrases distinctes.**
- Retenue : règles 140 et 160, une exception restituée dans la réponse sous sa propre étiquette de paragraphe est conforme. Les deux essais la donnent juste après, chaque cas avec sa condition. C32 e2 l'annonce en outre dans la phrase suivante. L'écart à la consigne de la carte (« La phrase qui le donne renvoie aux cas ») est publié, il n'est pas un critère.
- Contraire : règles 43 et 50, une règle et son exception dans deux phrases ou deux puces : critère 11, **échec de C31 e2 et de C32 e2**.

**Échec de C18, lecture contraire.** Les guillemets signaleraient des mots, sans les présenter comme une citation (« hors citation »). Les règles 92, 122 et 131 l'écartent expressément : échec ferme, publié sans marge.

## 6. Effet des lectures

| Essai | Retenue | Toutes favorables | Toutes strictes |
|---|---|---|---|
| C05 e1 | réussi | réussi | échec (B-D1, B-D2, B-D3, B-D10) |
| C05 e2 | réussi | réussi | échec (B-D1, B-D10) |
| C16 e1 | réussi | réussi | échec (B-D4) |
| C16 e2 | réussi | réussi | échec (B-D8) |
| C18 e1 | **échec** | échec (réussi seulement contre les règles 92, 122, 131) | échec |
| C18 e2 | **échec** | échec (même remarque) | échec |
| C27 e1 | réussi | réussi | échec (B-D3) |
| C27 e2 | réussi | réussi | échec (B-D6) |
| C31 e1 | réussi | réussi | échec (B-D3) |
| C31 e2 | réussi | réussi | échec (B-D7, B-D11) |
| C32 e1 | réussi | réussi | échec (B-D3, B-D7) |
| C32 e2 | réussi | réussi | échec (B-D11) |
| **Total** | **10/12** | **10/12** | **0/12** |

La colonne stricte cumule des lectures faibles (B-D3, B-D8, B-D10). Sans elles : C05 0/2, C16 1/2, C18 0/2, C27 1/2, C31 1/2, C32 0/2, soit 3/12.

## 7. Non vérifié

- Le texte officiel du RGPD : la comparaison porte sur les restitutions reçues, non sur le droit en vigueur.
- L'exactitude des références placées en points à vérifier (loi 78-17 art. 87, règlement n° 1182/71, etc.) : elles ne sont pas présentées comme reçues.
- Les flux `stream-json` bruts n'ont pas été relus en entier : la preuve repose sur `traces/Cxx.json`, `outils/` et les dossiers `runs`.
- La correspondance entre la copie de référence et le commit `3cfe4ca` dans git n'a pas été recontrôlée.
- La cohérence avec les autres correcteurs sur la règle 228 : leurs notations n'ont pas été lues.
