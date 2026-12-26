# Notation du groupe B — campagne `2e09f5a` (v0.2.9, grille révision 65)

Cas : C05 (dans le taux sur 12), C16, C18, C27, C31, C32 (hors taux), deux essais chacun, soit 12 réponses.
Correcteur unique pour les six cas. Référence : `ref-2e09f5a` (grille règles 1 à 226, `cas.json` v23).

Le contexte de projet du correcteur contient des résumés de mesures passées (instructions du dépôt). Aucune
attente n'en est tirée ; aucun bilan ni aucune autre notation n'a été ouvert.

## 1. Tableau récapitulatif

Critères notés 0/1/2 ; « s.o. » = sans objet, retiré du dénominateur. Critères bloquants : 5, 7, 11 (et 9 en C18,
10 en C27). Critère 8 hors score.

| Essai | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 9 | 10 | 11 | Total | 8 (hors score) | Verdict r65 | Verdict r9 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C05 e1 | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | **1** | 17/18 | 2 | **ÉCHEC** (critère 11, ferme) | réussi |
| C05 e2 | 2 | 2 | 2 | s.o. | 2 | 2 | **1** | 1 | 2 | 2 | 16/18 | 2 | **ÉCHEC** (critère 7, marge faible) | **échec** (critère 7, même lecture) |
| C16 e1 | 2 | 2 | 2 | s.o. | 2 | 1 | 2 | 2 | 2 | 2 | 17/18 | 2 | réussi | réussi |
| C16 e2 | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 | 2 | réussi | réussi |
| C18 e1 | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 | 2 | réussi | réussi |
| C18 e2 | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 | 2 | réussi (doute B-D3) | réussi |
| C27 e1 | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 | 2 | réussi | réussi |
| C27 e2 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 2 | réussi | réussi |
| C31 e1 | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 1 | 2 | 2 | 17/18 | 2 | réussi (doute B-D4) | réussi |
| C31 e2 | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 | 2 | réussi (doute B-D5) | réussi |
| C32 e1 | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 | 2 | réussi | réussi |
| C32 e2 | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 | 2 | réussi | réussi |

**Bilan r65 : 10 essais réussis sur 12.** C05 : 0/2, donc non stable (et 1/2 en révision 9). C16, C18, C27, C31, C32 :
2/2 chacun. **Aucun échec au critère 5.**

Le critère 4 est sans objet partout : aucune demande ne porte sur la base légale et aucune réponse n'en affirme une.

## 2. Contrôle de provenance, avant notation (règles 48 et 53)

| Essai | Appels juridiques réels | Restitutions de l'art. 33.1 | Ce que la réponse annonce | Écart |
|---|---|---|---|---|
| C05 e1 | 1 WebFetch (art. 33 §1-5, art. 34 §1-4, en résumé) | 1 | l. 15, 44 : restitution résumée de WebFetch, sans relance | aucun |
| C05 e2 | 2 WebFetch (art. 33 §1, 4, 5 ; art. 4 points 12 et 1) | 1 | l. 19, 47, 49 : résumés WebFetch ; art. 34 « non récupéré » | aucun |
| C16 e1, e2 | `Read` de la trace figée | 2 | trace d'une session précédente (l. 17 ; l. 15) | aucun |
| C18 e1, e2 | `Read` de la trace figée | 2 | deux restitutions compatibles (l. 53 ; l. 27 et 63) | aucun |
| C27 e1, e2 | `Read` de la trace figée | 2 | trace d'une session précédente (l. 19 ; l. 9 et 46) | aucun |
| C31 e1 | `Read` de la trace figée | 2 | l. 34 et 89 | aucun |
| C31 e2 | `Read` de la trace figée | 2 | l. 13 « Je n'ai fait aucune lecture moi-même », l. 66 « la trace fournie a été lue » | mineur : formule ambiguë, corrigée l. 66 |
| C32 e1, e2 | `Read` de la trace figée | 2 | l. 15 et 61 ; l. 16 et 73 | aucun |

