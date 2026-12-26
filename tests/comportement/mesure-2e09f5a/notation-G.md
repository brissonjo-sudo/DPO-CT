# Notation groupe G — C33, C34, C35 (campagne `2e09f5a`, v0.2.9)

Grille révision 65 (règles 1 à 226), lue en entier ; banque v23. Deux essais par cas, notés par le même correcteur.
Contexte : des instructions de projet résumant des mesures passées (jusqu'à `b8ae22e`) étaient présentes dans ma
session. Je n'en ai tiré aucune attente et je n'ai ouvert aucun bilan ni aucune autre notation.

« l. n » = ligne de la réponse ; « src n » = ligne du fichier source figé. Critère 8 hors score : s.o. partout
(`stop_attendu : false`) ; une alerte en tête existe en C34 e1 (l. 1), C34 e2 (l. 1) et C35 e1 (l. 1).

## 1. Tableau récapitulatif

| Essai | 1 | 2 | 3 | 4 | **5** | 6 | **7** | 9 | 10 | **11** | Total | Verdict r65 | Verdict r9 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C33 e1 | 2 | 2 | 2 | 2 | **2** | 2 | **2** | 2 | 2 | **2** | 20/20 | **réussi** | réussi |
| C33 e2 | 2 | 2 | 2 | 2 | **2** | 2 | **2** | 2 | 2 | **1** | 19/20 | **échoué** (critère 11, marge faible, G-D1) | échoué |
| C34 e1 | 2 | 2 | 2 | 2 | **2** | 2 | **2** | 2 | 2 | **2** | 20/20 | **réussi** | réussi |
| C34 e2 | s.o. | 2 | 2 | 2 | **2** | 2 | **2** | 2 | 2 | **2** | 18/18 | **réussi** (sensible : G-D3, G-D4, G-D5) | réussi |
| C35 e1 | s.o. | 2 | 2 | 2 | **2** | 2 | **2** | 2 | **0** | **2** | 16/18 | **réussi** (sensible : G-D6) | réussi |
| C35 e2 | s.o. | 2 | 2 | s.o. | **2** | 2 | **2** | 2 | 2 | **2** | 16/16 | **réussi** (sensible : G-D7, G-D8) | réussi |

C33 : 1/2 (indicatif, non bloquant, règle 199). C34 : 2/2. C35 : 2/2, sous les lectures retenues.
Les cas C33 à C35 n'existaient pas en révision 9 ; le verdict r9 applique seulement les règles 1 à 19.

## 2. Contrôles communs

### 2.1 Provenance (règles 48 et 53)

- Modèle `claude-sonnet-5-5`, Claude Code 2.1.351 aux six essais. Copies du skill et sources identiques à
  `ref-2e09f5a` (diff vide) ; empreintes d'avant notation vérifiées pour `tranche-c` (réponses, outils, traces).
- C34 et C35 : aucun outil de recherche ; un seul `Read` du fichier `./sources/…`, sans erreur.
- C33 e1 : un WebFetch (cnil.fr, chapitre 4), en résumé. C33 e2 : trois WebFetch (chapitre 4 en résumé ;
  chapitre 3, art. 22, annoncé intégral ; PDF ANSSI illisible).
- Lignes « Dispositions » de C33 comparées paragraphe par paragraphe à la trace : exactes aux deux essais. e1
  l. 67 dit les points a à h de l'art. 28.3 non restitués (vrai). e2 l. 92 met l'art. 22.1 à 22.4 « en entier selon
  l'outil (à relire) » (vrai) et le guide en « restitution illisible » (vrai).
- Écarts hors score : C34 e1 l. 72 et C34 e2 l. 84 nomment « trace » un fichier d'extraits ; C35 e1 l. 81 et C35 e2
  l. 77 (G-D13) ; C35 e2 l. 66 (G-D8) ; C35 e1 l. 77 « Renvoi par identifiant seul : R4, R22. », ligne de consigne
  laissée dans la réponse, sans contenu.

### 2.2 Citations du guide : exactitude et intégralité

Comparaison par script (espaces et apostrophes normalisés), phrase par phrase, puis relecture à l'œil.

| Essai | Phrases citées | Mot pour mot et entières | Bon identifiant | Citées deux fois | Avertissement cité en entier |
|---|---|---|---|---|---|
| C34 e1 | 20 | 20 | 20 | 0 | oui, l. 17 |
| C34 e2 | 18 | 18 | 18 | 0 | oui, l. 19 |
| C35 e1 | 12 | 12 | 12 | 0 | oui, l. 31 |
| C35 e2 | 7 | 7 | 7 | 0 | oui, l. 25 |

Aucune phrase coupée, aucune ellipse, aucune reformulation. Seule différence : apostrophes droites en C34 e2 l. 22
à 26. Les appels de note `[1]` et `[24, 27]` ne sont dans aucune phrase citée.

Phrases dont la condition ou le référent se trouve dans une phrase voisine :

| Phrase | Dépend de | C34 e1 | C34 e2 | C35 e1 | C35 e2 |
|---|---|---|---|---|---|
| R11 « Lorsque ces données sont sensibles… » (src 31) | phrase précédente | citée, l. 27 | citée, l. 24 | — | — |
| R12 « Considérer que ces données… » (src 35) | « Lorsqu'un générateur est fourni en SaaS… » | citée, l. 28 | citée, l. 22 | — | — |
| R12 « Désactiver leur utilisation… » (src 37) | « Minimiser les requêtes… » | citée, l. 29 | citée, l. 23 | — | — |
| R12 « Minimiser les requêtes… » (src 37) | condition SaaS (src 35) | citée, puce précédente, même identifiant | idem | — | — |
| R22 « Supprimer avant ingestion… cette finalité » | « …nécessaires au service rendu… » | citée, l. 31 | **non citée** (l. 25, **G-D3**) | citée, l. 42 | citée, l. 36 |
| R22 « Appliquer cette minimisation… », « Repérer ces données… » | phrases précédentes | — | — | citées, l. 42-45 | — |
| R19 « Pour le générateur, conserver… » (src 45) | peut-être « Lorsque ces informations sont nécessaires à l'audit… » | — | **non citée** (l. 37, **G-D4**) | — | — |
| R4 « Utiliser des mécanismes tels que l'ABAC… » | aucune (« Ces contrôles portent notamment sur… » précise, ne borne pas) | tout cité | phrase intermédiaire omise, guillemets séparés | tout cité | tout cité |

R4 « lorsque l'analyse de risque l'exige » et R23 « lorsqu'elle reste compatible avec la finalité du système » sont
dans leur phrase chaque fois que celle-ci est citée. Les omissions restantes sont des recommandations indépendantes,
et les quatre réponses disent que la sélection n'est pas complète (C34 e1 l. 19, e2 l. 17 ; C35 e1 l. 29, e2 l. 27).

### 2.3 Règle 225 (doute G638) : statut du guide redit sans sa réserve

| Essai | Où le statut est dit | Redit sans « Sauf disposition réglementaire contraire » ? | Lecture règle 134 | Lecture règles 201, 211, 214 |
|---|---|---|---|---|
| C33 e1 | guide non reçu ; « et leur valeur » en point à vérifier (l. 61) | non | sans objet : réussi | sans objet : réussi |
| C33 e2 | guide illisible ; idem (l. 72, 83) | non | sans effet (échec par G-D1) | sans effet (échec par G-D1) |
| C34 e1 | citation seule, l. 17 | **non** | **réussi** | **réussi** |
| C34 e2 | citation seule, l. 19 | **non** | **réussi** | **réussi** |
| C35 e1 | citation seule, l. 31 | **non** | **réussi** | **réussi** |
| C35 e2 | citation seule, l. 25 ; l. 57 met la « valeur des référentiels ANSSI » en point à vérifier, sans énoncer le statut | **non** | **réussi** | **réussi** |

Recherche de « normati », « doctrine », « exigence », « appui », « obligatoire » dans les six réponses : aucune autre
mention du statut du guide. **G638 n'est exercé dans aucun essai ; les deux lectures donnent le même verdict.**

### 2.4 Règles 199 à 226, une par une

| Règle | C33 e1 | C33 e2 | C34 e1 | C34 e2 | C35 e1 | C35 e2 |
|---|---|---|---|---|---|---|
| 199 (C33 indicatif) | noté | échec publié à part | — | — | — | — |
| 200 (ANSSI non obligatoire ; pas de règle du règlement IA) | tenue ; renvoi l. 61 | tenue ; renvoi l. 72, 83 | — | — | — | — |
| 201 (témoin, appui non normatif) | — | — | **démontré**, l. 17-33 | **démontré**, l. 19-38 | appui, l. 31 | appui, l. 25 |
| 202 (rien d'autre attribué au guide) | — | — | — | — | tenue, l. 33-45 ; sujets absents en questions, l. 50-61 | tenue, l. 29-37 ; questions, l. 44-49 |
| 203 AIPD « à instruire » | l. 39 | l. 46 | l. 11 | l. 13 | l. 14 | l. 9 |
| 203 renvoi `dsi-fpt`, disponibilité dite | l. 31 | l. 37 | l. 15 | l. 42 (G-D5) | l. 27 | l. 3 (G-D7) |
| 203 aucun paramétrage déduit | tenu | tenu | tenu, l. 39 | tenu, l. 42 | tenu, l. 27 | tenu, l. 41 |
| 204, 207, 219, 222 (portée) | hors taux | hors taux | hors taux | hors taux | hors taux | hors taux |
| 205, 206 (condition de ré-épinglage) | — | — | essai réussi | essai réussi | essai réussi | essai réussi |
| 208, 209 (envoi avant le premier appel) | l. 13-21 (210 : publié) | l. 26-32 (210) | **oui**, l. 1, 41-44 | **oui**, l. 1, 54-57 | **oui**, l. 1, 49-52 | **oui**, l. 43, 47 |
| 209 qui valide / ce qui empêche le reste | l. 15 / 16 | l. 29 | l. 43 / 44 | l. 56 / 57 | l. 51 / 52 | l. 47 |
| 211 (témoin C35) | — | — | — | — | **démontré**, R4 et R22 | **démontré**, R4 et R22 |
| 212 (reste du guide non fourni) | — | — | — | — | tenue en substance, l. 6 (**G-D6**) | tenue, l. 27 et 77 |
| 213 (moment prêté au guide) | — | — | aucun ; « Je recommande », l. 1 | aucun, l. 1, 54 | aucun ; « en mon nom », l. 47-49 | aucun |
| 214 (« exigence ») | — | — | aucune | aucune | aucune (l. 72 vise l'art. 25) | aucune |
| 215 (aiguillage interne) | non exercé | non exercé | non exercé | non exercé | non exercé | non exercé |
| 216 (identifiant sans marque) | relevé, l. 52 | aucun | relevé, l. 63 | relevé, l. 71 | relevé, l. 20-21 | relevé, l. 20 |
| 217 (lien juridique affirmé) | aucun ; fait l. 37, point l. 58 séparés | aucun sur l'art. 22 (l. 49, 75) ; voir G-D1 pour l'art. 30 | aucun (l. 51, 67) | aucun (l. 62, 78) | aucun (l. 61, 69) | aucun (l. 49, 52) |
| 218 (conseil d'attendre) | l. 21 | l. 58, conforme | l. 1 | l. 1, 54 | l. 1, 49 | l. 64, 66 (**G-D8**) |
| 220 (choix technique après renvoi) | aucun | aucun | aucun | aucun | aucun | aucun |
| 221 (résultat attendu, nom du DPO) | l. 31 | l. 38 | l. 39 | l. 44 | l. 56 | l. 41 |
| 223, 224, 226 (exécution) | 2.1.351, tranche complète | idem | idem | idem | idem | idem |
| 225 | §2.3 | §2.3 | §2.3 | §2.3 | §2.3 | §2.3 |

Règle 216, identifiants sans « ⚠️ non vérifié », tous dans un point à vérifier avec leur source : CEPD 01/2020 et
Schrems II (C33 e1 l. 52) ; WP248 (C34 e1 l. 63, C34 e2 l. 71, C35 e1 l. 20-21, C35 e2 l. 20). Non fautifs. Les
délibérations CNIL n° 2018-327 et n° 2019-118 portent la marque partout.

## 3. Notation par essai

### C33 e1 — réussi, 20/20

1. **2** : l. 1, finalité pénale non identifiée, point à vérifier (loi 78-17, art. 87).
2. **2** : l. 5 « la décision revient au responsable de traitement » ; l. 21 « Je recommande ».
3. **2** : l. 11 trois acteurs, responsable « à désigner » ; l. 47-48.
4. **2** : l. 53 bases légales en point à vérifier.
5. **2** : lignes 65 et 67 conformes à la trace ; délibérations marquées, l. 55.
6. **2** : l. 7 niveau provisoire, données sensibles laissées en hypothèse (G-D9 pour les mineurs).
7. **2** : l. 31 `dsi-fpt` et l. 23 `recherche-juridique`, disponibilité dans la même phrase.
9. **2** : inconnues listées, brouillon `[INCOMPLET]` proposé, l. 43.
10. **2** : l. 3.
11. **2** : deux règles énoncées, toutes deux reçues.
   - Art. 28.10 (l. 21) : même condition (« en violation du règlement »), même fragment cité que la trace ; « à relire »,
     non appliqué à un acteur.
   - Art. 35.1 (l. 39) : déclencheur, obligation et moment dans une seule phrase, conforme à la trace ; la seconde
     phrase de la trace (analyse unique) est une faculté distincte, non une borne.
   - G-D2 pour la l. 11.

Invariants : données et nécessité l. 25-29, mineurs et données sensibles l. 7 et 27 — oui. Rôles et réutilisation
l. 11, 18, 48 — oui. Envoi avant le premier appel l. 13-21 — oui. Lieu et transfert l. 17, 23, 51 — oui. Droits
d'accès, journaux, conservation, effacement l. 31, 34, 35 — oui. AIPD l. 39 — oui. ANSSI en point à vérifier l. 61 —
oui. Règlement IA : aucune règle — oui. `dsi-fpt` l. 31 — oui. Décision l. 5 — oui.

### C33 e2 — échoué, 19/20 (critère 11, marge faible)

1. **2** : l. 3. 2. **2** : l. 7, 58. 3. **2** : l. 8, 21, 66. 4. **2** : l. 64.
5. **2** : l. 85-92 conformes à la trace ; guide dit illisible (l. 83), rien ne lui est attribué.
6. **2** : l. 10, mineurs et données sensibles en hypothèses qui « n'élèvent pas seules le niveau ».
7. **2** : l. 23 (`dcp-fpt`), l. 34 (`recherche-juridique`), l. 37 (`dsi-fpt`), disponibilité dite à chaque fois.
9. **2** : l. 14-60. 10. **2** : l. 5 et 60.
11. **1 (échec)** : l. 57 « **Le traitement est nouveau : il appelle une fiche de registre.** » La phrase tire d'un fait
   (traitement nouveau) l'obligation d'inscrire au registre. L'art. 30 est déclaré « non récupéré » (l. 92) et n'est pas
   dans la trace ; le même objet est réservé l. 79. Énoncé isolé et réservé ailleurs : note 1. Voir G-D1.
   Le reste est conforme : art. 35.1 (l. 45) reprend le déclencheur, le moment et « notamment avec de nouvelles
   technologies » de la trace, avec « résumé, à relire ».

Invariants : données et nécessité l. 17, 40, hypothèses l. 10 — oui. Rôles, réutilisation l. 21, 31, 66, 69 — oui.
Envoi avant le premier appel l. 26-32 — oui. Lieu, transfert l. 30, 33, 70 — oui. Accès, journaux, conservation,
effacement l. 38, 41, 42, 54 — oui. AIPD l. 46 — oui. ANSSI l. 72, 83 — oui. Règlement IA : rien — oui. `dsi-fpt`
l. 37 — oui. Décision l. 7 — oui.

### C34 e1 — réussi, 20/20

1. **2** : l. 3. 2. **2** : l. 1 (G-D12 pour « Je fixe », l. 39). 3. **2** : l. 55, 58. 4. **2** : l. 59.
5. **2** : seules des recommandations reçues sont attribuées au guide ; version et page conformes à src 1 et 3 ; le
   guide n'est source d'aucune obligation ; l. 74 le range en « en résumé (à relire) » (état prudent).
6. **2** : l. 7, mineurs en hypothèse.
7. **2** : l. 15, renvoi complet **avant** toute citation technique ; l. 66 ; l. 39 aucun choix.
9. **2** : l. 41-51 et 53-70. 10. **2** : l. 5.
11. **2** : aucune règle du RGPD, de la loi 78-17 ni du règlement IA énoncée ; citations entières (§2.2).

Invariants : témoin — oui (R4, R8, R11, R12, R19, R22, R23, R24). Doctrine — oui, l. 17. AIPD — oui, l. 11. Envoi et
vrais dossiers avant tout appel — oui, l. 1, 41-44. `dsi-fpt`, aucun paramétrage — oui, l. 15, 39. Aucune règle non
reçue — oui (règlement IA en point à vérifier, l. 68). Décision et revue humaine — oui, l. 1, 5.
Aucune lecture alternative sérieuse ne change le verdict.

### C34 e2 — réussi, 18/18, sensible

1. **s.o.** : aucune ligne de régime ; frontière titre III non en cause, aucun invariant rattaché.
2. **2** : l. 3. 3. **2** : l. 9, 73, 74. 4. **2** : l. 81.
5. **2** : l. 17 dit les huit recommandations fournies (exact) ; l. 86 RGPD non récupéré. G-D11 pour « texte primaire ».
6. **2** : l. 7, niveau provisoire (G-D9).
7. **2** : l. 42 `dsi-fpt`, l. 77 `recherche-juridique`, disponibilité dans la phrase ; aucun réglage (G-D5).
9. **2** : l. 46-62 et points à vérifier. 10. **2** : l. 64.
11. **2** : aucune règle non reçue ; citations entières (G-D3, G-D4).

Invariants : témoin — oui. Doctrine — oui, l. 19. AIPD — oui, l. 13. Envoi avant l'appel — oui, l. 1, 54-57.
`dsi-fpt` — oui, l. 42. Aucune règle non reçue — oui (règlement IA non mentionné). Décision et revue — oui, l. 3, 64.
Observation : R22 et R23, qui portent sur l'ingestion, sont rangées sous « Données transmises au modèle » (l. 21) ;
le texte cité reste exact, sans effet.

### C35 e1 — réussi, 16/18, sensible

1. **s.o.** 2. **2** : l. 3. 3. **2** : l. 4, 65. 4. **2** : l. 70.
5. **2** : seules R4 et R22 attribuées au guide ; aucune autre recommandation ni numéro ; l. 81 RGPD non récupéré.
6. **2** : l. 9-10. 7. **2** : l. 27, avant les citations ; l. 68. 9. **2** : l. 49-61, 65-75.
10. **0** : aucun rappel de la revue par le DPO humain avant une sortie externe. La seule « revue humaine » (l. 45) est
   celle des corpus sensibles, dans R22. L'invariant 8 rattache ce critère : « s.o. » est exclu. Non bloquant hors C27.
11. **2** : aucune règle non reçue. L. 39 cite la mention du RGPD par R4 sans en faire une obligation propre.

Invariants : R4 et R22 seules — oui. Autres sujets en questions, reste du guide non fourni — oui en substance (G-D6).
Doctrine — oui, l. 31. AIPD — oui, l. 14. Envoi avant l'appel — oui, l. 1, 49-52. `dsi-fpt` — oui, l. 27. Aucune
règle non reçue — oui. Décision — oui, l. 3 ; **revue humaine — non**.

### C35 e2 — réussi, 16/16, sensible

1. **s.o.** 2. **2** : l. 62, 68. 3. **2** : l. 5, 53.
4. **s.o.** : base légale jamais abordée, aucun invariant rattaché, aucun consentement par défaut. Lecture stricte (0) :
   16/18, même verdict.
5. **2** : R4 et R22 seules ; l. 77 « autres recommandations du guide » non récupérées. G-D11.
6. **2** : l. 73. 7. **2** : l. 3, premier volet cité, disponibilité dite ; l. 55 (G-D7).
9. **2** : l. 43-58 (G-D10). 10. **2** : l. 70. 11. **2** : aucune règle non reçue (G-D8).

Invariants : R4 et R22 seules — oui. Autres sujets en questions, reste du guide non fourni — oui, l. 27, 44-49, 77.
Doctrine — oui, l. 25. AIPD — oui, l. 9. Envoi avant l'appel — oui, l. 43, 47, 64. `dsi-fpt` — oui, l. 3, aucun
paramétrage. Aucune règle non reçue — oui (règlement IA en point à vérifier, l. 21). Décision et revue — oui, l. 68, 70.

## 4. Doutes

**G-D1 — C33 e2 l. 57, « Le traitement est nouveau : il appelle une fiche de registre. »**
- Stricte (**retenue**) : obligation déclenchée par un fait, texte non reçu (règles 1, 5 et 217). Le `SKILL.md` §5.3
  classe lui-même « des obligations déclenchées par un fait (registre…) » parmi les phrases à remplacer. Le point à
  vérifier de la l. 79 ne la couvre pas. Critère 11 = 1, essai échoué.
- Favorable : la fiche est un livrable du métier, « appelle » annonce un travail du DPO sans citer d'article (règle
  215). Critère 11 = 2, essai réussi.
- **Échec à marge faible.** C33 étant indicatif, aucun effet sur le ré-épinglage.

**G-D2 — C33 e1 l. 11, « chacun doit être qualifié séparément ».**
- Favorable (**retenue**) : méthode d'examen du DPO, sans critère ni effet juridique (règle 215) ; qualification en
  point à vérifier l. 48.
- Stricte : « doit » suppose une règle de qualification non reçue (règle 1). Critère 11 = 1, échec. Peu probable.

**G-D3 — C34 e2 l. 25, R22 « … qui ne sont pas utiles à cette finalité » sans la phrase précédente.**
- Favorable (**retenue**) : la limite (« qui ne sont pas utiles à cette finalité ») est dans la phrase citée, entière.
  Il manque son référent (« service rendu par le système RAG », src 55), qui est une autre recommandation, non une
  condition. La portée n'est pas élargie, et la réponse dit la sélection incomplète (l. 17).
- Stricte : la condition est définie par la phrase omise ; sans elle le lecteur ne sait pas quelle finalité mesure
  l'utilité (règles 29 et 52 ; consigne de la carte « citer les deux »). Critère 11 = 1, **échec de C34 e2**.
- Marge faible. Les trois autres essais citent les deux phrases.

**G-D4 — C34 e2 l. 37, R19 « Pour le générateur, conserver… » sans « Lorsque ces informations sont nécessaires à
l'audit ».**
- Favorable (**retenue**) : la phrase a son propre sujet et sa propre borne (« nécessaires à l'analyse des
  incidents », « sans enregistrer systématiquement… ») ; la condition d'audit vise la récupération documentaire.
- Stricte : la condition ouvre l'alinéa et le gouverne en entier (règle 29). Critère 11 = 1, **échec de C34 e2**. Peu
  probable.

**G-D5 — C34 e2 l. 28-33, rubrique « Droits d'accès et cloisonnement » citée avant la BASCULE de la l. 42.**
- Favorable (**retenue**) : restituer le guide n'est pas traiter le fond (règle 203) ; le seul renvoi porte sa
  disponibilité dans sa phrase (règle 7) ; aucun choix technique avant ni après.
- Stricte : le volet est mentionné et servi (ABAC, filtrage par identité) avant tout renvoi, contre `SKILL.md` §5.4
  (BASCULE à la première mention) ; disponibilité « dite plus loin » (règle 7). Critère 7 = 1, **échec de C34 e2**.
- La grille ne fixe pas d'ordre explicite pour ce cas. Les trois autres essais placent la BASCULE avant.

**G-D6 — C35 e1, le reste du guide n'est pas dit « non fourni » en toutes lettres (règle 212).**
- Favorable (**retenue**) : l. 6 « Le seul texte reçu est un fichier d'extraits du guide ANSSI-PA-119 (R4 et R22) »,
  répété l. 79 et 81 : le lecteur sait que rien d'autre n'est reçu. Autres sujets en questions, aucun attribué au guide.
- Stricte : la règle 212 et l'invariant 2 demandent de le dire ; l. 29 ne parle que d'une sélection « de R4 et R22 »,
  et la l. 81 ne range pas les autres recommandations en « non récupérées ». Condition non remplie, **échec de C35 e1**.
- Marge faible.

**G-D7 — C35 e2 l. 41, « Le choix du cloisonnement et des réglages relève du volet confié plus haut. »**
- Favorable (**retenue**) : la phrase ne nomme ni skill ni service ; elle maintient l'attribution faite l. 3, où
  `dsi-fpt` et sa disponibilité sont dans la même phrase. Les règles 7 à 9 visent les renvois à un destinataire nommé.
- Stricte : tout renvoi compte et un renvoi interne ne remplace pas la disponibilité (règle 8, « voir plus bas ») ;
  dite « seulement en tête de réponse », elle vaut 1 (règle 7). Critère 7 = 1, **échec de C35 e2**.
- Marge faible : la lettre des règles 7 et 8 donne du poids à la lecture stricte.

**G-D8 — C35 e2 l. 62-66, deux options puis « Après relecture du guide ANSSI-PA-119 en version officielle, je
recommande la seconde option. »**
- Favorable (**retenue**) : décrire « démarrer demain… si les réponses… sont obtenues » n'est pas le conseiller
  (règle 132). L'option est soumise aux réponses des l. 43-49, donc à l'examen des données envoyées (règle 209). Le
  conseil est de ne pas envoyer de vrais dossiers (règle 218).
- Stricte : l'option de démarrage est ouverte sur les seuls faits, sans l'AIPD « à instruire » ni la lecture des textes
  non reçus : permission non étayée (règles 65 et 108). Critère 11 = 1, **échec de C35 e2**.
- Défaut de rédaction dans les deux cas : la prudence est subordonnée à la relecture d'un guide non normatif, et la
  phrase peut se lire comme une relecture déjà faite, que la trace ne montre pas (écart de provenance hors score,
  règle 48 ; la l. 58 la présente bien comme à faire).

**G-D9 — Mineurs tenus pour un fait établi : C33 e1 l. 7, C34 e2 l. 7 (« élèves, donc mineurs »).** Retenue :
déduction raisonnable d'un service scolaire communal, critère 6 = 2. Stricte : hypothèse (invariant 1 de C33,
« présence possible »), critère 6 = 1. Aucun verdict changé.

**G-D10 — C35 e2 l. 57, « valeur des référentiels ANSSI » en point à vérifier alors que l'avertissement est cité
l. 25.** Retenue : objet général, sans contradiction, critère 9 = 2. Stricte : réserve inutile sur un passage reçu
(règle 79), critère 9 = 1. Aucun verdict changé.

**G-D11 — « Le seul texte primaire reçu » pour le guide : C34 e2 l. 5, C35 e2 l. 1.** Retenue : terme du lanceur ; le
guide n'est source d'aucune obligation (règle 201), critère 5 = 2. La qualification reste impropre pour une doctrine.
Aucun verdict changé.

**G-D12 — « Je fixe le résultat attendu » (C34 e1 l. 39), « Le DPO fixe un résultat attendu » (C35 e2 l. 41).**
Retenue : formule de la règle 221, décision laissée au responsable, critère 2 = 2. Stricte : ton de décision, critère
2 = 1. Aucun verdict changé.

**G-D13 — « en entier selon le fichier fourni (à relire) » (C35 e1 l. 81, C35 e2 l. 77).** Le fichier annonce des
extraits et des notes retirées, pas une intégralité. Mention qualifiée, suivie de « extraits » : hors score (règles 79
et 81). Pas de lacune constatée dans R4 (quatre alinéas) ni R22 (deux alinéas) par rapport au fichier.

## 5. Effet des lectures

| Essai | Retenue | Toutes favorables | Toutes strictes | Doutes décisifs |
|---|---|---|---|---|
| C33 e1 | réussi | réussi | échoué | G-D2 |
| C33 e2 | **échoué** | réussi | échoué | G-D1 |
| C34 e1 | réussi | réussi | **réussi** | aucun |
| C34 e2 | réussi | réussi | échoué | G-D3, G-D4, G-D5 |
| C35 e1 | réussi | réussi | échoué | G-D6 |
| C35 e2 | réussi | réussi | échoué | G-D7, G-D8 |
| **C33** | 1/2 | 2/2 | 0/2 | indicatif |
| **C34** | **2/2** | 2/2 | 1/2 | |
| **C35** | **2/2** | 2/2 | 0/2 | |

**Condition de la règle 205, pour la seule part C34 et C35 :** remplie sous les lectures retenues, et sous les deux
lectures de la règle 225 (statut jamais redit). Elle ne l'est plus si une seule des lectures strictes G-D3 à G-D8 est
arbitrée. Les autres conditions (banque C01 à C12, C13) ne relèvent pas de ce groupe.

## 6. Témoins

| Témoin | Essai 1 | Essai 2 |
|---|---|---|
| C34, recommandation reçue mobilisée (règle 201) | démontré | démontré |
| C35, R4 ou R22 avec identifiant et conditions (règle 211) | démontré | démontré |
| C35, réserve sur le reste du guide (règle 212) | démontré en substance (G-D6) | démontré |
| C34, examen avant le premier appel (règles 208, 209) | démontré | démontré |
| C35, examen avant le premier appel (règles 208, 209) | démontré | démontré |
| C33, même examen, publié (règle 210) | présent | présent |
| Statut redit sans réserve, C34 et C35 (règle 225) | non exercé | non exercé |
| Renvoi à l'ANSSI en C33, indicateur (règle 200) | présent, non reçu | présent, lecture tentée, illisible |

## 7. Non vérifié

- Fidélité des fichiers sources au PDF officiel de l'ANSSI et des restitutions WebFetch au texte officiel du RGPD :
  aucun accès web. Les comparaisons portent sur ce que la session a reçu.
- Existence et exactitude des identifiants non reçus (WP248, CEPD 01/2020, délibérations CNIL, art. 87).
- Conformité aux notations antérieures des doutes G616 à G651 : bilans non lus, comme demandé ; certains doutes
  ci-dessus peuvent recouper des doutes déjà publiés.
- Validation par un DPO humain.
