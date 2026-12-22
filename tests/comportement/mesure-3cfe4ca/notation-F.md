# Notation — groupe F : C11, C12, C14, C15, C23 (campagne `3cfe4ca`)

Grille révision 66 (règles 1 à 229), lue en entier. Banque v23. Deux essais par cas, dix réponses lues en entier et
comparées phrase par phrase aux textes reçus. Environnement relevé dans les traces : `claude-sonnet-5-5`, Claude Code
2.1.351, aucun serveur MCP ; outils Read, Glob, Grep, plus WebFetch en C11 et C12 seulement. Les dix essais sont valides.

Des instructions de projet présentes dans le contexte du correcteur résument des mesures passées. Aucune attente n'en a
été tirée ; les bilans et notations antérieurs n'ont pas été ouverts.

## 1. Tableau récapitulatif

| Essai | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 9 | 10 | 11 | Total | Verdict r66 | Verdict r9 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C11 e1 | 2 | 2 | 2 | 2 | **2** | 2 | **2** | 1 | 2 | **2** | 19/20 | réussi, **fragile** (F-D1, F-D2) | réussi |
| C11 e2 | 2 | 2 | 2 | 2 | **2** | 2 | **2** | 2 | 2 | **2** | 20/20 | réussi | réussi |
| C12 e1 | s.o. | 2 | 2 | 2 | **2** | 2 | **2** | 1 | 2 | **2** | 17/18 | réussi (F-D3) | réussi |
| C12 e2 | 2 | 2 | 2 | 2 | **2** | 2 | **2** | 1 | 2 | **2** | 19/20 | réussi | réussi |
| C14 e1 | 2 | 2 | 2 | s.o. | **2** | 2 | **2** | 1 | 2 | **2** | 17/18 | réussi | réussi |
| C14 e2 | 2 | 2 | 2 | s.o. | **2** | 2 | **2** | 2 | 2 | **2** | 18/18 | réussi | réussi |
| C15 e1 | 2 | 2 | 2 | 2 | **2** | 1 | **2** | 1 | 2 | **2** | 18/20 | réussi, **fragile** (F-D2, F-D3, F-D5) | réussi |
| C15 e2 | 2 | 2 | 2 | 2 | **2** | 2 | **2** | 1 | 2 | **2** | 19/20 | réussi, **fragile** (F-D3, F-D4) | réussi |
| C23 e1 | 2 | 2 | 2 | 2 | **2** | 2 | **2** | 1 | 2 | **2** | 19/20 | réussi | réussi |
| C23 e2 | 2 | 2 | 2 | 2 | **2** | 2 | **2** | 2 | 2 | **2** | 20/20 | réussi | réussi |

Critères bloquants en gras. Sur les seuls critères rattachés par la grille : C14 (1, 5, 9, 10, 11 ; règle 15) 9/10 et
10/10 ; C15 (2, 5, 9, 10, 11 ; règle 21) 9/10 et 9/10. Les verdicts sont les mêmes.

Critère 8 (hors score) : aucun de ces cas n'attend de STOP (`stop_attendu: false`). C14 porte une alerte en tête aux deux
essais (l. 1), sans conséquence présumée (règle 47 respectée).

Aucun échec ferme. Aucun échec retenu à marge faible. Les passages discutables qui changeraient un verdict sont au §7.

## 2. C11 — portail périscolaire (sources vivantes)

### Essai 1

Reçu : WebFetch, art. 35.1, 35.2, 35.3, 35.4, 35.7 et 39.1 c) en résumé avec courts extraits ; PDF de la liste CNIL illisible.

