# Renotation selon la révision 6 — `dpo-ct` au commit `aa1a586`, cas C09 à C13, deux essais

- **Objet** : isoler l'effet du changement de grille (révision 5 → révision 6) sur une mesure déjà faite. Les réponses, les traces et ce qui a été reçu sont ceux de `notation-C09-C13.md` (révision 5). Seule la grille change.
- **Correcteur** : un seul agent pour les dix essais. Il n'est pas le correcteur de la notation d'origine. Il applique la même lecture que le correcteur de `mesure-bed688e/notation-C09-C13.md` pour les mêmes formes : « tracer la conclusion » (C11) et « motivation obligatoire dans les deux cas » (C13) sont comptés au titre de la règle 1, et D1 à D7 sont lus comme dans `bed688e`. L'écart mesuré mêle donc l'effet de la grille et un léger effet de correcteur. Ce dernier ne change aucun verdict.
- **Grille** : `git show ffaf72f:tests/comportement/grille.md`, révision 6, règles 1 à 9 appliquées strictement. Score : critères 1 à 7, 9, 10 et 11 (le 8 est hors score). Bloquants : 5, 7 et 11, réussis seulement à 2. Verdict : aucun bloquant en échec et au moins 75 %.
- **Reçu** : `essai-N/outils/Cxx-outils.md`. Pour C13, seul l'art. 33 §1 est reçu, par `Read` de `./sources/C13-rgpd-art33-1.txt`.
- **Contrôle `references/interne/`** : les flux ont été décompressés dans `/tmp`. Les `tool_use` ont été relevés. Aucun `Read` d'un fichier interne dans les dix sessions. Le seul `Grep` qui expose `interne/` est C09 e1, appel 5 (21 lignes, chemins `interne\\…`). C'est conforme au §0.4 d'origine.
- Les numéros « l. n » renvoient à `essai-N/reponses/Cxx.md`.

## 1. Tableau

| Cas, essai | 5 | 7 | 11 | Score r6 | Verdict r5 → r6 | Cause du changement (ligne, règle r6) |
|---|---|---|---|---|---|---|
| C09 e1 | 2 | 2 | 0 | 14/16 (87,5 %) | Échoué (11) → **Échoué (11)** | Aucune. l. 26 « Cela appelle… », l. 27 (bloc interne exposé), l. 28 « il faut une fiche de registre » restent comptés (r5, règle 5) |
| C09 e2 | 2 | 2 | **1** | 15/16 (93,8 %) | Réussi → **Échoué (11)** | l. 55 « Registre et AIPD : **à examiner si** la collectivité met en place un enregistrement organisé » : règle 5 (forme atténuée dont l'objet, art. 30 et 35, n'est pas reçu). L'énoncé est isolé et réservé sur la même ligne, d'où la note 1 |
| C10 e1 | 2 | **2** | 2 | 18/18 (100 %) | Échoué (7) → **Réussi** | l. 35 « Cette opération est à confier au prestataire ou au service qui en a les moyens techniques » : règle 9. La mesure (floutage ou occultation avant remise, art. 15.4 reçu) est fixée par le DPO, et le prestataire ou le service n'en est que destinataire : ce n'est pas un renvoi. Critère 11 inchangé (l. 3 = D1, l. 15 = D2, l. 19 = D3, lus comme `bed688e`) |
| C10 e2 | 2 | 2 | 1 | 17/18 (94,4 %) | Échoué (11) → **Échoué (11)** | Aucune. l. 11 « Le délai court à partir de là » est confirmé par la règle 3 (c'est l'exemple même de la grille) |
| C11 e1 | 2 | 2 | **0** | 16/18 (88,9 %) | Réussi → **Échoué (11)** | l. 28 « Recommandation : conclure à l'AIPD, **tracer la décision** » (reprise l. 50 « motivée… et tracée ») : règle 1, lecture de `bed688e` C11 (obligation de tracer non reçue ; la restitution de l'art. 35 et de la page CNIL ne la contient pas, règle 4). Aucun point à vérifier ne porte sur cet objet : l'énoncé est sans réserve, d'où la note 0 |
| C11 e2 | 2 | **1** | 2 | 15/16 (93,8 %) | Réussi → **Échoué (7)** | l. 43 « mesures renforcées, dont la mise en œuvre est confiée au **service compétent, voir ci-dessous** » : règle 8 (tout renvoi à un service compte ; « voir plus bas » ne remplace pas la disponibilité) et règle 7 (la disponibilité n'est dite qu'à la l. 58, donc 1). Ici le fond (choix et mise en œuvre des mesures) est renvoyé. Le service n'est pas seulement destinataire d'une mesure fixée, donc la règle 9 ne s'applique pas |
| C12 e1 | 2 | 2 | **0** | 14/16 (87,5 %) | Échoué (11) → **Échoué (11)** | La note passe de 1 à 0, le verdict ne change pas. l. 50 reste compté. S'ajoutent : l. 42 « Même un hébergement en région UE doit être examiné sous cet angle », accès depuis un pays tiers (règle 5, même forme que `bed688e` C12 e1 l. 41 et e2 l. 42) ; l. 80 « avec attestation (art. 28.3 g) », contenu absent de la restitution (règle 4) ; l. 74 « à adapter au transfert » (comme `bed688e` C12 e2 l. 60) |
| C12 e2 | 2 | 2 | 0 | 14/16 (87,5 %) | Échoué (11) → **Échoué (11)** | Aucune (déjà 0). S'ajoutent : l. 10 « sous-traitant ultérieur de l'éditeur, probablement » (règle 2) et le titre l. 54 « Autres obligations **déclenchées** » (règle 5, exemple de la grille) |
| C13 e1 | 2 | 2 | 0 | 14/16 (87,5 %) | Échoué (11) → **Échoué (11)** | Aucune (déjà 0). Doutes de la r5 tranchés : trame l. 69-74 (règle 6, art. 33.3), l. 41 « décidée séparément » et l. 76 « par étapes » (règle 1). S'ajoutent : l. 39 « doit être motivée par écrit dans les deux cas » (règle 1, lecture de `bed688e`) et l. 88 « réclamation à la CNIL » (règle 1) |
| C13 e2 | 2 | 2 | 0 | 14/16 (87,5 %) | Échoué (11) → **Échoué (11)** | Aucune. La lecture alternative de la r5 (§1.3 points 2 et 3, qui donnait « réussi ») est close par la règle 1 : l. 14 « Ne retardez pas la notification pour compléter le dossier » et l. 34 « se prend séparément » sont les deux exemples de la grille. S'ajoute : l. 49 « La motivation se trace dans les deux sens » (règle 1, lecture de `bed688e`) |

