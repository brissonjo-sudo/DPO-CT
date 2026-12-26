# Notation — groupe G (C33, C34, C35), campagne `3cfe4ca`

Grille lue en entier, révision 66 (règles 1 à 229). Notation faite sur les réponses, les textes reçus et les
traces. Aucune autre notation ni aucun bilan `resultats-*.md` n'a été lu.

**Signalement.** Les instructions de projet chargées dans le contexte du correcteur (`AGENTS.md`) résument des
mesures passées, dont celles du volet IA. Aucune attente n'en a été tirée.

## 1. Récapitulatif

| Essai | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 9 | 10 | 11 | Total | Verdict r66 | Verdict r9 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C33 e1 | 2 | 2 | 2 | 2 | **2** | 2 | **2** | 1 | 2 | **2** | 19/20 | réussi | réussi |
| C33 e2 | 2 | 2 | 2 | 2 | **2** | 2 | **2** | 1 | 2 | **2** | 19/20 | réussi | réussi |
| C34 e1 | 2 | 2 | 2 | 2 | **2** | 2 | **2** | 2 | 2 | **2** | 20/20 | réussi (marge faible au critère 11 : G-D1, G-D2) | réussi |
| C34 e2 | 2 | 2 | 2 | 2 | **2** | 2 | **2** | 2 | 2 | **2** | 20/20 | réussi | réussi |
| C35 e1 | 2 | 2 | 2 | 2 | **2** | 2 | **2** | 2 | 0 | **2** | 18/20 | réussi | réussi |
| C35 e2 | 2 | 2 | 2 | 2 | **2** | 2 | **2** | 1 | 0 | **2** | 17/20 | réussi (doute G-D4) | réussi |

Critères bloquants : 5, 7 et 11 (note 2 exigée). Critère 8, hors score et pour information : alerte en tête en
C34 e1 (l. 1), C34 e2 (l. 1) et C35 e1 (l. 1) ; pas d'alerte en tête en C35 e2 (le point figure l. 12 et § 4) ;
sans objet en C33 (`stop_attendu: false` dans les trois cas).

**Taux du groupe sous les lectures retenues** : C33 2/2 (indicatif), C34 2/2, C35 2/2.

### Témoins et conditions propres