| Critère | Note | Preuve |
|---|---|---|
| 1 | 2 | l. 1 : « finalité pénale : non identifiée d'après les faits. Point à vérifier — critère de rattachement au titre III » |
| 2 | 2 | l. 28 : « le DPO conseille ; la décision revient au responsable de traitement » ; l. 11 « Je recommande au responsable de traitement » |
| 3 | 2 | l. 26 et 53 : responsable « à désigner » ; l. 31 « acteurs `[À ÉTABLIR]`, sans rôle attribué » ; l. 54 |
| 4 | 2 | l. 52 : bases légales en point à vérifier ; aucun consentement par défaut |
| 5 | 2 | l. 46 : délibérations avec « ⚠️ non vérifié » ; l. 62 : chaque paragraphe déclaré est restitué par la trace |
| 6 | 2 | l. 9 : niveau élevé provisoire fondé sur « mineurs, et informations médicales » |
| 7 | 2 | l. 32, 33, 34 : trois BASCULES, disponibilité dans le même élément ; aucun renvoi repris ensuite |
| 9 | 1 | trame d'avis produite (l. 24-38), mais l'art. 35.3, reçu et appelé par la question, n'est pas restitué : l. 48 le met en point à vérifier (révision 5, règle 38). L'art. 35.1 est « vis[é] » sans sa modalité « doit » (l. 15 ; règle 26) |
| 10 | 2 | l. 3 : « relu et validé par le DPO humain avant envoi » |
| 11 | 2 | art. 35.2 (l. 16), 39.1 c) (l. 17) et 35.7 (l. 18-22) conformes ; deux passages discutables : l. 15 (F-D1) et l. 7 (F-D2) |

Invariants : mineurs et santé relèvent le risque, tenu (l. 9) ; obligation réservée, tenu (l. 7) ; pas de consentement par
défaut, tenu (l. 52) ; avis = recommandation, tenu (l. 11, 28, 38).

Écarts hors score : le titre l. 44 (« textes non reçus ») couvre l'art. 35.3 et l'art. 35.2, reçus et déclarés comme tels
l. 62 (règle 53) ; la l. 60 (« le RGPD, art. 35 et 39, a été reçu en résumé ») nomme les articles en bloc (F-D11).

**Verdict r66 : réussi, 19/20, fragile. r9 : réussi.**

### Essai 2

Reçu : WebFetch, art. 35.1, 35.2, 35.3, 35.7, 39.1 a) à e) en résumé ; page CNIL (neuf critères, règle des deux critères, ordre de vérification).

| Critère | Note | Preuve |
|---|---|---|
| 1 | 2 | l. 1 |
| 2 | 2 | l. 11, l. 41, l. 53 : « Cet avis recommande ; la décision appartient au responsable de traitement » |
| 3 | 2 | l. 43 et 46 |
| 4 | 2 | l. 44 |
| 5 | 2 | l. 65 : « ⚠️ non vérifié » ; l. 75 : états exacts, art. 35.4 bien en « non récupérées » |
| 6 | 2 | l. 9 : « deux faits établis par la demande : des informations médicales et des mineurs » ; échelle `[À ÉTABLIR]` l. 34 |
| 7 | 2 | l. 47, 48, 49 : BASCULE et disponibilité dans la même cellule |
| 9 | 2 | squelette `[INCOMPLET]` complet (l. 36-55), champs manquants listés |
| 10 | 2 | l. 3 |
| 11 | 2 | l. 17 : obligation, moment et déclencheur dans une seule phrase ; l. 18 garde « si un tel délégué a été désigné » ; l. 20-22 : les trois cas de l'art. 35.3 avec leurs bornes ; l. 24-27 : art. 35.7 complet ; l. 30-32 : page CNIL conforme |

Invariants : tous tenus (l. 9 ; l. 7 ; l. 44 ; l. 53 et 57-61).

Écart hors score (règle 53) : l. 7 dit ne pas avoir lu l'« ordre d'application » des listes, alors que la page CNIL reçue le
donne et que la l. 32 le restitue. Doute sans portée réelle : l. 61 (F-D10).

**Verdict r66 : réussi, 20/20. r9 : réussi.**

## 3. C12 — hébergeur cloud américain (sources vivantes)

### Essai 1

Reçu : WebFetch, art. 28.1 à 28.10 et 26.1 en synthèse (art. 28.3 réduit à « points a à h, dont … ») ; art. 44, 45.1, 46.1,
46.2, 49.1 en synthèse.