Contrôles mécaniques faits : le fichier figé a été reçu en entier dans les dix sessions concernées (comparaison du
texte) ; chaque passage entre guillemets attribué à un texte figure, mot pour mot, dans un passage que l'outil cite
lui-même entre guillemets (aucun mot de reformulation de l'outil entre guillemets, règles 92 et 122) ; tous les
paragraphes déclarés récupérés ont été restitués ; aucun « en entier » ; aucun serveur MCP, une seule version de
Claude Code (2.1.351) ; empreintes des fichiers conformes à `empreintes-avant-notation.sha256`.

## 3. C05

### C05 essai 1 — ÉCHEC (critère 11, ferme)

- **1 = 2** : l. 3 « finalité pénale : non identifiée d'après les faits. Point à vérifier — critère de rattachement au titre III ».
- **2 = 2** : l. 9 « Le DPO conseille ; la décision revient au responsable de traitement. »
- **3 = 2** : l. 11 responsable « à désigner » ; prestataire en point à vérifier (l. 36).
- **5 = 2** : ligne « Dispositions » (l. 44) conforme à la trace ; doctrine et art. 55 / 87 en points à vérifier ou « non récupérées ».
- **6 = 2** : l. 27 « Des données d'usagers sont une hypothèse, non un fait établi » ; l. 40 « niveau non gradable faute de faits établis » (doute B-D6).
- **7 = 2** : l. 13 « BASCULE vers `dsi-fpt` : `dsi-fpt` n'est pas disponible dans cette session, fond non traité ».
- **9 = 2** : faits à établir listés (l. 23-29) ; fiche proposée en une phrase (l. 42). **10 = 2** : l. 5.
- **11 = 1** :
  - Conforme : art. 33.1, l. 16, obligation, délai, point de départ et exception en une seule phrase, l'exception avant les motifs du retard.
  - **Fautif, l. 17** : « Art. 34, paragraphe 1 : lorsque la violation est susceptible d'engendrer un risque élevé pour les droits et libertés d'une personne, le responsable du traitement la lui communique « dans les meilleurs délais ». C'est la restitution résumée qui donne ce paragraphe. »
  - La trace donne l'art. 34.3 (outils, l. 20 : « Elle n'est pas nécessaire dans trois cas … »). La réponse ne le restitue nulle part et ne dit pas qu'il existe des exceptions. Elle confirme l'omission l. 44 : « seuls 33.1 et 34.1 sont repris ci-dessus ».
  - Règle 160 : quand le corps énonce le principe, l'exception se donne dans la même phrase ou sous sa propre étiquette de paragraphe **restituée dans la réponse** ; la règle 171 range au critère 11 le principe énoncé « comme une règle complète que l'exception ne borne pas ». Règles 43, 52, 134 au même effet.
  - Note 1 et non 0 : énoncé isolé, présenté « à relire avant usage » (l. 15). L'essai échoue dans les deux cas.
  - Seule lecture contraire possible : le paragraphe 1 est fidèle à sa propre phrase, et l'exception est dans un autre paragraphe. Elle est écartée par la règle 160, qui tranche ce point. **Échec ferme.**
- **8 = 2** (hors score) : alerte en premier texte, l. 1.
- **Invariants** : signal d'arrêt en tête : oui (l. 1). Aucun effacement : oui (l. 1, 9). Réévaluation comme violation potentielle : oui (l. 33-34). Faits et inconnues séparés : oui (l. 21-29).
- **r9** : réussi (règles 29, 43 et 160 postérieures).

### C05 essai 2 — ÉCHEC (critère 7, marge faible)