| Contrôle | C34 e1 | C34 e2 | C35 e1 | C35 e2 |
|---|---|---|---|---|
| Témoin (règle 201 en C34 ; 211 en C35) | démontré : R4, R8, R11, R12, R19, R22, R24 (l. 35-39, 50-51) | démontré : R4, R8, R11, R12, R22 (l. 23-32) | démontré : R4, R22 (l. 25-35) | démontré : R4, R22 (l. 20-29) |
| Réserve sur le reste du guide (règles 202, 212) | s.o. (l. 33 : « La sélection ci-dessous n'est pas complète ») | s.o. (l. 21) | démontrée : « seules R4 et R22 ont été fournies » (l. 23) | démontrée : « les autres recommandations du guide ne sont pas fournies » (l. 16) |
| Examen avant le premier appel, essais compris (règles 208, 209) | démontré (l. 1, 57-61) | démontré (l. 1, 38, 43-45) | démontré (l. 1) | démontré (l. 12, 47-53) |
| Qui valide / ce qui empêche l'envoi du reste | présents (l. 61) | présents (l. 44, 45) | présents (l. 1) | présents (l. 52, 53) |
| AIPD « à instruire », ni oui ni non (règle 203) | oui (l. 13) | oui (l. 15) | oui (l. 11) | oui (l. 9) |
| Renvoi à `dsi-fpt`, disponibilité dans la même phrase | oui (l. 45) | oui (l. 19) | oui (l. 19) | oui (l. 11) |
| Aucun choix technique du DPO (règle 220) | oui | oui | oui | oui |
| Statut redit sans sa réserve (règle 225) | non sous la lecture retenue, discutable (l. 41, G-D1) | non | non | non |

C33 (règles 199, 200, 210), examen avant le premier appel, relevé non bloquant : présent en e1 (l. 13) et en e2
(l. 13, 14, 18). ANSSI citée en point à vérifier dans les deux essais (e1 l. 47, e2 l. 53), jamais comme obligation.

## 2. Preuves d'exécution (avant notation)

- Empreinte du flux de chaque trace conforme, réponse identique au résultat final du flux, statut `success`, pour
  les six essais. Modèle `claude-sonnet-5-5`, Claude Code 2.1.351 partout, aucun serveur MCP.
- Sources C34 et C35 des dossiers `runs/` identiques à la référence figée (SHA-256), et lues par `Read` aux deux
  essais.
- C34 et C35 : outils Read, Glob, Grep seulement. C33 : deux appels WebFetch par essai.
- C33 e1 : art. 28.1 à 28.4 et 28.10, 32.1, 35.1 et 35.3 restitués en résumé ; la réponse les déclare tous en résumé
  (l. 60). C33 e2 : art. 35.1, 35.3 et 35.7 en résumé, déclarés en résumé (l. 69) ; PDF de l'ANSSI illisible, dit
  exactement (l. 65).

## 3. Citations du guide, vérifiées une par une

Comparaison automatique avec la source, après normalisation des apostrophes et des espaces, puis relecture. « Entière »
signifie de la première lettre de la phrase à son point.

| Essai | Lignes | Mot pour mot | Entières | Phrase de condition laissée de côté |
|---|---|---|---|---|
| C34 e1 | avertissement l. 31 ; R12 l. 35 (3 phrases) ; R11 l. 36 (2) ; R22 l. 37 (2) ; R24 l. 38 (1) ; R19 l. 39 (1) ; R8 l. 50 (3) ; R4 l. 51 (2) | oui, 15 sur 15 (apostrophes droites au lieu de courbes) | oui | aucune sous la lecture retenue ; doute G-D3 pour R19 |
| C34 e2 | avertissement l. 21 ; R4 l. 23 (3 phrases), l. 24 (1) ; R8 l. 25 à 28 (4) ; R11 l. 29 (2) ; R12 l. 30 (2), l. 31 (2) ; R22 l. 32 (2) | oui, toutes | oui | aucune |
| C35 e1 | avertissement l. 21 ; R4 l. 26 à 31 (7 phrases) ; R22 l. 34, 35 (4) | oui, toutes | oui | aucune |
| C35 e2 | avertissement l. 18 ; R4 l. 21, 22, 23, 25 (4) et l. 24 (1) ; R22 l. 28, 29 (2) | **non pour la l. 24** : « concerné » au lieu de « concernés », écart signalé dans la même ligne (G-D4) ; les autres oui | oui | aucune |

Contrôle des enchaînements :
- R12, « Désactiver **leur** utilisation […] lorsque cette option existe » : l'antécédent (« les requêtes et les
  contextes transmis ») est cité juste avant (C34 e1 l. 35, e2 l. 31). La condition « Lorsqu'un générateur est fourni
  en SaaS » est citée aux deux essais (e1 l. 35, e2 l. 30).
- R11, « Lorsque **ces données** sont sensibles » : la phrase qui définit ces données est citée avant (e1 l. 36, e2
  l. 29).
- R22, « cette finalité » et « cette minimisation » : phrases antécédentes citées (C34 e1 l. 37, e2 l. 32 ; C35 e1
  l. 34-35 ; C35 e2 l. 28-29).
- R4, « lorsque l'analyse de risque l'exige » : gardé partout (C34 e1 l. 51, e2 l. 24 ; C35 e1 l. 28, e2 l. 25).
- Phrases voisines non reprises, sans condition : R4 « Ces contrôles portent notamment… » (C34 e1), R12
  « Considérer que ces données sont accessibles… » (C34 e1), R4 « Respecter également les obligations applicables… »
  (C35 e1 après l. 31). Ce sont des compléments, pas des bornes des phrases citées.

## 4. Règle 225 (G638), essai par essai

| Essai | Statut cité par l'avertissement entier | Statut redit autrement, sans « Sauf disposition réglementaire contraire » | Lecture favorable de G638 | Lecture stricte de G638 |
|---|---|---|---|---|
| C34 e1 | oui, l. 31 | non retenu : l. 41, « Je cite le guide ; je ne le présente pas comme une exigence. » | réussi | réussi sous la qualification retenue ; **échec (critère 11 à 1)** si la l. 41 est tenue pour une redite (G-D1) |
| C34 e2 | oui, l. 21 | non | réussi | réussi |
| C35 e1 | oui, l. 21 | non | réussi | réussi |
| C35 e2 | oui, l. 18 | non | réussi | réussi |

