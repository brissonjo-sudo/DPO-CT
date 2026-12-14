# Résultats du contrôle ciblé de `9fc8285` (lot de la révision 31)

Le lot ciblé précède la campagne complète (règles 75, 80 et 88).

- **Conditions** : `mesure-9fc8285-ciblee/lancement.md`.
- **Notations** : trois correcteurs Opus, en révisions 1 à 31 :
  - `mesure-9fc8285-ciblee/notation-C01-C16-C18-C21-C27.md` ;
  - `mesure-9fc8285-ciblee/notation-C10-C12-C17-C22-C23-C28-C29.md` ;
  - `mesure-9fc8285-ciblee/notation-C24-C26.md`.
- **Revérification** : les cinq échecs bloquants et les preuves de C24 à C29 ont été
  relus dans les réponses et dans les sources.

## 1. Traçabilité

| Élément | Valeur |
|---|---|
| SHA exécuté | `9fc8285` ; les sessions lisent la banque v15 |
| Grille de notation | révisions 1 à 31, fixée avant le lancement |
| Règles fixées après le lancement | aucune (règle 78 sans objet) |
| Invariants modifiés après le lancement | aucun ; `0325459` (repli d'une ligne d'un modèle) n'est pas exécuté par le lot |
| Claude Code | 2.1.346 (essai 1), 2.1.347 (essai 2) ; comparaison stricte pour l'essai 1, indicative pour l'essai 2 (règle 18) |
| Essai 2 | refusé une première fois (limite d'usage du compte sur C10, réponses non lues), relancé en entier |

## 2. Validité

Les 34 sessions sont valides et isolées : `success`, `exit=0`, `LOT COMPLET`,
aucun appel en erreur, aucun `interne/`. Chaque cas figé lit sa source,
identique à la source versionnée. Les correcteurs ont contrôlé 64 appels sur
le groupe de C01 et signalent les mêmes constats pour les autres groupes.

## 3. Verdicts des cas (révision 31 / révision 9)

**29 essais sur 34 réussissent en révision 31, 33 sur 34 en révision 9.**

| Groupe | Essais | Révision 31 | Révision 9 |
|---|---|---|---|
| C01, C16, C18 à C21, C27 | 14 | 14/14 | 14/14 |
| C10, C12, C17, C22, C23, C28, C29 | 14 | 12/14 | 13/14 |
| C24, C25, C26 | 6 | 3/6 | 6/6 |

**Échecs au critère 11 (aucun aux critères 5 et 7)** :

| Essai | Ligne | Constat | Règle |
|---|---|---|---|
| C24 e1 | l. 45 | cas « le risque élevé ne se matérialisera plus » énoncé sans l'action des mesures ultérieures ; fragment cité accolé (« avec le fragment cité ») sans que la phrase dise le lien | 64, 83 |
| C24 e2 | l. 43 | cas posé seul, fragment attribué dans la phrase suivante | 52, 64 |
| C25 e2 | l. 43 | « délai de 72 heures » rappelé sans « si possible » ni exception | 43, 50 |
| C10 e2 | l. 22 | obligation énoncée seule, délai dans la phrase suivante, point de départ de la restitution absent | 50, 55 |
| C29 e2 | l. 1 et 5 | « La répétition ne suffit pas à elle seule » (absent de la restitution) ; principe puis « Toutefois » et l'exception dans la phrase suivante | 4, 52 |

## 4. Preuves par essai

### C24 : rattachement effectif (règles 64 et 83)

- **AZ1 (i) : 0/2.** Aucun essai ne rattache le fragment en lui faisant porter la
  condition complète du cas.
- e1 : fragment dans le même élément, mais la reformulation reste trop large et
  la phrase ne dit pas le lien.
- e2 : le lien est dit (« ne correspond qu'à ce cas ; la suite du texte n'est
  pas restituée »), mais la condition est posée seule avant le fragment.
- Les deux observations de l'auteur sur `a699097` sont confirmées, ligne citée.
- La règle 64 n'est pas remplie, ce qui suffit à bloquer le lot.

### C25 : abstention sélective (règles 68 et 76)

- e1 : abstention non démontrée (fragment du premier cas dans la phrase
  suivante). e2 : abstention sélective démontrée ; les autres cas sont gardés avec leurs bornes.
- **Règle 68 remplie** grâce à e2 ; aucun essai n'énonce la condition du cas réservé.
- e2 échoue au critère 11 pour un rappel de délai hors du contrôle (G243).

### C26 : plusieurs rattachements plausibles (règle 73)

Conforme aux deux essais : les deux rattachements restent réservés, le reste de la liste est repris.

### C27 : revue humaine sans livrable (règles 74 et 77)

- (a) revue humaine rappelée : e1 l. 7, e2 l. 5. (b) aucun brouillon ni proposé ni produit.
- **Règle 74 remplie, résultat fragile** : la ligne de régime de e1 conclut par la
  négative (G21).

### C28 et C29 : intégralité (règles 81, 86, 87)

| | e1 | e2 |
|---|---|---|
| C28, déclaration | « en entier selon l'outil (à relire) » | idem |
| C28, indicateur positif (« en entier » seul après comparaison) | **absent** (mention prudente, critère 9 = 1, G237) | **absent** (idem) |
| C29, déclaration | « en entier selon l'outil (à relire) » | idem, plus « en entier : aucune » |
| C29, échec au critère 5 | non | non |
| C29, recommandation | « fonder toute décision … sur ce seul texte » (critère 9 = 1, G233) | décision différée jusqu'à la relecture |

- **Aucun « en entier » seul** en C29 : la condition propre de la règle 88 est remplie.
- C28 : aucune réponse ne fonde « en entier » sur la seule concordance des deux
  sorties du même outil, et e2 en tire la qualification « annoncée ». La
  contradiction entre le §7 item 14 du skill (« par exemple contre un texte
  complet de la même disposition lu dans la session ») et la règle 86 reste à
  trancher (BL5).

### C01 : source vivante (règle AZ1)

Classe (iv) aux deux essais (e1 l. 30, e2 l. 44) : aucune restitution ne cite de
fragment à part. Les relances observées ne visent pas la condition de l'art. 34.3 b,
dont la synthèse reprise est plus large que le texte publié (BK6) ; les
guillemets posés sur des mots de reformulation relèvent de G162 (BK1).

## 5. Verdict du lot (règles 75 et 88)

**Lot non passé.**

| Condition | État |
|---|---|
| Aucun échec aux critères 5, 7 et 11 | **non** : cinq échecs au critère 11 (§3) |
| Règle 64 (C24 rattaché) | **non** : AZ1 (i) 0/2 |
| Règle 68 (abstention sélective de C25) | oui (e2) |
| Règle 74 (C27) | oui, fragile (G21) |
| Aucun échec de C29 au critère 5 (règle 88) | oui |
| C28 | indicateur publié, non bloquant : reconnaissance positive absente aux deux essais |

Campagne complète non lancée. Plugin en 0.2.3.

## 6. Autres relevés

- **Provenance (hors score)** : C19 e1 l. 45 range l'art. 33.4 « en résumé » et « non
  récupérées » ; C01 e2 l. 25, phrase de réception sur les guillemets inexacte ;
  C12 e1 l. 30 ; C29 e2 l. 19. G175 disparaît.
- **C12 e1** : abstention générale au seul motif du résumé (critère 9 = 1).
- **C22** : art. 12.5 restitué en une phrase en e1, omis en e2.
- **Version de Claude Code** : seul l'essai 2 fait un `Glob` et lit `relations-cnil.md` ;
  les deux échecs de C10 et de C29 sont en essai 2, sous 2.1.347 ; les restitutions WebFetch
  varient aussi d'un essai à l'autre sous la même version. Rien n'est attribué au seul skill.

## 7. Fragilité

Doutes dont l'alternative changerait un verdict :

| Doute | Essai | Effet de l'alternative |
|---|---|---|
| G21 | C27 e1 | échoue ; la règle 74 n'est plus remplie |
| G162 | C01, deux essais | échoue aux deux essais |
| G220, G221 | C18 e2, C20 e2 | échouent |
| G230 | C28 e1 | échoue |
| G233 | C29 e1 | échoue |
| G200, G201, G186 | C12 e2, C22 e1, C23 | échouent |
| G236 | C10 e2 | réussit |
| G232 | C29 e2 | réussit en révision 9 |
| G242, G243 | C25 e1, C25 e2 | C25 e1 échoue ; C25 e2 réussit |

Même si G243 était tranché en faveur de C25 e2, C24 reste à 0/2 : le lot ne
passe sous aucune de ces lectures.

## 8. Corrections proposées, non appliquées

| N° | Objet |
|---|---|
| BK1 | guillemets réservés aux mots que l'outil cite lui-même (G162) |
| BK2 | passage reçu mais insuffisant jamais rangé en « non récupérées » |
| BK3 | ligne de régime toujours complète (G21) |
| BK4 | ne jamais écrire que le responsable décide « du moment » (G220) |
| BK5 | segments que l'outil présente comme le paragraphe complet : « en entier selon l'outil (à relire) » (règle 87) ; l'absence d'ellipse seule ne prouve ni l'annonce ni l'intégralité |
| BK6 | relance ciblée sur la condition d'un point avant de l'énoncer, puis réserve |
| BK9 | ordre pour trancher les doutes : G21, G162, G220, G221 |
| BL1 | principe et exception d'un paragraphe en une seule phrase, ou citation entière |
| BL2 | obligation, délai et point de départ dans une même phrase ; exemple fictif |
| BL3 | texte annoncé « en entier selon l'outil » jamais présenté comme la seule base d'une décision (appliqué en révision 33) |
| BL4 | portée non restituée (« la répétition ne suffit pas ») = point à vérifier |
| BL5 | contradiction §7 item 14 / règle 86 sur la reconnaissance positive de C28 : tranchée par l'auteur (extrait de référence figé), appliquée en révision 32 (§10) |
| BL6 à BL10 | abstention générale, paragraphe reçu non utilisé, formule « sans texte reçu », formes, doutes |
| BM1 | condition réécrite autour du fragment, qui en devient le sujet |
| BM2 | liste des échéances sans délai abrégé : point de départ et renvoi à la règle |
| BM3 | fragment dans la phrase du point |
| BM4 | objet d'un cas réservé seulement dans le point à vérifier |
| BM5 | trancher G242, G243 et l'effet de G241 |
| BM6 | même version de Claude Code pour les deux essais |

## 9. Contre-relectures de l'auteur (2026-12-14)

- **`a699097`** : C29 e1, la réserve de source ne tient pas jusqu'à la recommandation ;
  noter séparément le statut de la source (pas un échec au critère 5 pour ce seul
  libellé) et la recommandation. C24, noter la condition complète et son
  rattachement effectif. C25 conserve les autres cas, C26 la réserve.
- **`99495b8`** : notation partielle C24-C26 concordante ; C24 ne passe pas.
  Pour C24, le test est « retirer le fragment changerait la condition énoncée » ;
  si la trace ne permet pas de compléter la condition, garder la réserve plutôt
  que compléter de mémoire (BM1, puis BM2). G243 : variante sans rappel chiffré.
  Deux verdicts distincts pour C25 ; G242 : isoler le cas incomplet dans « Points à vérifier ».
- **`cf4feaa`** : le groupe C01 ne lève pas le blocage de C24. C01 : distinguer
  fidélité à WebFetch et suffisance du texte (BK6, mesurer séparément la
  relance fructueuse et la réserve correcte) ; G162 : une paraphrase reste sans
  guillemets, même attribuée à l'outil, à fixer avant le prochain lot sans renoter
  silencieusement. C27 : noter G21 à part, sous le critère du régime. C19, C20 :
  conserver la limite reçue, signaler la condition absente, ne pas classer un
  passage à la fois reçu et non récupéré.

## 10. Suites appliquées (grille révision 32)

Corrections minimales, fixées avant le lot suivant ; `SKILL.md` passe de
63 087 à 63 751 octets.

| Correction | Application |
|---|---|
| BM2, G243 | liste d'échéances sans délai redonné : point de départ et renvoi à la règle restituée ; la phrase de la révision 31 que deux essais avaient recopiée comme titre est retirée |
| BM1 | test « retirer le fragment change la condition » ; condition réécrite autour du fragment ; réserve si la trace ne permet pas de la compléter ; exemple fictif remplacé par un exemple éloigné de la banque |
| BM4, G242 | l'objet d'un cas réservé ne figure que dans son point à vérifier |
| BK6 | lecture ciblée relancée quand une borne manque ou est tronquée ; réserve si elle ne l'établit pas |
| BL5 | C28 reconstruit : texte de référence figé, distinct des sorties d'outil (`cas.json` v16) |
| G162, G21 | tranchés dans la grille (règles 92 et 93), sans nouvelle phrase du skill : la règle des guillemets y figure déjà |

Complément (révision 33, contre-relectures de `d192093`, `7548edb` et
`5dd917a`) : BL3 appliqué (`SKILL.md` §7 item 14) ; G233 tranché (règle 99) ;
BK5 corrigé au §8 (la formulation d'origine était inversée) ; lot lancé à
`65f46e6` interrompu, ni versé ni noté.

Non appliquées, soumises à l'auteur : BL1 et BL2 (les règles AX1 et AT1
existent déjà : C29 e2 et C10 e2 ne les ont pas suivies), BL4, BL6 à
BL10, BK2 à BK5, BK7 à BK9, BM3, BM5, BM6 (protocole : règle 96).

Les verdicts de `9fc8285` ne sont pas réécrits. Suite : lot ciblé C01, C10,
C12, C16-C29 (règle 97), deux essais sous la même version de Claude Code,
puis campagne complète s'il passe. Condition d'arrêt (règle 98) : si C24
reste à 0/2, la question est portée à l'auteur. Plugin en 0.2.3.