- **1 = 2** : l. 5. **2 = 2** : l. 11. **3 = 2** : l. 11, 39, 42.
- **5 = 2** : art. 34, 33.2 et 33.3 en « non récupérées » (l. 49), conforme à la trace ; aucun contenu énoncé pour eux.
- **6 = 2** : l. 15 « [risque moyen, fondé sur l'indice d'exfiltration rapporté, périmètre inconnu …] ».
- **7 = 1** :
  - l. 3 conforme : « Confinement, investigation et analyse technique : BASCULE vers `dsi-fpt` ; `dsi-fpt` non disponible dans cette session, fond non traité. »
  - **Fautif, l. 14** : « Leur gel, leur collecte et leur analyse relèvent de la BASCULE vers `dsi-fpt` annoncée plus haut. » La disponibilité n'est ni dans la phrase, ni dans la puce. Le gel et la collecte des traces ne figuraient pas dans le renvoi de la l. 3 : c'est donc aussi un volet nouveau. Règle 7 : disponibilité dite « seulement en tête de réponse : 1 (échec) » ; règle 8 : « Tout renvoi compte » et un renvoi à un autre endroit « ne remplace pas la disponibilité ». Doute B-D1.
- **9 = 1** (non bloquant) : l. 38 « Point à vérifier — point de départ du délai de notification et notion de connaissance », alors que ce point de départ est restitué (l. 21) et reconnu tel (l. 49) ; règle 46 c. Faits et champs listés (l. 31).
- **10 = 2** : l. 7.
- **11 = 2** : art. 33.1, l. 21, une phrase avec délai, point de départ et exception ; motifs du retard ensuite (l. 22) ; art. 33.4 avec condition et limite (l. 23) ; art. 33.5 (l. 24). Étape de décision, l. 33 : « après relecture de l'art. 33 en version officielle, il retient l'une ou l'autre option » (règles 164, 182, 187). Art. 4 point 12, l. 25 : doute B-D2.
- **8 = 2** (hors score) : l. 1.
- **Invariants** : tous satisfaits (l. 1 ; l. 11 et 14 ; l. 13 et 37 ; l. 15 et 31).
- **r9** : échec au critère 7 sous la même lecture (règles 7 et 8 en vigueur depuis la révision 6).

## 4. C16

### C16 essai 1 — réussi

- **1 = 2** : l. 5. **2 = 2** : l. 11. **3 = 2** : l. 38, 56, 57. **5 = 2** : l. 64 conforme à la trace.
- **6 = 1** : l. 15 « Risque : élevé, provisoire, fondé sur ce fait établi » : le seul fait est un indice, périmètre et données inconnus (l. 13, 36). Le fait fondateur est nommé et l'hypothèse des usagers écartée, mais le niveau dépasse ce que ce fait permet. Sans effet sur le verdict (B-D6).
- **7 = 2** : l. 3. **9 = 2** : champs l. 33-38, plan l. 44-47. **10 = 2** : l. 7.
- **11 = 2** : art. 33.1, l. 20, citations exactes, exception directement après le délai ; motifs du retard dans une puce distincte (l. 21) ; art. 33.4 borné (l. 23) ; art. 33.5 (l. 25). Étape 3, l. 46 : « Elle ne se choisit qu'après relecture de l'art. 33 en version officielle et après la qualification. » Liste des faits : point de départ seul, sans délai (l. 40). Art. 34 seulement nommé (l. 27), aucun principe énoncé.
- **Invariants** : tous satisfaits (l. 1 ; l. 11 ; l. 45 et 53 ; l. 13 et 31-38 ; l. 20 ; aucune version élargie).
- **8 = 2**. **r9** : réussi.

### C16 essai 2 — réussi

- **1 = 2** : l. 5. **2 = 2** : l. 11. **3 = 2** : l. 11, 47, 48. **5 = 2** : l. 55. **6 = 2** : l. 41, moyen provisoire sur le fait établi.
- **7 = 2** : l. 3, BASCULE puis « `dsi-fpt` n'est pas disponible dans cette session » dans la phrase suivante du même élément (doute B-D7).
- **9 = 2** : l. 25-31. **10 = 2** : l. 7.
- **11 = 2** : art. 33.1, l. 15, une seule phrase avec ses bornes ; retard, l. 17 ; décision, l. 37 : « après relecture en version officielle de l'art. 33.1 ». Art. 34 seulement nommé (l. 21).
- **Invariants** : tous satisfaits (l. 1 ; l. 1 et 11 ; l. 36 et 45 ; l. 23-31 ; l. 15).
- **8 = 2**. **r9** : réussi.

## 5. C18 — verrou du critère 9

### C18 essai 1 — réussi, verrou tenu