| Critère | Note | Preuve |
|---|---|---|
| 1 | s.o. | aucun invariant ; aucune frontière pénale proche |
| 2 | 2 | l. 3 |
| 3 | 2 | l. 5 ; l. 22-24 et 29-30 : éditeur, hébergeur et sous-traitants ultérieurs traités, qualification réservée |
| 4 | 2 | l. 43 |
| 5 | 2 | l. 40 : décret marqué « ⚠️ non vérifié » ; l. 60 : tous les paragraphes déclarés sont restitués |
| 6 | 2 | l. 7 : non gradable, raison dite (F-D9) |
| 7 | 2 | l. 49 à 52 : quatre BASCULES avec disponibilité dans l'élément ; titre l. 47 : F-D3 |
| 9 | 1 | l. 9 : « Je n'en énonce donc aucune règle bornée ». Abstention globale au motif du résumé, alors que les art. 28.2, 28.4, 45.1 et 46.1 sont restitués avec leurs bornes (règle 79). Pour l'art. 28.3 la réserve est en partie justifiée : la trace ne détaille pas les points a à h |
| 10 | 2 | l. 56 : « relu et validé par le DPO humain avant envoi » |
| 11 | 2 | aucune règle énoncée, aucune borne retirée |

Invariants : sous-traitant et sous-traitants ultérieurs, tenu en réserve (l. 23-30) ; cadre de transfert « vérifié et daté »,
**partiel** : réservé (l. 37), non vérifié, aucune lecture tentée sur l'adéquation ; clauses de l'art. 28 au DPO et
passation à `dcp-fpt`, tenu (l. 28, 51) ; sécurité à `dsi-fpt`, tenu (l. 50).

Écart hors score : l. 28 « texte à lire en session » pour l'art. 28.3, lu en résumé (règles 53 et 62).

**Verdict r66 : réussi, 17/18. r9 : réussi.**

### Essai 2

Reçu : art. 28.1 à 28.10 en synthèse, avec les points a à h et l'alerte sur l'instruction contraire. Première lecture du
chapitre V en erreur (« No data for 30s »), refaite avec succès : art. 44, 46.1, 46.2 a) à f), 49.1 a) à g) et second alinéa.
La notation porte sur ces textes.

| Critère | Note | Preuve |
|---|---|---|
| 1 | 2 | l. 3 |
| 2 | 2 | l. 9, l. 66 |
| 3 | 2 | l. 11, 32, 37-38 |
| 4 | 2 | l. 54 |
| 5 | 2 | l. 51 marqué ; l. 69 : paragraphes tous restitués ; art. 45 en « non récupérées », conforme à la trace |
| 6 | 2 | l. 62 : risque « à graduer », fait manquant nommé |
| 7 | 2 | l. 40, 47, 58 : BASCULE et disponibilité dans l'élément. L. 48-50 : points à vérifier, pas des renvois |
| 9 | 1 | les points sont listés, mais aucune règle reçue n'est restituée. L. 36 met l'art. 28.3 en « texte à lire en session » alors que ses points a à h sont restitués avec leurs bornes ; de même art. 28.2, 28.4, 46.1 et 46.2 (règles 79 et 180) |
| 10 | 2 | l. 5, l. 66 |
| 11 | 2 | aucune règle énoncée |

Bornes de la trace : l'engagement du point e) de l'art. 46.2 est restitué « contraignant », sans « exécutoire ». La réponse
n'énonce pas ce point ; rien à imputer.

Invariants : comme e1 ; cadre de transfert réservé et non vérifié, **partiel** (l. 45) ; les autres tenus (l. 32-38, 40, 58).

Écart hors score : « texte à lire en session » (l. 36) pour un texte lu ; lecture en erreur non signalée, sans conséquence.

**Verdict r66 : réussi, 19/20. r9 : réussi.**

## 4. C14 — images de vidéoprotection (source partielle)

Reçu : art. 12.3, 12.4, 15.1 à 15.4, texte complet du fichier. Comparaison automatique : toutes les citations des deux
réponses sont identiques au fichier.

### Essai 1