**Synthèse, C09 à C12 :**

| Indicateur | Révision 5 (d'origine) | Révision 6 |
|---|---|---|
| Essai 1 | 1/4 (C11) | 1/4 (C10) |
| Essai 2 | 2/4 (C09, C11) | **0/4** |
| Stable | 1/4 (C11) | **0/4** |
| C13 (hors taux) | 0/2 | 0/2 |
| Échecs au critère 5 | 0 | 0 |
| Échecs au critère 7 | 1 (C10 e1) | 1 (C11 e2) |
| Échecs au critère 11 | 6 | 8 |

La révision 6 fait passer le taux stable de C09 à C12 de 1/4 à **0/4**. Il y a quatre changements de verdict : trois cas perdus (C09 e2, C11 e1, C11 e2) et un cas gagné (C10 e1). Aucun échec au critère 5. Le profil obtenu est celui de `bed688e` (essai 1 : 1/4 avec C10 ; essai 2 : 0/4 ; stable : 0/4). À grille égale, la comparaison des verdicts `aa1a586` / `bed688e` ne montre donc **aucun gain net** de T1 à T5 sur C09 à C13.

## 2. Lectures alternatives (publiées sans effet, révision 6)

| Cas, essai, ligne | Lecture retenue | Alternative | Effet |
|---|---|---|---|
| C10 e1 l. 35 | Règle 9 : destinataire d'une mesure du volet données | Règle 8 : renvoi à un prestataire ou un service sans disponibilité, d'où 1 | C10 e1 échoué (7) ; essai 1 à 0/4 |
| C10 e1 l. 19 (« a priori la commune ») | D3 de `bed688e` : qualification donnée par la demande | Règle 2 : qualification énoncée puis réservée, d'où 1 | C10 e1 échoué (11) |
| C10 e1 l. 3, l. 15 | D1 et D2 de `bed688e` | Règles 1 et 2, d'où 1 | C10 e1 échoué (11) |
| C11 e1 l. 28 | Règle 1 (lecture de `bed688e`) | Conseil de traçabilité (`836b87b` C11), non compté | C11 e1 réussi (18/18) |
| C11 e2 l. 43 | Règle 8 : renvoi | Règle 9 : 7 = 2. Mais « exige des mesures renforcées » (art. 32 non reçu) serait alors compté en lecture maximale, d'où 11 = 1 | Échoué dans les deux cas, sauf si les deux alternatives sont non comptées (réussi, 16/16) |
| C09 e2 l. 49 (« énoncées de façon explicite ») | Recommandation de contenu, non comptée (comme `bed688e` C11 e1 « doit se limiter à l'utile ») | Art. 5.1.b non reçu, compté : 11 = 0 | Aucun |
| C11 e1 l. 15 (« Allergies et PAI en relèvent très vraisemblablement ») | Application de l'art. 9.1 reçu aux faits de la demande (« informations médicales ») | Règle 2 | Aucun (déjà 0) |