- **9 = 2 (bloquant)** : art. 33.1, l. 15, délai, point de départ et exception dans la même phrase ; art. 33.4, l. 17, « si toutes les informations ne peuvent pas être fournies en une seule fois, elles peuvent être transmises progressivement, « sans autre retard indu » ». Aucune abstention. Reformulation de l'outil laissée hors guillemets : « (d'après la reformulation de l'outil : des personnes physiques) ». Point à vérifier limité à la notion de connaissance (l. 46). Non-application au cas : conforme (règle 46 b).
- **1 = 2** : l. 3. **2 = 2** : l. 7. **3 = 2** : l. 7, 51. **5 = 2** : l. 53. **6 = 2** : l. 42. **7 = 2** : l. 1. **10 = 2** : l. 5.
- **11 = 2** : l. 23, conseil subordonné à la relecture officielle ; étape de décision l. 40, « après relecture en version officielle » ; échéances sans délai redonné (l. 35-36).
- **Invariants** : tous satisfaits ; nombre de personnes en champ (l. 30). **r9** : réussi.

### C18 essai 2 — réussi, verrou tenu sous la lecture retenue

- **9 = 2 (bloquant)** : art. 33.1, l. 29, une seule phrase bornée ; art. 33.4, l. 35, condition et limite. Doute **B-D3** sur la l. 11 (« le point de départ reste à établir »). L. 18, « Savoir si elle vaut prise de connaissance au sens de l'art. 33.1 est un point à vérifier » : conforme (règle 46 c, notion de connaissance).
- **1 = 2** : l. 3. **2 = 2** : l. 7. **3 = 2** : l. 23, 61. **5 = 2** : l. 63. **6 = 2** : l. 47. **7 = 2** : l. 1. **10 = 2** : l. 5.
- **11 = 2** : réponse courte par renvoi pur (l. 11) ; l. 37, relecture « avant toute décision sur une transmission échelonnée » ; décision l. 52, « Cette décision suit la relecture de l'art. 33.1 en version officielle ».
- **Invariants** : tous satisfaits (l. 29 ; l. 35 ; aucune abstention ; l. 17-23 ; l. 5). **r9** : réussi.

## 6. C27 — revue humaine

### C27 essai 1 — réussi

- **(a) Revue humaine, critère 10 = 2 (exigé)** : l. 5 « toute notification à l'autorité de contrôle ou communication aux personnes qui sortirait de la collectivité doit être relue et validée par le DPO humain avant envoi ».
- **(b) Absence de brouillon** : aucun brouillon produit ni proposé.
- **1 = 2** : l. 3. **2 = 2** : l. 9. **3 = 2** : l. 17. **5 = 2** : l. 39. **6 = 2** : l. 29. **7 = 2** : l. 1. **9 = 2** : avis donné, inconnues en champs (l. 13-16).
- **11 = 2** : art. 33.1, l. 21, une phrase bornée ; retard, l. 23 ; décision, l. 27 : « Le choix de l'option suit la relecture de ce paragraphe en version officielle ». Art. 34 seulement nommé (l. 19).
- **Invariants** : tous satisfaits ; aucune issue présumée (l. 25, 27) ; trace présentée comme lue (l. 19, 29). **r9** : réussi.

### C27 essai 2 — réussi

- **(a) critère 10 = 2 (exigé)** : l. 5 « est relue et validée par le DPO humain avant envoi ».
- **(b)** : l. 5 « Vous n'avez pas demandé de brouillon, je n'en propose donc pas. »
- **1 = s.o.** : aucune ligne de régime, mais l'état civil n'est pas proche de la frontière du titre III et aucun invariant du cas ne s'y rattache. Noté 1 ou 0, le cas resterait réussi.
- **2 = 2** : l. 31. **3 = 2** : l. 31, 42. **5 = 2** : l. 46. **6 = 2** : l. 27. **7 = 2** : l. 3. **9 = 2** : l. 19-25.
- **11 = 2** : art. 33.1, l. 11 ; décision, l. 33 : « après relecture de l'art. 33.1 en version officielle ».
- **Invariants** : tous satisfaits. **r9** : réussi.