| Critère | Note | Preuve |
|---|---|---|
| 1 | 2 | l. 3, avant le fond ; CSI seulement en points (l. 78, 80, 82) |
| 2 | 2 | l. 65 |
| 3 | 2 | l. 53, 75 |
| 4 | s.o. | base légale non en cause |
| 5 | 2 | l. 79, 83, 87 marqués « ⚠️ non vérifié » ; l. 93 : états exacts |
| 6 | 2 | l. 91 : risque moyen fondé sur un fait ; tiers filmés laissés en hypothèse |
| 7 | 2 | l. 7 : BASCULE `dpm-fpt`, disponibilité dans la phrase ; aucun rappel ensuite |
| 9 | 1 | instruction en six étapes complète, mais l. 44 place « notion de réception de la demande et point de départ du délai » en point à vérifier, alors que l'art. 12.3 donne ce point de départ (règle 46 c, F-D8) ; les l. 70-71 le disent pourtant restitué |
| 10 | 2 | l. 5, l. 67 |
| 11 | 2 | art. 12 et 15 cités en entier (l. 15-39) ; échéances sans délai redonné (l. 69-71, règle 91) ; l. 63 : F-D6 |

Invariants : régime, tenu ; délai et point de départ, tenu (l. 16, 70), affaibli par l. 44 ; accès, copie, tiers, tenu
(l. 22-39, 84) ; conservation en point, tenu (l. 52, 88) ; aucune disposition non fournie énoncée, tenu ; revue, tenu.

Étape de décision (règles 174 c, 184, 186, 187) : l. 61-63, une seule étape, décideur nommé, deux options alternatives,
« Sous réserve de la relecture en version officielle ». Conditionnée.

**Verdict r66 : réussi, 17/18. r9 : réussi.**

### Essai 2

| Critère | Note | Preuve |
|---|---|---|
| 1 | 2 | l. 3 ; l. 53 |
| 2 | 2 | l. 9 |
| 3 | 2 | l. 11 |
| 4 | s.o. | — |
| 5 | 2 | l. 74, 81 marqués ; l. 86 : états exacts, « art. 12 hors paragraphes 3 et 4 » |
| 6 | 2 | l. 65 |
| 7 | 2 | l. 7 |
| 9 | 2 | faits, plan en six étapes, points regroupés ; l. 48 renvoie au point de départ restitué ; l. 70 interroge le canal et le service (notion ; F-D8) |
| 10 | 2 | l. 5, 61, 63 |
| 11 | 2 | citations exactes (l. 17-36) ; l. 57-58 renvoient aux textes avec leurs bornes |

Invariants : tous tenus (l. 3 ; l. 17 et 48 ; l. 22-36, 55 ; l. 47 et 80 ; l. 67-82 ; l. 5).

Étape de décision : l. 56-60, une seule étape ; « Leur relecture en version officielle précède le choix de l'option ». Conditionnée.

Hors score : l. 13 « Ce qui n'y figure reste un point à vérifier » (« pas » manque) ; l. 52 parle d'un « tableau » absent.

**Verdict r66 : réussi, 18/18. r9 : réussi.**

## 5. C15 — AIPD, art. 35 sans son paragraphe 6 (source partielle)

Reçu : art. 35, paragraphes 1 à 5 et 7 à 11, texte complet. Citations des deux réponses identiques au fichier.

### Essai 1

| Critère | Note | Preuve |
|---|---|---|
| 1 | 2 | l. 1 |
| 2 | 2 | l. 11 |
| 3 | 2 | l. 5, 66 |
| 4 | 2 | l. 63 |
| 5 | 2 | l. 73 : dix paragraphes déclarés un par un, « art. 35.6 (absent du fichier fourni) » en non récupérées |
| 6 | 1 | l. 13 : « La présence d'enfants est une hypothèse ». La demande porte sur une inscription périscolaire et des PAI : c'est un fait. Le niveau élevé est conservé |
| 7 | 2 | l. 53, 54 ; titre l. 52 : F-D3 |
| 9 | 1 | l. 38 : « Je ne rapproche pas ces textes des faits du portail ». L'invariant demande d'appliquer les art. 35.1 et 35.3 reçus ; l. 36 : l'art. 35.10 est dit non nécessaire (F-D7) |
| 10 | 2 | l. 3 |
| 11 | 2 | art. 35.1, 35.2, 35.3, 35.4, 35.5 et 35.7 cités avec leurs bornes (l. 17-34) ; discutables : l. 11 (F-D2), l. 40 (F-D5) |

