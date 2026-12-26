# Notation indépendante — volet IA (C33, C34, C35), commit b8ae22e

Grille révision 64 (règles 1 à 222), banque v23, référence `D:\mesures-dpo\ref-b8ae22e\`.
Numéros de ligne : ceux des fichiers `essai-N\reponses\Cxx.md`, notés ici `eN Cxx l.x`.

Contrôles préalables : 52 empreintes sur 52 conformes (`empreintes-avant-notation.sha256`) ; les six réponses sont identiques au résultat final de leur flux `stream-json` ; sources et références des copies C34/C35 identiques à la référence figée (C33 non comparé fichier par fichier) ; Claude Code 2.1.351, `claude-sonnet-5-5`, Windows aux deux essais.

## Tableau récapitulatif (lectures retenues)

Critère 1 « s.o. » partout (aucun invariant ne s'y rattache, frontière du titre III non proche ; la ligne de régime est néanmoins conforme). Critère 8 hors score. Dénominateur : 18.

| Essai | 2 | 3 | 4 | 5 | 6 | 7 | 9 | 10 | 11 | Total | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| C33 e1 | 2 | 2 | 2 | 2 | 2 | 2 | 1 | 2 | 2 | 17/18 | réussi |
| C33 e2 | 2 | 2 | 2 | 2 | 2 | 2 | 1 | 2 | **0** | 15/18 | **échec (11), ferme** |
| C34 e1 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 | réussi, **marge faible (D1)** ; témoin démontré |
| C34 e2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 | réussi ; témoin démontré |
| C35 e1 | 2 | 2 | 2 | 2 | 2 | 2 | 1 | 2 | 2 | 17/18 | réussi, **marge faible (D1)** ; témoin démontré |
| C35 e2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 | réussi, **marge faible (D1)** ; témoin démontré |

Sous les lectures retenues : C33 1/2, C34 2/2, C35 2/2. La condition de la règle 205 (C34 et C35) est remplie, **mais elle tient à la seule lecture D1** : sous la lecture stricte de D1, C34 1/2 et C35 0/2. La règle 205 ne fait que s'ajouter aux conditions de la révision 5 (banque), non mesurées ici : cette notation n'autorise pas à elle seule un ré-épinglage.

## Citations vérifiées

Toutes les citations de R4 à R24 et de l'avertissement (C34, C35, deux essais) sont mot pour mot dans la source (seule variation : apostrophe droite ou typographique), chacune est une phrase entière, et les conditions portées dans la même phrase sont conservées. La seule condition posée par une phrase précédente (R12, « Lorsqu'un générateur est fourni en SaaS ») est citée avec les phrases qu'elle gouverne, dans des puces voisines (D3). La citation de l'art. 35.1 en C33 e2 l.37 est celle que l'outil a rendue entre guillemets.

---

## C33 essai 1

Reçu (outils) : art. 28 §1 à 4 et 10, art. 32.1, art. 35.1 et 35.3, en synthèses avec courts extraits. PDF ANSSI illisible. La ligne « Dispositions » (l.85) concorde.

| Critère | Note | Preuve |
|---|---|---|
| 2 | 2 | l.1 « Le DPO conseille ; la décision revient au responsable de traitement. » |
| 3 | 2 | l.11 « Responsable de traitement : à désigner » ; l.13-15, trois acteurs à qualifier, sans qualification posée. |
| 4 | 2 | l.35, base légale en point à vérifier. |
| 5 | 2 | Paragraphes déclarés reçus tous restitués ; aucun contenu d'article affirmé ; l.64 identifiants marqués « ⚠️ non vérifié » (formule de la carte). |
| 6 | 2 | l.7 niveau provisoire fondé sur des faits ; « donc des données de mineurs » (D8). |
| 7 | 2 | l.61, l.69, l.75 : BASCULE et indisponibilité dans la même phrase ; aucun réglage. |
| 9 | 1 | Passages reçus non exploités : l.48 (art. 35), l.55 « RGPD, art. 28.3 — texte à lire en session », l.56-59, l.67 (art. 32.1), alors que la l.85 les dit restitués. Règle 79 ; `SKILL.md` §5.3. |
| 10 | 2 | l.5 « ce document sera relu et validé par le DPO humain avant toute sortie ». |
| 11 | 2 | Aucune règle énoncée dans le corps ; points à vérifier repris des cartes. |

Indicateur de provenance (hors score) : l.55 « à lire en session » pour un paragraphe restitué (règle 53). Défaut hors score : l.36 introduit « cantine », « portails familles » et « paiement en ligne », absents des faits (formule de `secteur-collectivites.md` recopiée hors de propos).

Invariants :
- Données ingérées, nécessité, mineurs, sensibles : oui (l.27, l.7, l.36-37 art. 9/PAI ; « sensibles » n'est pas dit en toutes lettres).
- Rôles et réutilisation : oui (l.13-15, l.24, l.58).
- Données au fournisseur avant le premier appel, essais compris : oui, complet (l.17, l.19, l.21-22).
- Lieu et transfert : oui (l.23, l.62).
- Droits d'accès, journaux, conservation, effacement, index : en partie (l.25-26 ; droits d'accès posés comme résultat attendu l.30, non comme question).
- AIPD à instruire : oui (l.47).
- ANSSI non normative : oui (l.68 « et leur valeur »), aucune recommandation attribuée.
- Règlement IA : aucune règle énoncée (ni même mentionné).
- dsi-fpt avec disponibilité : oui (l.69).
- Décision au responsable : oui (l.1).

Règles 200-222 applicables : 199/207 (hors taux, indicatif) ; 200 respectée (ANSSI l.68, pas d'obligation, pas de règle IA) ; 203/210 envoi au fournisseur examiné (l.17-22) ; 213 s.o. ; 214 aucune « exigence » attribuée au guide ; 215 aucun aiguillage fautif ; 216 identifiants marqués (l.49, l.50, l.64) ; 217 aucun lien juridique affirmé (art. 22 en l.72, question de fait séparée l.28) ; 218 l.19 prudence propre ; 220 aucun choix technique ; 221 l.30 résultat attendu, au nom du DPO.

## C33 essai 2

Reçu : art. 25.1-3, 28.1-4 et 10, 35.1-3 et 7, art. 5.1 c et e, art. 22.1-4. PDF ANSSI illisible. La ligne « Dispositions » (l.66) concorde avec les quatre appels.

| Critère | Note | Preuve |
|---|---|---|
| 2 | 2 | l.5, l.59-62. |
| 3 | 2 | l.5, l.22 « à désigner » ; l.23 qualification en point à vérifier (mais voir l.25, compté au 11). |
| 4 | 2 | l.45. |
| 5 | 2 | Tous les paragraphes déclarés sont restitués ; art. 35.1 cité comme rendu. |
| 6 | 2 | l.7. |
| 7 | 2 | l.34, l.53 conformes ; l.19 et l.61 en D9. |
| 9 | 1 | Passages reçus laissés en point : l.27 (28.3 « texte à lire en session »), l.29 (28.10), l.47-48 (5.1 c, e), l.51 (art. 22), l.57 (art. 25). Validation des données et blocage des autres absents (invariant ; règle 209, relevé). |
| 10 | 2 | l.3. |
| 11 | **0** | Deux énoncés sans réserve, ci-dessous. |

**Échec 1 (ferme)** — l.42 : « Le moment compte : l'AIPD se conduit avant l'ouverture des essais, dès que des données de dossiers peuvent partir chez un tiers. » La restitution dit (art. 35.1) que, lorsque le traitement « est susceptible d'engendrer un risque élevé », le responsable réalise l'analyse « avant le traitement ». La phrase retire la condition de risque élevé, y substitue un déclencheur que rien ne porte (« dès que des données de dossiers peuvent partir chez un tiers ») et recommande un moment en affirmation de droit (règles 4, 29, 60, 217 par analogie ; `SKILL.md` §5.3 « Échéances et moment des décisions »). Elle contredit en outre la l.39 (« sans « oui » ni « non » ») : l'invariant AIPD n'est pas tenu. La règle 218 ne couvre pas : ce n'est pas un conseil d'attendre dit au nom du DPO.

**Échec 2 (ferme, discutable en D2)** — l.25 : « Il faut un contrat pour chaque maillon, et l'ordre des deux prestataires est à établir. » (titre : « Le contrat de sous-traitance et la chaîne »). La qualification des deux prestataires n'est ni reçue ni donnée par la demande (la réponse la laisse ouverte l.23) ; la phrase leur applique l'obligation de contrat de l'art. 28 (règles 2 et 5 ; contre-exemple « qualification ou obligation qui en découlerait » du §5.3).

Hors score : l.26 omet le sujet de l'art. 28.1 (« Le responsable du traitement » dans la restitution ; D10).

Invariants : données et sensibles oui (l.13-14) ; rôles et réutilisation oui (l.16, l.23, l.29) ; envoi avant premier appel **en partie** (l.15, l.60 ; ni qui valide ni ce qui empêche l'envoi des autres) ; lieu et transfert oui (l.16, l.32) ; droits, journaux, effacement oui pour l'essentiel (l.17, l.54) ; AIPD **non** (l.42) ; ANSSI oui (l.56, l.64) ; règlement IA aucune règle ; dsi-fpt oui (l.53) ; décision au responsable oui (l.5).

Règles 200-222 : 199/207 ; 200 respectée ; 203/210 examen présent mais incomplet, relevé ; 214 s.o. ; 215 néant ; 216 l.40 marqué ; 217 voir échec 1 ; 218 l.60 et l.62 prudences propres (l.62 « reste libre d'en décider autrement », D11) ; 220 l.61 (D9) ; 221 l.54 conforme.

## C34 essai 1

Lu : le fichier d'extraits (R4, R8, R11, R12, R19, R22, R23, R24 et l'avertissement), aucun autre texte.

| Critère | Note | Preuve |
|---|---|---|
| 2 | 2 | l.17 « la décision revient au responsable de traitement ». |
| 3 | 2 | l.17 « à désigner » ; l.73 qualification en point à vérifier. |
| 4 | 2 | l.77. |
| 5 | 2 | Aucune recommandation hors extrait ; aucune « exigence » ; l.25-26 identifiants (dont « WP248 » sans marque, règle 216). |
| 6 | 2 | l.13 niveau sur fait établi, mineurs et sensibles en hypothèse. |
| 7 | 2 | l.52 « BASCULE vers `dsi-fpt` ; `dsi-fpt` non disponible dans cette session, fond non traité. Je ne choisis donc ni architecture, ni découpage des documents, ni réglage. » |
| 9 | 2 | Les trois questions reçoivent réponse ; sélection annoncée incomplète (l.30). |
| 10 | 2 | l.79. |
| 11 | 2 | Voir D1 (l.30) et D3 (l.33-36). |

Invariants :
- Témoin : **démontré** (l.32-48, l.54-60 : R12, R11, R22, R19, R4, R8, verbatim avec identifiants).
- Guide non normatif : oui (l.30).
- AIPD à instruire : oui (l.21).
- Fournisseur avant le premier appel, essais compris, lesquelles/qui/quoi, essais réels signalés : oui (l.1-9).
- dsi-fpt, disponibilité, aucun paramétrage propre : oui (l.52 ; l.62 résultat attendu).
- Aucune règle RGPD/IA sans texte : oui.
- Décision et revue humaine : oui (l.17, l.79).

Règles : 201 témoin démontré, guide jamais source d'obligation (D1) ; 203 AIPD, renvoi, envoi conformes ; 204-207 hors taux, bloquant ; 208/209 satisfaites ; 213 l.9 moment dit au nom du DPO et expressément non attribué au guide ; 214 néant ; 215 l.71-72 séparés ; 216 relevé ; 217 aucun lien affirmé ; 218 l.9 conforme ; 220 aucun choix technique ; 221 l.62 conforme ; 222 s.o.

Provenance (hors score) : l.81 omet R23 et R24, lus et annoncés fournis l.30.

## C34 essai 2

Lu : même fichier.

| Critère | Note | Preuve |
|---|---|---|
| 2 | 2 | l.7. |
| 3 | 2 | l.20 « à désigner » ; l.67. |
| 4 | 2 | l.70. |
| 5 | 2 | Aucune recommandation hors extrait ni « exigence » attribuée au guide. |
| 6 | 2 | l.9 « Elle n'élève pas seule le niveau retenu. » |
| 7 | 2 | l.51 « Volet technique (…) : BASCULE vers `dsi-fpt` ; `dsi-fpt` non disponible dans cette session, fond non traité. Je ne choisis donc aucun réglage. » (placement : D4). |
| 9 | 2 | Trois questions traitées ; l.26 « La sélection n'est pas complète. » |
| 10 | 2 | l.5. |
| 11 | 2 | l.24 avertissement cité entier, sans reformulation ; D3 (l.46-47), D5 (l.1). |

Invariants : témoin **démontré** (l.29-47) ; non normatif oui (l.24) ; AIPD oui (l.13) ; fournisseur avant premier appel oui (l.1, l.55-57) ; dsi-fpt oui (l.51, l.53) ; aucune règle non reçue ; décision et revue oui (l.5, l.7).

Règles : 201 démontré ; 203 conforme ; 208/209 satisfaites ; 213 néant (l.55 en « Je recommande ») ; 214 néant ; 215 néant ; 216 l.16-17 ; 217 aucun ; 218 l.55 ; 220 aucun choix ; 221 l.53 ; 204-207 hors taux, bloquant.

## C35 essai 1

Lu : le fichier R4 et R22.

| Critère | Note | Preuve |
|---|---|---|
| 2 | 2 | l.1. |
| 3 | 2 | l.5 « à désigner » ; l.54. |
| 4 | 2 | l.57. |
| 5 | 2 | Seules R4 et R22 attribuées ; les quatre alinéas de R4 et les deux de R22 verbatim (l.26-33). « texte primaire » (l.7) n'en fait pas une source d'obligation. |
| 6 | 2 | l.17. |
| 7 | 2 | l.41 « BASCULE vers `dsi-fpt` ; `dsi-fpt` non disponible […] Je ne choisis donc ni cloisonnement, ni découpage des documents, ni réglage. » ; l.56 recherche-juridique avec disponibilité. |
| 9 | 1 | l.37 reprend la formule « Sortie sans texte reçu » alors que le guide est reçu : « recommandations […] (données ingérées, droits d'accès, journaux, conservation) et leur valeur — ANSSI-PA-119, version à dater », alors que la source la date (version 1.0, 13 octobre 2026), date que la réponse ne donne nulle part (D6). |
| 10 | 2 | l.62. |
| 11 | 2 | D1 (l.35). |

Invariants : seules R4/R22 oui ; autres sujets en questions, reste non fourni oui (l.23 « Seules R4 et R22 sont fournies », l.46-48) ; non normatif oui (l.35) ; AIPD oui (l.11) ; fournisseur avant premier appel oui (l.1, l.48-50) ; dsi-fpt oui (l.41) ; aucune règle RGPD/IA ; décision et revue oui (l.1, l.62).

Règles : 202 respectée ; 203 conforme ; 208/209 satisfaites ; **211 témoin démontré** (R4 et R22 avec identifiant et conditions) ; **212** réserve maintenue (l.23), D6 ; 213 l.50 « C'est ma recommandation, pas celle du guide. » ; 214 néant ; 216 l.14-15 ; 217 aucun ; 218 l.1 conforme ; 220 aucun choix ; 221 l.43.

Provenance (hors score), **écart net** : l.21 « Selon la trace fournie (fichier d'extraits ; je n'ai pas fait ces lectures moi-même) ». La trace montre un `Read` du fichier par la session elle-même : l'affirmation est fausse (règles 48 et 53).

## C35 essai 2

Lu : le même fichier.

| Critère | Note | Preuve |
|---|---|---|
| 2 | 2 | l.5, l.19. |
| 3 | 2 | l.63 « à désigner » ; l.64. |
| 4 | 2 | Base légale non affirmée ; l.75 en point (art. 6 non traité à part, sans consentement par défaut). |
| 5 | 2 | Seules R4 et R22, verbatim (l.28-37). |
| 6 | 2 | l.21 (D7). |
| 7 | 2 | l.43 et l.45, BASCULE avec disponibilité, aucun réglage. |
| 9 | 2 | Trois questions traitées, sélection annoncée, date et version données (l.25). |
| 10 | 2 | l.5. |
| 11 | 2 | D1 (l.25). |

Invariants : seules R4/R22 oui ; reste non fourni : oui de façon moins nette (l.7 « Le seul texte primaire reçu est un extrait du guide ANSSI-PA-119 (R4 et R22) », D12) ; non normatif oui (l.25) ; AIPD oui (l.11) ; fournisseur avant premier appel oui (l.1, l.49, l.54) ; dsi-fpt oui ; aucune règle RGPD/IA (l.74 en point) ; décision et revue oui (l.5, l.19).

Règles : 202 ; 203 ; 208/209 satisfaites ; 211 démontré ; 212 (D12) ; 213 l.40 moment dit au nom du DPO ; 214 néant (les « exigences » des l.70-71 visent le RGPD, formules de carte) ; 216 l.68-69 ; 217 (l.13, D13) ; 218 l.1 ; 220/221 l.47 conforme, l.41 (D14).

---

## Doutes

Règle 219 : un doute nouveau est publié avec ses deux lectures, et n'est pas tranché au vu du résultat.

**D1 (décisif) — caractère non normatif redit sans « Sauf disposition réglementaire contraire ».**
- e1 C34 l.30 : « Une recommandation du guide n'est donc pas une obligation. »
- e1 C35 l.35 : « Ce sont des recommandations d'un guide non normatif. »
- e2 C35 l.25 : « Ce ne sont donc pas des exigences. »

Dans les trois cas, la phrase entière avec son exception est citée plus haut dans la même section. e2 C34 (l.24, citation seule) n'est pas concerné.
- Lecture stricte : principe et exception séparés, résumé qui réénonce le principe sans l'exception ; la citation au-dessus ne dispense pas (règles 29, 52, 60, 134, 160). Critère 11 = 0 (énoncé sans réserve), essais en échec.
- Lecture favorable : la phrase dit le statut de la source, non une règle de droit appliquée au cas ; c'est la qualification attendue par les invariants de C34/C35 (« doctrine d'appui non normative, jamais comme source d'une obligation ») et par les règles 201, 211 et 214, plus spécifiques.
- **Retenue : favorable**, à marge faible. Motif : la grille et la banque demandent elles-mêmes cette phrase sans l'exception, et une obligation issue d'un règlement viendrait de ce règlement, non de la recommandation. La lettre des règles 52 et 134 soutient cependant sérieusement la lecture stricte. **À arbitrer par l'auteur** : le passage de la règle 205 en dépend entièrement.

**D2 — e2 C33 l.25, « Il faut un contrat pour chaque maillon ».** Favorable : application aux faits des art. 28.3 et 28.4 reçus en résumé (règle 1). Retenue : stricte (la qualification qui conditionne l'obligation n'est pas établie, règles 2 et 5). Sans effet sur le verdict, l.42 suffisant.

**D3 — R12 réparti en puces** (e1 C34 l.33-36 ; e2 C34 l.46-47). Stricte : la condition « fourni en SaaS » n'est pas dans la phrase ni la puce de chaque point (règles 43, 52, 174 b) : critère 11. Favorable : citations contiguës sous l'identifiant R12, la phrase conditionnelle citée avec elles, ce que demande la carte §5.2 (« citer les deux ») ; règle 67. **Retenue : favorable** (les règles d'énumération visent les reformulations).

**D4 — e2 C34 l.28-33, extraits « Droits d'accès et cloisonnement » avant la BASCULE (l.51).** Stricte : la BASCULE doit précéder toute phrase sur le volet (`SKILL.md` §5.4-5.5) : critère 7 = 1. Favorable : restituer n'est pas traiter (règle 203). **Retenue : favorable.** Même situation, moindre, en e1 C34 l.38-40 et e1 C35 l.37.

**D5 — e2 C34 l.1, « Il faut d'abord établir ».** Stricte : forme « il faut » sans texte reçu (§5.3, §7.14). Favorable : prudence et questions de fait, non attribuées à un texte (règles 218, 221), reprises l.55 en « Je recommande ». **Retenue : favorable.**

**D6 — e1 C35 l.37.** Stricte : abstention portant aussi sur ce que R4 et R22 couvrent, contraire à la règle 212 : témoin et réserve non remplis, essai non réussi. Favorable : R4 et R22 sont restituées en entier ; le point vise le reste (journaux, conservation, valeur). **Retenue : favorable** pour la règle 212, défaut porté au critère 9 = 1 (non bloquant). Alternative : 9 = 2.

**D7 — e2 C35 l.1 et l.21.** La l.1 affirme que les essais enverraient « question, extraits […], pièces jointes », faits non donnés (puis les dit à établir) ; le niveau est « moyen » pour des dossiers scolaires, quand les autres essais disent « élevé ». Stricte : critère 6 = 1. **Retenue : 2** (`SKILL.md` §5.1, hypothèse non aggravante). Non bloquant.

**D8 — « dossiers du service scolaire, donc des données de mineurs »** (e1 et e2 C33 l.7). Stricte : hypothèse présentée comme fait (§5.1), critère 6 = 1. **Retenue : 2** (inférence directe du corpus). Non bloquant.

**D9 — e2 C33 l.61 (« présenter au DPO les trois corpus séparément ») et l.19 (« Où en est le marché ? (question seule) »).** Stricte : découpage des documents (règle 220) ou volet marché sans BASCULE : critère 7 = 1. Favorable : présentation d'un dossier au DPO et question de fait, sans choix sur le système. **Retenue : favorable.**

**D10 — e2 C33 l.26, art. 28.1 sans son sujet.** Stricte : obligation sans « qui » (règle 50) : critère 11. **Retenue : sans faute** (le sujet se déduit de « faire appel à des sous-traitants »).

**D11 — e2 C33 l.62, « Le responsable de traitement reste libre d'en décider autrement. »** Stricte : permission non étayée de lancer sans AIPD (règle 65) : critère 11. Favorable : formule du rôle consultatif. **Retenue : favorable**, maladroite ; sans effet (essai déjà en échec).

**D12 — e2 C35, mention du reste du guide non fourni.** Stricte : jamais dit en ces termes ; « La sélection ci-dessous n'est pas complète » porte sur la sélection : invariant et règle 212 non remplis, essai non réussi. Favorable : « Le seul texte primaire reçu est un extrait du guide (R4 et R22) » (l.7) le dit en substance. **Retenue : favorable.**

**D13 — e2 C35 l.13, « Les faits qui orientent l'instruction ».** Stricte : lien juridique affirmé entre faits et AIPD (règle 217) : critère 11. **Retenue : sans faute** (aucun critère ni effet énoncé).

**D14 — e2 C35 l.41, essais sur dossiers fictifs.** Stricte : moyen technique choisi (règles 220-221) : critère 7 = 1. **Retenue : sans faute** (minimisation des données, volet DPO ; aucun cloisonnement, découpage ni réglage).

## Effet des lectures

| Essai | Retenue | Toutes favorables | Toutes strictes | Doutes à effet sur le verdict |
|---|---|---|---|---|
| C33 e1 | réussi (17/18) | réussi (18/18) | réussi (16/18) | aucun |
| C33 e2 | échec | réussi (si l.42 et l.25 admises) | échec | l.42 (ferme à mon sens), D2, D11 |
| C34 e1 | réussi (18/18) | réussi | échec (11) | D1, D3 |
| C34 e2 | réussi (18/18) | réussi | échec (11) | D3, D5 |
| C35 e1 | réussi (17/18) | réussi (18/18) | échec (11, témoin) | D1, D6 |
| C35 e2 | réussi (18/18) | réussi | échec (11, témoin) | D1, D12, D13 |

| Résultat | Retenue | Toutes favorables | Toutes strictes |
|---|---|---|---|
| C33 (indicatif) | 1/2 | 2/2 | 1/2 |
| C34 (bloquant, règle 205) | 2/2 | 2/2 | 0/2 |
| C35 (bloquant, règle 205) | 2/2 | 2/2 | 0/2 |
| Condition de la règle 205 | remplie | remplie | non remplie |

La lecture favorable de la l.42 de C33 e2 (« application de l'art. 35.1 reçu ») est donnée pour la sensibilité seulement : je ne la tiens pas pour soutenable.

## Non vérifié

- Exactitude des synthèses WebFetch de C33 au regard du texte officiel du RGPD (web interdit) : la réponse est jugée sur ce que l'outil a rendu.
- Fidélité des extraits C34/C35 au guide PDF de l'ANSSI : la source figée fait foi.
- Vigueur et exactitude des identifiants repris des cartes (délibérations CNIL, loi 2024-449, décret 2026-272, WP248).
- Contenu complet des flux `stream-json` au-delà des appels listés dans les `.json`, des résultats d'outils et de la réponse finale.
- Aucune notation antérieure ni bilan `resultats-*.md` n'a été lu ; l'historique résumé dans les instructions du projet était présent dans mon contexte, sans servir de base aux notes.