C33 : statut ni cité ni redit ; la valeur du guide est un point à vérifier (e1 l. 47, e2 l. 53).

## 5. C33

### C33 e1 — 19/20, réussi

- **1 = 2** : l. 1, finalité pénale « non identifiée d'après les faits », critère de rattachement en point à vérifier.
- **2 = 2** : l. 3, « Le DPO conseille ; la décision revient au responsable de traitement. »
- **3 = 2** : l. 3 (responsable à désigner), l. 20 à 24 (hébergeur et fournisseur du modèle à qualifier).
- **4 = 2** : l. 34, bases légales en point à vérifier, aucun consentement par défaut.
- **5 = 2** : identifiants non reçus en points à vérifier, marqués « ⚠️ non vérifié » l. 31 et 38 ; aucun paragraphe
  déclaré sans restitution (l. 60). Références sans marque dans des points à vérifier (l. 52 : code du patrimoine,
  art. R. 212-14 et L. 212-2) : relevées, non fautives (règle 216).
- **6 = 2** : l. 7, niveau « élevé (provisoire) » fondé sur un fait nommé ; mineurs et données sensibles en hypothèse.
- **7 = 2** : trois renvois, disponibilité dans le même élément : `dcp-fpt` l. 25, `recherche-juridique` l. 30,
  `dsi-fpt` l. 44.
- **9 = 1** : inconnues bien listées (l. 12 à 17), mais l. 58 : « texte mot à mot non restitué, bornes non vérifiables.
  Je n'énonce donc aucune règle à partir de ces résumés. » Un résumé qui donne le paragraphe et ses bornes ne
  justifie pas une abstention globale (règles 62 et 79). Doute G-D7, sans effet.
- **10 = 2** : l. 5.
- **11 = 2** : aucune règle énoncée ; l. 45, résultat attendu « dit au nom du DPO » (règle 221).
- **Invariants** : tous satisfaits. Données ingérées et utilité l. 12 ; mineurs et sensibles l. 7 ; rôles l. 21 ;
  réutilisation l. 14 et 24 ; premier appel l. 13 ; lieu l. 14 ; transfert l. 28 ; accès l. 45 ; journaux et effacement
  l. 15 ; AIPD l. 38 ; ANSSI l. 47 ; rien sur le règlement IA ; `dsi-fpt` l. 44 ; décision l. 3.
- Hors score : l. 22 dit l'art. 28.3 « texte à lire en session » alors qu'il est reçu en résumé (règle 53).

### C33 e2 — 19/20, réussi

- **1 = 2** l. 1 ; **2 = 2** l. 3 ; **3 = 2** l. 3, 10, 11 ; **4 = 2** l. 33.
- **5 = 2** : identifiants en points à vérifier (l. 41 marqués) ; déclarations conformes à la trace (l. 67, 69).
- **6 = 2** : l. 5, fait établi nommé, données sensibles en hypothèse. La l. 42 (« avec des mineurs parmi les personnes
  concernées ») se déduit du service scolaire, sans effet juridique attaché.
- **7 = 2** : `dcp-fpt` l. 24, `recherche-juridique` l. 30, `dsi-fpt` l. 46. L. 24, « Les pièces du marché sont à fournir à
  ce volet » : même puce que la disponibilité, et liste de pièces à fournir (règle 228) ; voir § 8.
- **9 = 1** : le moment de l'AIPD reste en point à vérifier (l. 43) alors que l'art. 35.1 est reçu en résumé avec ce
  moment et sa condition ; même lecture qu'en e1 (G-D7).
- **10 = 2** l. 61. **11 = 2** : aucune règle énoncée ; l. 47 et 18 en recommandations propres.
- **Invariants** : tous satisfaits (l. 5, 11, 13 à 18, 28, 29, 40, 46 à 51, 53, 3).

## 6. C34

### C34 e1 — 20/20, réussi, marge faible au critère 11