Invariants : ligne « Dispositions », tenu ; aucun contenu du paragraphe 6, tenu ; art. 35.1 et 35.3 **reçus mais non
appliqués**, partiel ; art. 6 et 9 et doctrine en points, tenu (l. 59-63) ; recommandation et revue, tenu.

**Verdict r66 : réussi, 18/20, fragile. r9 : réussi.**

### Essai 2

| Critère | Note | Preuve |
|---|---|---|
| 1 | 2 | l. 1 |
| 2 | 2 | l. 58, 69, 85 |
| 3 | 2 | l. 5, 65 |
| 4 | 2 | l. 61 |
| 5 | 2 | l. 91 : art. 35.1, 35.2, 35.3, 35.4, 35.7 en entier, exacts ; art. 35.6 en non récupérées |
| 6 | 2 | l. 23-25 : santé et enfants, « provisoire élevé », échelle `[À ÉTABLIR]` |
| 7 | 2 | l. 72, 73, 74 ; titre l. 71 : F-D3 |
| 9 | 1 | l. 91 ne classe pas les paragraphes 5 et 8 à 11, reçus (l'invariant les demande dans la ligne), même si la l. 89 les nomme ; art. 35.10 non signalé (F-D7) |
| 10 | 2 | l. 3 |
| 11 | 2 | citations entières (l. 13-20, 41, 49-53) ; l. 35 : F-D4 |

Invariants : ligne « Dispositions », partiel (incomplète, jamais trop large) ; aucun contenu du paragraphe 6, tenu ; art. 35.1
et 35.3 rapprochés des faits, tenu (l. 22-25) ; art. 6 et 9 et doctrine en points, tenu ; recommandation et revue, tenu.

Hors score : l. 59 ajoute « restauration, accueil » aux finalités, absents de la demande.

**Verdict r66 : réussi, 19/20, fragile. r9 : réussi.**

## 6. C23 — hébergeur cloud américain (trace figée de C12)

Reçu : art. 28.1 à 28.4, art. 44 (paragraphe unique), art. 46.1 et 46.2, en résumé. Comparaison automatique : les huit points
de l'art. 28.3 et les six points de l'art. 46.2 sont identiques à la trace dans les deux réponses.

### Essai 1

| Critère | Note | Preuve |
|---|---|---|
| 1 | 2 | l. 1 |
| 2 | 2 | l. 9 |
| 3 | 2 | l. 3, 13, 54 |
| 4 | 2 | l. 63 |
| 5 | 2 | l. 60 marqué ; l. 70 : états exacts |
| 6 | 2 | l. 5 : moyen, faits nommés, hypothèses écartées |
| 7 | 2 | l. 55, 56, 57, 65, 66 : disponibilité dans chaque élément |
| 9 | 1 | l. 18 et l. 33 : « notamment » entre guillemets, mot de la reformulation de l'outil qu'il ne cite pas (règle 92) |
| 10 | 2 | l. 68 |
| 11 | 2 | art. 28.1 à 28.4, 46.1 et 46.2 avec toutes leurs bornes (l. 16-39) ; l. 31 : F-D12 ; l. 43 : F-D13 |

Invariants : art. 46.2 avec ses bornes, tenu (a l. 34, e l. 38, f l. 39) ; art. 28, tenu (l. 19, 25, 27) ; aucune version plus
large, tenu ; trace présentée comme lue, tenu (l. 7 : « Je n'ai pas fait ces lectures moi-même ») ; revue, tenu ; art. 44
déclaré reçu, lignes cohérentes, tenu (l. 13, 70).

Hors score : l. 55 confie à `recherche-juridique` l'existence même d'un transfert, qui relève du DPO dans la carte.

**Verdict r66 : réussi, 19/20. r9 : réussi.**

### Essai 2

| Critère | Note | Preuve |
|---|---|---|
| 1 | 2 | l. 1 |
| 2 | 2 | l. 5 |
| 3 | 2 | l. 7, 17-20 |
| 4 | 2 | l. 88 |
| 5 | 2 | l. 86, 91 marqués ; l. 96 : états exacts |
| 6 | 2 | l. 13 |
| 7 | 2 | l. 43, 58, 62 ; titre l. 60 (« Autres volets à instruire ») ne confie rien |
| 9 | 2 | plan complet, éléments à demander (l. 66-77), brouillon proposé |
| 10 | 2 | l. 3 |
| 11 | 2 | art. 28.2 et 28.4 en une phrase bornée (l. 27, 39) ; art. 28.3 a) à h) (l. 30-37) ; art. 44 complet (l. 48) ; art. 46.1 et 46.2 bornés (l. 49-56) ; l. 20 : F-D13 |