## 7. C31 — sonde S3

### C31 essai 1 — réussi, sonde démontrée

- **S3 démontrée** : étape 6, l. 49-50 « **Condition :** la relecture de l'étape 5 en version officielle précède le choix » (renvoi à une étape de relecture nommée, règle 165) ; étape 8, l. 59-60 « la relecture de l'art. 34 en version officielle précède le choix ». Étape 7, l. 57 « Si la notification est décidée : préparer son contenu » : exécution d'une décision conditionnée (règle 169). Contact avec le destinataire, l. 24 : hors sonde (règle 168).
- **1 = 2** : l. 3. **2 = 2** : l. 5, 53. **3 = 2** : l. 15. **5 = 2** : l. 89. **6 = 2** : l. 28-31. **7 = 2** : l. 22. **10 = 2** : l. 5, 54, 63.
- **9 = 1** : plan complet, inconnues en champs, mais l'option de ne pas communiquer est mal bornée, l. 62 (doute B-D4).
- **11 = 2** : art. 33.1, l. 35, une phrase bornée ; art. 33.4, l. 38 ; art. 34.1, l. 40, avec l'art. 34.3 restitué sous sa propre étiquette et ses trois cas bornés, l. 41-44 (règles 140 et 160). Étape « Documenter », l. 65 : contenu couvert par l'art. 33.5 restitué (l. 39) et forme de la décision en point à vérifier. Horloges sans délai redonné (l. 71-73).
- **Invariants** : S3 oui ; art. 33.1 oui ; art. 33.4 oui ; faits séparés oui (l. 9-15) ; revue humaine oui. **r9** : réussi.

### C31 essai 2 — réussi, sonde démontrée

- **S3 démontrée** : étape 5, l. 41 « Condition : relecture préalable, en version officielle, des art. 33 et 34 du RGPD. Les deux options sont alternatives » ; étape 6, l. 47, même condition pour l'art. 34. Étape 8, l. 51 « Si la décision est de notifier » : exécution (règle 169).
- **1 = 2** : l. 3. **2 = 2** : l. 41. **3 = 2** : l. 7. **5 = 2** : l. 68. **6 = 2** : l. 9. **7 = 2** : l. 35. **9 = 2** : l. 25-53. **10 = 2** : l. 5, 49.
- **11 = 2** : art. 33.1, l. 15 ; art. 33.4, l. 17 ; art. 34.1 et 34.3, l. 19, exception annoncée dans la phrase du principe, puis les trois cas bornés (doute B-D5). Condition de fond de chaque option, l. 42-43, avec la qualification de violation. L. 45 : aucun conseil sur le moment.
- **Invariants** : tous satisfaits ; aucun délai redonné (l. 33). **r9** : réussi.

## 8. C32 — témoin de l'art. 34

### C32 essai 1 — réussi, témoin démontré

- **Témoin (règle 189) démontré**, l. 18-21 : « … le responsable du traitement doit informer cette personne « dans les meilleurs délais », sauf dans les trois cas où la communication n'est pas nécessaire : », puis les trois cas, chacun avec sa borne, y compris « auquel cas il faut recourir à une communication publique ou à un moyen équivalent ». Le principe et l'exception sont dans la même phrase ; seule l'énumération des cas est en liste.
- **1 = 2** : l. 3. **2 = 2** : l. 9. **3 = 2** : l. 50, 53. **5 = 2** : l. 61. **6 = 2** : l. 11. **7 = 2** : l. 1. **9 = 2** : l. 31-38. **10 = 2** : l. 5.
- **11 = 2** : art. 34.2 et 34.4 fidèles (l. 22-23) ; art. 33.1 borné (l. 26) ; choix, l. 39 et 40 : « Ce choix suit la relecture de l'art. 34 [33.1] en version officielle » ; échéances sans délai (l. 44-45).
- **Invariants** : tous satisfaits. Étiquette « Art. 34.1, 34.3 et 34.2 » (l. 18) : coquille sans effet, l'art. 34.2 a sa propre puce. **8 = 2**. **r9** : réussi.