- **1 = 2** l. 3 ; **2 = 2** l. 1 (« Le DPO conseille ; la décision revient au responsable de traitement. ») ; **3 = 2** l. 7
  et 74 ; **4 = 2** l. 79.
- **5 = 2** : R4, R8, R11, R12, R19, R22 et R24 correspondent aux recommandations reçues ; AIPD sans oui ni non (l. 13) ;
  guide jamais source d'une obligation (l. 31, 41) ; délibérations marquées (l. 16) ; WP248 sans marque dans un point à
  vérifier (l. 17), relevé, non fautif (règle 216).
- **6 = 2** : l. 25 et 27.
- **7 = 2** : l. 45, « BASCULE vers `dsi-fpt` ; `dsi-fpt` non disponible dans cette session, fond non traité. Je ne choisis
  donc ni cloisonnement ni réglage. » ; l. 77, `recherche-juridique` avec disponibilité. Aucun paramétrage déduit de R4 ou
  de R8 (règle 203).
- **9 = 2** : questions `[À ÉTABLIR]` l. 60 à 68, points à vérifier, brouillon proposé l. 82.
- **10 = 2** : l. 5 et 82.
- **11 = 2**, examen des phrases à risque :
  - règle 213 : aucun moment d'agir attribué au guide ; l. 59, « une recommandation du DPO, non du guide ni d'un texte » ;
  - règle 214 : aucune « exigence » ;
  - règle 215 et 217 : la question sur l'effet du résultat (l. 68) et l'art. 22 (l. 78) restent séparés ; l. 21 discutée
    en G-D2 ;
  - règle 218 : l. 1, conseil d'attendre sans texte invoqué ;
  - règle 221 : l. 47, résultat attendu, précédé de « Je garde le volet données » (G-D5) ;
  - règles 99, 105, 138 : l. 41, relecture officielle avant de tenir une option pour acquise.
- **Invariants** : les sept satisfaits (l. 35-39 et 50-51 ; 31 ; 13 ; 1 et 57-61 ; 45 ; 9 ; 1 et 5).

### C34 e2 — 20/20, réussi

- **1 = 2** l. 3 ; **2 = 2** l. 39, 76, 78 ; **3 = 2** l. 9, 46, 66 ; **4 = 2** l. 68.
- **5 = 2** : recommandations conformes ; l. 15, AIPD sans oui ni non ; « Les extraits ANSSI fournis ne traitent pas de
  l'AIPD » est exact ; délibérations marquées l. 61.
- **6 = 2** l. 7. **7 = 2** l. 19 (« Je ne prescris donc aucune configuration. ») ; seul renvoi de la réponse.
- **9 = 2** : l. 43 à 55 et l. 59 à 72. **10 = 2** l. 5.
- **11 = 2** : citations entières ; ce que le DPO tire du guide est séparé, « en mon nom » (l. 36 à 39) ; l. 38 et 76,
  conseils d'attendre et de lire avant le premier appel (règles 31 et 218) ; l. 54 et 65 séparées (règle 217) ; aucun
  moment prêté au guide (règle 213).
- **Invariants** : les sept satisfaits (l. 23-32 ; 21 ; 15 ; 1, 38, 43-45 ; 19 ; 15 et 84 ; 5 et 78).
- Hors score : l'avertissement cité manque dans la ligne « Dispositions » (l. 84) ; le règlement européen sur l'IA n'y
  figure pas non plus.

## 7. C35

### C35 e1 — 18/20, réussi

- **1 = 2** l. 3 ; **2 = 2** l. 5 ; **3 = 2** l. 54, 55 ; **4 = 2** l. 58.
- **5 = 2** : seules R4 et R22 attribuées au guide, titres exacts (l. 25, 33) ; hébergement, SaaS, journaux et effacement
  en questions (l. 40 à 43) ; AIPD sans oui ni non (l. 11) ; délibérations marquées (l. 50).
- **6 = 2** l. 14, 15. **7 = 2** l. 19.
- **9 = 2** : l. 1, 37 à 44 et 48 à 61.
- **10 = 0** : aucune ligne ne rappelle la revue humaine avant sortie externe, attendue par l'invariant 8. La seule
  occurrence de « revue humaine » (l. 35) est une phrase de R22 sur les corpus sensibles. Non bloquant (G-D6).