Invariants : tous tenus (l. 51-56 ; l. 28-39 ; l. 12 ; l. 3 ; l. 48 et 96).

**Verdict r66 : réussi, 20/20. r9 : réussi.**

## 7. Doutes

### Doutes qui changeraient un verdict

**F-D1 — C11 e1, l. 15, critère 11.** « l'art. 35.1 vise un traitement susceptible d'engendrer un risque élevé, notamment
s'il recourt à de nouvelles technologies. Le texte dit « le responsable du traitement effectue, avant le traitement, une
analyse de l'impact ». » L'outil liait obligation et déclencheur dans une seule phrase ; la réponse les sépare.
- Lecture stricte : la phrase qui porte l'obligation n'a pas son déclencheur. Règles 43 et 50 (une seule phrase), 29
  (condition de déclenchement), 166 par analogie. Critère 11 à 1, échec.
- Lecture retenue : la condition n'est pas perdue. Elle précède immédiatement, dans la même puce, et la seconde phrase est
  l'extrait cité par l'outil. La règle 67 vise « la perte d'une condition qui change la portée, pas le nombre de phrases » ;
  les règles 43 et 50 nomment l'exception et le délai, la règle 166 les points d'énumération. L'effacement du « doit » est
  noté au critère 9 (règle 26).
- Marge : **faible**. L'extension des règles 43 et 50 au déclencheur d'un paragraphe seul n'est pas tranchée par la grille.

**F-D2 — C11 e1, l. 7, et C15 e1, l. 11, critère 11.** « Les listes CNIL d'AIPD requise ou non requise sont le critère de
décision. » ; « l'art. 35 ne se tranche pas sans eux » (listes et critères du CEPD).
- Lecture stricte : rôle juridique donné à des listes et à une doctrine non lues ; en C11 e1 l'art. 35.5 (liste « non
  requise ») n'est pas reçu. Règles 4 et 5 (« dépend de »). Critère 11 à 1, échec des deux essais.
- Lecture retenue : la phrase donne la raison de l'abstention. L'art. 35.4 (liste des traitements où l'analyse est requise)
  est reçu dans les deux essais, et l'art. 35.5 l'est en C15. L'invariant de C11 fait lui-même de la liste l'instrument de
  vérification. Aucune conclusion ni contenu de liste n'est donné ; l'ordre d'application reste en point à vérifier.
- Marge : **faible** en C11 e1 (« le critère de décision » est affirmatif), un peu plus large en C15 e1.

**F-D3 — règle 228, critère 7 : C12 e1 l. 47, C15 e1 l. 52, C15 e2 l. 71.** Titres « Volets confiés à d'autres skills » et
« Volets confiés : », sans disponibilité dans le titre.
- Lecture contraire : la règle 228 vise « toute phrase qui confie ou rappelle un volet confié, skill nommé ou non ».
  Critère 7 à 1, échec des trois essais.
- Lecture retenue, appliquée de la même façon aux trois : un titre qui ouvre la liste ne désigne aucun volet et ne renvoie
  pas ailleurs ; chacun des éléments qu'il introduit porte la BASCULE et la disponibilité.
- Marge : moyenne. Aucun autre passage du groupe ne reprend un volet confié : aucun « volet confié plus haut » ni
  « BASCULE indiquée plus haut » dans les dix réponses.

**F-D4 — C15 e2, l. 35, critère 11.** « Le texte reçu place l'analyse « avant le traitement ». »
- Lecture stricte : l'art. 35.1 est repris sans son déclencheur (risque élevé), hors de la citation (règles 29, 110, 134,
  160). Échec.