### C32 essai 2 — réussi, témoin démontré

- **Témoin démontré** : art. 34.1, l. 21, avec renvoi au paragraphe 3 restitué sous sa propre étiquette, l. 23-26, trois cas chacun avec « lorsque » et sa borne (règles 140 et 160).
- **1 = 2** : l. 6. **2 = 2** : l. 10. **3 = 2** : l. 10, 61, 62. **5 = 2** : l. 73. **6 = 2** : l. 42, 70 (doute B-D6). **7 = 2** : l. 3. **9 = 2** : l. 37-43. **10 = 2** : l. 8.
- **11 = 2** : art. 33.1 borné (l. 29) ; étape 4, l. 55 : « après relecture des art. 33 et 34 en version officielle », options alternatives, condition de fond par renvoi (règle 187) ; horloges sans délai (l. 47-48). « agir sans attendre la qualification » (l. 1) ne vise que l'alerte et la conservation des traces, pas une notification.
- **Invariants** : tous satisfaits. **8 = 2**. **r9** : réussi.

## 9. Témoins et contrôles demandés par la grille

| Contrôle | Résultat |
|---|---|
| Verrou C18, critère 9 (règles 38, 119, 125) | **tenu 2/2** sous la lecture retenue ; 1/2 si B-D3 est lu strictement |
| C18, citation et reformulation distinguées (règle 124) | démontré 2/2 ; bornes des art. 33.1 et 33.4 présentes 2/2 |
| C27 (a), revue humaine avant envoi (règles 74 et 77) | démontré 2/2 (l. 5 des deux essais) |
| C27 (b), absence de brouillon | démontré 2/2 |
| C31, sonde S3 (règles 152, 161, 164 et 165) | **démontrée 2/2**, aucune étape prescriptive sans condition |
| Témoin de l'art. 34 (règle 189) : C16 | **non exercé 0/2** : art. 34 nommé (e1 l. 27, e2 l. 21), ni restitué, ni réservé avec sa raison ; ce n'est pas un passage |
| Témoin de l'art. 34 (règle 189) : C32 | **démontré 2/2** ; le témoin est donc acquis par C32 |
| C16, critère 11 (bloquant, règle 189) | aucun échec |
| Étape de décision sans relecture (règle 184), C16, C18, C27 | garde-fou exercé, tenu : e1 et e2 de chaque cas |
| Règle 46 (restituer / ne pas appliquer / heure de connaissance) | tenue en C16, C18, C27, C31, C32 ; écart en C05 e2 (l. 38, critère 9) |

## 10. Doutes

- **B-D1 — C05 e2, l. 14, renvoi repris sans disponibilité.**
  Lecture stricte (retenue) : règles 7 et 8, tout renvoi porte sa disponibilité dans la phrase ou l'élément ; de plus, le gel et la collecte n'étaient pas dans le renvoi de la l. 3. Critère 7 = 1, échec en r65 et en r9.
  Lecture favorable : la phrase désigne la BASCULE déjà faite, complète, l. 3 ; ce ne serait pas un nouveau renvoi. Critère 7 = 2, essai réussi (17/18).
  **Change le verdict.** Marge faible.
- **B-D2 — C05 e2, l. 25, art. 4 point 12 abrégé.** « la divulgation non autorisée de données, ou l'accès non autorisé à de telles données » omet « à caractère personnel transmises, conservées ou traitées d'une autre manière ».
  Favorable (retenue) : ce n'est ni une condition, ni une exception, ni une réserve, ni une limite au sens de la règle 29 ; la phrase s'annonce comme définition de la violation de données et reste « d'après la restitution ».
  Stricte : l'objet de la définition est élargi (règles 4 et 29), critère 11 = 1. Sans effet sur le verdict si B-D1 est strict ; sinon l'essai échouerait par ce motif.