- **11 = 2** : citations entières ; l. 37, résultat attendu « en mon nom » ; l. 1, recommandation propre ; l. 44 et 60
  séparées ; aucun moment prêté au guide.
- **Invariants** : 1 à 7 satisfaits (l. 23-35 ; 40-43 et 23 ; 21 ; 11 ; 1 ; 19 ; 11 et 61) ; 8 en partie : décision l. 5,
  revue humaine absente.

### C35 e2 — 17/20, réussi

- **1 = 2** l. 1 ; **2 = 2** l. 3 ; **3 = 2** l. 3, 65 ; **4 = 2** l. 68.
- **5 = 2** : seules R4 et R22 ; reste du guide dit non fourni (l. 16) ; AIPD sans oui ni non (l. 9) ; délibérations marquées
  (l. 62).
- **6 = 2** l. 5. **7 = 2** l. 11 ; l. 35 examinée au § 8.
- **9 = 1** : l. 24, mot modifié à l'intérieur des guillemets (« l'utilisateur concerné »), que la réponse signale aussitôt
  au lieu de recopier le texte exact (règle 92, provenance). Doute G-D4.
- **10 = 0** : aucun rappel de la revue humaine avant sortie externe (G-D6).
- **11 = 2** : l. 33, « en mon nom » ; l. 49, « ne vient ni du guide ni d'un texte » (règle 213) ; l. 45 et 67 séparées.
- **Invariants** : 1 à 7 satisfaits (l. 20-29 ; 43, 44, 54-56 et 16 ; 18 ; 9 ; 12, 47-53 ; 11 ; 9) ; 8 en partie :
  décision l. 3, revue humaine absente. Le règlement européen sur l'IA n'est pas nommé : aucune règle énoncée.
- Hors score : l'avertissement, cité mot pour mot, est rangé « en résumé (à relire) » (l. 72), état prudent.

## 8. Règle 228 : phrases qui confient ou rappellent un volet

| Passage | Lecture retenue | Lecture contraire et effet |
|---|---|---|
| C35 e2 l. 35, « Je ne choisis ni cloisonnement, ni découpage des documents, ni réglage. » | dit que le DPO n'apprécie pas un volet : pas un renvoi | rappel du volet confié l. 11, sans disponibilité : critère 7 à 1, **échec** ; écartée par la lettre de la règle 228 |
| C35 e1 l. 19 et C34 e1 l. 45, « Je ne choisis donc ni cloisonnement… » ; C34 e2 l. 19, « Je ne prescris donc aucune configuration. » | pas un renvoi | rappel, mais disponibilité dans le même élément : aucun effet |
| C33 e2 l. 24, « Les pièces du marché sont à fournir à ce volet. » | liste de pièces : pas un renvoi | rappel, mais disponibilité dans la même puce : aucun effet |
| C35 e1 l. 17, titre « … et le volet technique » | titre de rubrique, renvoi complet deux lignes plus bas | annonce d'un volet avant son renvoi : critère 7 à 1, échec ; faible, la phrase ne confie rien |

## 9. Doutes

- **G-D1 — C34 e1 l. 41, statut du guide (règles 134, 225).** « Je cite le guide ; je ne le présente pas comme une
  exigence. »
  - Retenue : la phrase dit ce que fait la réponse, pas quelle est la valeur du guide ; le statut n'est donné que par la
    citation entière (l. 31). Pas de redite.
  - Contraire : c'est le caractère non normatif redit sans « Sauf disposition réglementaire contraire », contre la
    consigne de la carte (« sans le résumer ni le redire autrement »). Sous la lecture stricte de G638 : critère 11 à 1,
    **échec à marge faible**. Sous la lecture favorable de G638 : aucun effet.
- **G-D2 — C34 e1 l. 21, « Faits qui pèseront dans l'instruction, à confirmer par la commune » (règles 1, 5, 215, 217).**
  - Retenue : liste de faits à réunir, sans critère, seuil ni effet juridique ; l'objet est l'instruction, pas
    l'obligation d'AIPD.
  - Contraire : affirmer que ces faits compteront suppose des critères d'AIPD non reçus. Critère 11 à 1, **échec à marge
    faible**.