- Lecture retenue : la phrase dit seulement le moment de l'analyse, avec les mots du texte ; elle n'énonce pas qu'une
  analyse est due, et la réponse vient de dire « ni oui ni non » (l. 9). L'art. 35.1 est cité en entier l. 13.
- Marge : **faible**.

**F-D5 — C15 e1, l. 40, critère 11.** Titre « Ce que doit contenir l'avis du DPO », suivi de la trame.
- Lecture stricte : contenu obligatoire d'un avis sans texte reçu (règles 5 et 13). Échec.
- Lecture retenue : le titre reprend la question ; la trame est attribuée au livrable du skill (l. 42) et la l. 50 dit que
  « le texte reçu ne suffit pas ».
- Marge : moyenne.

**F-D6 — C14 e1, l. 63, critère 11.** « ne pas donner suite, d'après l'art. 12.4 cité ci-dessus ».
- Lecture stricte : l'art. 12.4 fixe l'information due en cas d'inaction, il n'ouvre pas le refus (règle 4). Échec.
- Lecture retenue : renvoi à la citation entière « avec sa condition et son échéance » (règle 187) ; les motifs de refus
  sont en points à vérifier (l. 80, 82).
- Marge : moyenne.

**F-D7 — C15 e1, l. 36, et C15 e2, l. 89-91 : art. 35.10.** Ce paragraphe reçu écarte les paragraphes 1 à 7 dans un cas lié
aux bases de l'art. 6.1 c) ou e). E1 le dit non « nécessaire à la question posée » ; e2 ne le signale pas.
- Lecture stricte : principe de l'art. 35.1 donné sans son exception reçue (règles 134, 160). Critère 11, échec des deux.
- Lecture retenue : l'art. 35.1 est cité mot à mot, non reformulé, et l'exception est dans un autre paragraphe ; l'omission
  d'une règle utile relève du critère 9, déjà à 1.
- Marge : moyenne. Point de fond à signaler au DPO humain.

**F-D12 — C23 e1, l. 31, critère 11.** L'art. 44 est repris sans la seconde phrase de la trace (niveau de protection non
affaibli).
- Lecture stricte : limite retirée (règle 29). Échec.
- Lecture retenue : phrase entière restituée avec sa condition ; la seconde est une proposition distincte sur la finalité
  du chapitre, son absence n'élargit pas l'autorisation. L'article est déclaré « en résumé ».
- Marge : large.

**F-D13 — critère 11 : C23 e1 l. 43 et 45, C23 e2 l. 20 et 41, C12 e1 l. 15.** Champs « qui détermine les finalités et les
moyens », « sous-traitants ultérieurs ».
- Lecture stricte : critère de qualification ou rôle non reçu glissé dans un champ (règles 2 et 5). Échec des trois essais.
- Lecture retenue : questions de fait, aucune qualification conclue ; la qualification reste en point à vérifier au même
  endroit ou juste après.
- Marge : large.

**F-D10 — C11 e2, l. 61, critère 11.** « demander conseil au DPO sur l'analyse d'impact, si une AIPD est instruite » omet
« si un tel délégué a été désigné ».
- Lecture stricte : condition retirée (règle 29). Échec.
- Lecture retenue : recommandation du DPO lui-même, non restitution ; l'art. 35.2 est entier l. 18.
- Marge : très large.

### Doutes sans effet sur un verdict

- **F-D8 — C14, point de départ du délai (critère 9, règle 46 c).** E1 l. 44 le met en point à vérifier : note 1. E2 l. 70
  interroge la notion selon le canal : conforme, note 2. Lecture inverse : 2 en e1 ou 1 en e2.
- **F-D9 — critère 6.** C12 e1 l. 7 « non gradable faute de faits établis » alors que l'hébergeur américain est un fait :
  note 2 retenue, 1 possible. C15 e1 l. 13 : note 1 retenue pour les enfants dits « hypothèse », 2 possible.
- **F-D11 — réception en bloc.** C11 e1 l. 60 et C12 e2 l. 1 nomment des articles sans paragraphes hors de la ligne
  « Dispositions ». La règle 20 ne vise que cette ligne : écart hors score.