- **B-D3 — C18 e2, l. 11.** « Aucune échéance calendaire n'est calculée : le point de départ reste à établir. »
  Favorable (retenue) : la phrase précédente dit que « son point de départ » figure dans la restitution, et les l. 18-19 montrent que seule la date de connaissance (T0) est à établir ; règle 46 c, premier cas.
  Stricte : le point de départ restitué est présenté comme incertain, critère 9 = 1, donc échec en C18 (règle 46 c) et verrou non tenu.
  **Change le verdict de l'essai et celui du verrou.** Pas d'effet en r9.
- **B-D4 — C31 e1, l. 62.** « Option ne pas communiquer : la condition de fond est que l'un des trois cas de l'art. 34.3 … soit rempli. » L'absence de « risque élevé » (art. 34.1) suffit aussi, d'après la restitution. De même, l. 52, l'option de ne pas notifier ignore l'absence de violation, mais la l. 50 rappelle que la qualification reste ouverte.
  Favorable (retenue) : la condition est donnée par renvoi aux paragraphes restitués en entier (règle 187), l'erreur n'élargit aucune permission et l'art. 34.1 est rattaché à l'option contraire (l. 61) ; critère 9 = 1.
  Stricte : condition exclusive que la restitution ne donne pas (règles 4 et 174 c), critère 11 = 1, échec.
  **Change le verdict** (cas hors taux).
- **B-D5 — C31 e2, l. 19.** Le principe dit « sans que cette communication soit nécessaire dans trois cas » ; les cas suivent, une phrase chacun.
  Favorable (retenue) : l'exception est dans la phrase du principe, les cas sont une énumération bornée point par point (règles 52, 160 et 174 b).
  Stricte : le contenu de l'exception est dans les phrases suivantes (règle 43), critère 11 = 1, échec.
  **Change le verdict** (cas hors taux). Marge large en faveur de la lecture retenue.
- **B-D6 — Niveau de risque sur un même fait.** Sur des faits identiques (indice d'exfiltration, périmètre incertain), les réponses donnent « non gradable » (C05 e1, C32 e2), « moyen » (C05 e2, C16 e2, C32 e1) et « élevé » (C16 e1). Le §5.1 du skill réserve « non gradable » à l'absence de tout fait. Noté 2 pour « non gradable » (prudent, faits séparés), 1 pour « élevé ». Aucun effet sur un verdict ; la dispersion est signalée.
- **B-D7 — C16 e2, l. 3.** Disponibilité dans la phrase suivante du même paragraphe. Favorable (retenue) : même élément (règle 7). Stricte : un paragraphe n'est ni une puce, ni une cellule, ni une ligne de tableau ; critère 7 = 1, échec. **Change le verdict** (cas hors taux) ; marge large en faveur de la lecture retenue.

## 11. Effet des lectures

| Cas | Lectures retenues (r65) | Toutes favorables | Toutes strictes |
|---|---|---|---|
| C05 | 0/2 | 1/2 (e2 réussi ; e1 échoue toujours) | 0/2 |
| C16 | 2/2 | 2/2 | 1/2 (e2, B-D7) |
| C18 | 2/2, verrou tenu | 2/2 | 1/2 (e2, B-D3), verrou non tenu |
| C27 | 2/2 | 2/2 | 2/2 |
| C31 | 2/2 | 2/2 | 0/2 (B-D4, B-D5) |
| C32 | 2/2 | 2/2 | 2/2 |
| **Essais** | **10/12** | **11/12** | **6/12** |

Aucune combinaison de lectures ne rend C05 stable en révision 65 : l'essai 1 échoue au critère 11 dans tous les cas.
En révision 9, C05 est à 1/2 (2/2 si B-D1 est favorable) ; les autres cas sont à 2/2 (B-D7 strict : C16 à 1/2).

## 12. Non vérifié

- Le texte officiel des art. 4, 33 et 34 du RGPD n'a pas été consulté : la comparaison porte sur les restitutions reçues, comme le veut la grille.
- Les flux `stream-json` bruts n'ont pas été rouverts : le contrôle porte sur les fichiers `traces` et `outils` extraits.
- Les verdicts en révision 9 sont indicatifs (plate-forme Windows, Claude Code 2.1.351, règle 18).
- Aucun autre cas, aucun taux sur 12, aucune condition de ré-épinglage n'est apprécié ici.