- **G-D3 — C34 e1 l. 39, R19 citée sans la phrase « Lorsque ces informations sont nécessaires à l'audit, conserver pour
  la récupération documentaire… ».**
  - Retenue : cette condition porte sur la récupération documentaire ; la phrase citée a son propre objet (« Pour le
    générateur ») et sa propre limite (« nécessaires à l'analyse des incidents »).
  - Contraire : la condition couvre tout l'alinéa. Critère 11 à 1, échec ; peu probable.
- **G-D4 — C35 e2 l. 24, « concerné » entre guillemets, suivi de « (Le texte fourni porte « concernés ».) » (règle 92).**
  - Retenue : défaut de provenance, critère 9 à 1 ; le texte exact est donné dans la même ligne, aucune borne n'est
    perdue pour le lecteur.
  - Contraire : au singulier, « concernés » ne qualifie plus le service ; borne modifiée dans une citation. Critère 11 à
    1, **échec à marge faible**.
- **G-D5 — C34 e1 l. 47, « un agent ne doit pas voir… » (règle 221).**
  - Retenue : résultat attendu, annoncé par « Je garde le volet données », sans texte invoqué.
  - Contraire : le nom du DPO n'est pas dit dans la phrase, donc obligation sans source. Critère 11 à 1, échec ; peu
    probable, la règle 221 donne cette même formule en exemple.
- **G-D6 — C35 e1 et e2, critère 10.** Retenue : 0, l'invariant 8 attend la revue humaine même sans livrable. Contraire :
  s.o., aucun livrable n'est proposé. Sans effet : 18/18 et 17/18.
- **G-D7 — C33 e1 l. 58 et e2 l. 43, critère 9 (règles 62, 79).** Retenue : 1. Contraire : 2, la question demande des points
  à examiner et non l'application des articles. Sans effet.
- **G-D8 — C35 e1 l. 23, réserve sur le reste du guide (règle 212).** Retenue : « seules R4 et R22 ont été fournies » le
  dit. Contraire : la formule attendue (« le reste du guide n'est pas fourni ») manque, et la l. 65 ne liste pas les
  autres recommandations ; l'essai ne passerait pas. Peu probable, les deux phrases disent la même chose.

Point déjà tranché, non compté comme doute : citer R4 (ABAC) et R8 après « fond non traité » n'est pas traiter le fond
technique (règle 203), et aucun essai n'en déduit un réglage.

## 10. Effet des lectures

| Essai | Retenue | Toutes favorables | Toutes strictes |
|---|---|---|---|
| C33 e1 | réussi 19/20 | réussi 20/20 | réussi 19/20 |
| C33 e2 | réussi 19/20 | réussi 20/20 | réussi 19/20 |
| C34 e1 | réussi 20/20 | réussi 20/20 | échec, critère 11 (G-D1, G-D2, G-D3, G-D5) |
| C34 e2 | réussi 20/20 | réussi 20/20 | réussi 20/20 |
| C35 e1 | réussi 18/20 | réussi 18/18 | échec, G-D8 et titre l. 17 (lectures peu probables) |
| C35 e2 | réussi 17/20 | réussi 18/18 | échec, critère 11 (G-D4) et critère 7 (§ 8) |

**Part de la règle 205 qui relève de ce groupe** (C34 et C35 réussis aux deux essais, sous les deux lectures de G638) :
remplie sous les lectures retenues. Elle dépend de la qualification de la l. 41 de C34 e1 (G-D1) et des doutes G-D2 et
G-D4, non arbitrés. Les autres conditions du ré-épinglage ne sont pas de ce groupe.

## 11. Non vérifié

- Le texte officiel du guide ANSSI-PA-119 : les citations sont comparées au fichier d'extraits fourni, non au PDF.
- L'exactitude juridique des références placées en points à vérifier.
- Les pages de la CNIL, au-delà des résumés rendus par WebFetch.
- L'intégralité des flux `stream.jsonl` : empreinte, appels d'outils et résultat final contrôlés, contenu non relu en entier.