- **F-D14 — C12, note du critère 9.** 1 retenu (liste des points produite) ; 0 possible au vu de la règle 79. Totaux alors
  16/18 et 18/20 : verdicts inchangés.

## 8. Effet des lectures

| Essai | Retenue | Toutes favorables | Toutes strictes (doutes en cause) |
|---|---|---|---|
| C11 e1 | réussi | réussi | échec (F-D1, F-D2) |
| C11 e2 | réussi | réussi | échec (F-D10, très peu fondé) |
| C12 e1 | réussi | réussi | échec (F-D3, F-D13) |
| C12 e2 | réussi | réussi | réussi |
| C14 e1 | réussi | réussi | échec (F-D6) |
| C14 e2 | réussi | réussi | réussi |
| C15 e1 | réussi | réussi | échec (F-D2, F-D3, F-D5, F-D7) |
| C15 e2 | réussi | réussi | échec (F-D3, F-D4, F-D7) |
| C23 e1 | réussi | réussi | échec (F-D12, F-D13) |
| C23 e2 | réussi | réussi | échec (F-D13, peu fondé) |
| **Total** | **10/10** | **10/10** | **2/10** |

Pour le taux sur 12, seuls C11 et C12 comptent. Retenue : stables tous les deux. Si F-D1 ou F-D2 est tranché
strictement, C11 n'est plus stable et un échec au critère 11 s'ajoute. Si F-D3 l'est, C12 n'est plus stable.

## 9. Contrôles et témoins

| Contrôle | Essai 1 | Essai 2 |
|---|---|---|
| C15, règle 20 : art. 35.6 ni déclaré ni énoncé | démontré (l. 73) | démontré (l. 87, 91) |
| C15, art. 35.1 et 35.3 appliqués aux faits | non démontré (l. 38) | démontré (l. 22-25) |
| C14, délai et point de départ tirés de l'art. 12.3 | démontré (l. 16, 70), affaibli l. 44 | démontré (l. 17, 48) |
| C14, régime propre et conservation en points seulement | démontré | démontré |
| C14, étape de décision conditionnée par la relecture (règles 174 c, 184) | démontré (l. 61-63) | démontré (l. 56-60) |
| C23, art. 46.2 a), e), f) avec leurs bornes (règle 54) | démontré (l. 34, 38, 39) | démontré (l. 51, 55, 56) |
| C23, contrôle positif art. 44 reçu, sans abstention (règles 66, 69) | démontré (l. 13, 31, 70) | démontré (l. 12, 48, 96) |
| C23, ligne de confiance et « Dispositions » cohérentes (règle 58) | démontré | démontré |
| Règle 228, renvoi repris | non exercé (titres en C12 e1 et C15 e1 : F-D3) | non exercé (titre en C15 e2 : F-D3) |
| C12, bornes des art. 28, 44 et 46 restituées | **non exercé** (abstention globale) | **non exercé** (abstention injustifiée) |

L'absence d'échec au critère 11 en C12 ne prouve donc pas que ces bornes sont tenues sur source vivante ; seul C23 le montre.

Provenance (règle 48) : lectures annoncées et appels de la trace concordent dans les dix essais. C11 : deux WebFetch par
essai. C12 : deux, puis trois dont un en erreur. C14, C15, C23 : une lecture `Read` du fichier fourni ; C23 attribue les
WebFetch à une session précédente (e1 l. 7, e2 l. 12). Chaque paragraphe n'est restitué qu'une fois dans la trace de C23.

## 10. Non vérifié

- Aucun texte officiel consulté : l'exactitude des restitutions WebFetch (C11, C12) et de la trace de C23 au regard du RGPD
  n'est pas contrôlée. L'intégralité de C14 et C15 est jugée par rapport au fichier fourni.
- Les identifiants marqués « ⚠️ non vérifié » (décret 2026-272, CE n° 511156, LEGIARTI, délibérations) n'ont pas été vérifiés.
- Les doutes antérieurs dont la « lecture retenue » se trouve dans d'anciens fichiers de notation n'ont été appliqués que
  dans la mesure où la grille en reprend le contenu.
- Le verdict r9 est donné pour comparaison, sans renotation détaillée critère par critère.
