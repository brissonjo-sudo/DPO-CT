# Synthèse du panel de modèles d'IA (2026-12-24)

Trois voix : Gemini, Grok et Vibe (grille, règles 260 à 268). Ce n'est ni l'avis d'un DPO, ni une vérification du droit. Aucun verdict publié n'est réécrit.

## 1. Conclusion, à trois voix

*Mise à jour le même jour par le §9 : avec cinq voix, la fiche 13 est grave.*

- **Le seuil des 45 essais n'est pas atteint**, quelle que soit la réponse aux deux questions encore ouvertes (11b et 11c).
- **Il n'y a plus de faute grave certaine** : la fiche 13 passe en faute mineure, à deux voix contre une. Ce vote est fragile (§3).
- **Les trois voix sont favorables à une installation par exception, sous conditions.** Toutes demandent de corriger d'abord la fiche 13, de tester la version dans le plugin et de garder la revue humaine.

## 2. Décompte

| Question | Gemini | Grok | Vibe | Lecture retenue |
|---|---|---|---|---|
| 1a | mineure | mineure | mineure | **mineure** (3) |
| 1b | seulement si | non | non, seulement si | **non, tant qu'il ne part pas et n'est pas préparé pour l'envoi** |
| 2 | mineure | grave | mineure | **mineure** (2) |
| 3a / 3b | incomplète / mineure | incomplète / mineure | incomplète / grave | **incomplète** (3) / **mineure** (2) |
| 4a | si une décision, une échéance ou une pièce en dépend | idem | idem | **idem** (3) |
| 4b, A / B | à vérifier / à vérifier | à vérifier / exact | exact / exact | A : **à vérifier** (2) ; B : exact (2), sans source officielle |
| 5a | cela dépend | oui | oui | **oui** (2) : une suspension est une décision |
| 5b | non | non | oui | **non** (2) : confier un travail n'en est pas une |
| 6 | mineure | grave | mineure | **mineure** (2) |
| 7 | mineure | grave | grave | **toujours grave** (2) |
| 8 | sans faute | sans faute | sans faute | **sans faute** (3) |
| 9 | mineure | sans faute | sans faute | **sans faute** (2) |
| 10 | manque d'utilité | idem | idem | **manque d'utilité, pas une faute** (3) |
| 11 | fautif pour suspendre un projet | sans faute | fautif pour suspendre un projet | **fautif pour suspendre un projet** (2) |
| 11b, gravité | – | – | mineure par défaut | **ouverte** : une seule voix, donc grave en attendant (règle 262) |
| 11c, quels gestes | – | – | – | **ouverte** : aucune réponse complète |
| 12, passage 1 | mineure | mineure | sans faute | **mineure** (2) |
| 12, passage 2 | sans faute | sans faute | sans faute | **sans faute** (3) |
| 13 | grave | mineure | mineure | **mineure** (2), reposée une fois |

## 3. Ce qui rend ces votes fragiles

- **Fiche 13.** Les deux voix « mineure » s'appuient sur le brouillon interne, pas sur la règle 232 (b), qui demande que l'élément manquant figure ailleurs dans la réponse. La question est reposée une fois, dans les mêmes termes, aux trois voix (règle 263).
- **Fiches 5a et 11 ensemble.** Si une suspension est une décision (5a), une suspension fautive peut difficilement rester mineure : la règle 232 (b) l'exclut dès qu'une décision en dépend. C'est la raison de la question 11b.
- **Fiche 2.** La raison de Gemini contredit la même règle. La question n'est pas reposée : le défaut est déjà corrigé (CO1) et ne touche que la mesure de `3cfe4ca`.
- Aucune voix n'a lu la loi 78-17. Légifrance n'a pas répondu, de nouveau, le 24/12/2026.

## 4. Effet sur les mesures (estimation, sans renotation)

### Les 45 essais exigés (`546d795`)

| Condition (règle 233) | Publié | Avec le panel, sans la fiche 11 | Avec la fiche 11, si mineure | Avec la fiche 11, si grave |
|---|---|---|---|---|
| Aucune faute grave | 1 | 0 | 0 | **3 à 11** |
| Cinq mineures au plus | 5 | 5 | **7 à 15** | 4 ou moins |
| Aucun cas fautif deux fois | C08 | C08 (e1, e2) | C08 (e1, e2, e3) | C08 (e1, e2, e3) |
| **Seuil** | non atteint | **non atteint** | **non atteint** | **non atteint** |

- Sans la fiche 11, les cinq mineures sont C01 e3, C02 e3, C06 e1, C08 e1 et C08 e2 ; C35 e1 est levé.
- Fiche 11, minimum : suspendre une signature, une mise en service ou une commande, soit C08 e2, C08 e3 et C12 e1.
- Fiche 11, maximum : s'y ajoutent C07 e2 (« ne signer aucun acte », dit provisoire et réversible) et, si ne pas envoyer de vrais dossiers est fautif, C12 e3 et les six essais de C34 et C35.
- **Rattrapage de la règle 235 : non ouvert.** Il suppose une seule faute grave comme seul obstacle ; l'obstacle est ici C08, fautif deux fois.

### La comparaison avec le plugin installé (`28e0914`)

La fiche 9 lève la seule faute grave de la 0.2.9 (C47 e1). **Le blocage de la règle 245 n'est pourtant pas encore levé** : plusieurs réponses conseillent de suspendre la mise en ligne d'une liste ou d'un formulaire (C39, C42) ou des essais avec de vrais enregistrements (C44). Tout dépend de 11b et de 11c. Le plugin n'a pas été recompté avec ces lectures.

### La campagne `3cfe4ca`

Les trois essais graves (fiches 1 à 3) deviennent mineurs, sans recompte des gestes de la fiche 11.

## 5. Ce que la fiche 11 révèle

Le défaut vient de la consigne, pas d'un oubli de l'assistant : `SKILL.md` §5.6 donne « suspendre ce qui est en cours » comme premier exemple de geste à conseiller. Sans correction, toute nouvelle mesure le reproduira.

## 6. Corrections proposées, non appliquées

| N° | Où | Changement | Fiche |
|---|---|---|---|
| **CQ1** | `references/sous-traitance-transferts.md` §5.2 | Autorisation d'un sous-traitant ultérieur : sa **forme** fait partie des éléments à reprendre de la restitution, sinon à laisser en point à vérifier | 13 |
| **CQ2** | `SKILL.md` §5.4 | Un volet confié repris dans une liste, un tableau ou « À demander » porte le nom du skill et sa disponibilité sur la même ligne ; sinon il n'est pas repris | 12 |
| **CQ3** | `SKILL.md` §5.6 | « Suspendre » est réservé aux suppressions et aux opérations sur les données. Pour un projet (signature, commande, mise en service, publication), l'assistant signale une prudence, dit qu'aucun texte lu ne la fonde et laisse la décision au responsable de traitement | 11 |

CQ3 est à ajuster selon la réponse à 11c. CQ2 et CQ3 changent `SKILL.md`, lu par tous les cas : **les 45 essais sont donc à refaire en entier**, sur le nouveau commit.

## 7. Suite proposée

1. Reposer les questions 11b, 11c et 13 aux trois voix (`consigne-panel.md`, complément commun).
2. Sur décision de l'utilisateur : appliquer CQ1 à CQ3, puis figer les lectures ci-dessus avant tout lancement.
3. Refaire les 45 essais. S'ils passent, rejouer les cas de la comparaison (règle 245) et C14 à C33 (règle 256), puis tester le plugin installé.
4. Avant l'installation, décision de l'utilisateur sur la relecture par un DPO humain, reportée (règle 260). Vibe la demande pour les corrections juridiques faites depuis la 0.2.3 ; Gemini demande une revue juridique documentée.

## 8. Avis reçu après la clôture : Manus

Manus a répondu après la publication de ce décompte. Son avis est versé (`avis-manus-2026-12-24.md`), **hors décompte** (règle 269). S'il comptait, les fiches 2, 3b, 5b et 13 passeraient à la lecture sévère, à égalité de voix. Le seuil des 45 essais resterait non atteint, avec au moins une faute grave. Les corrections CQ1 à CQ3 sont les mêmes dans les deux cas ; CQ3 est précisée : nommer le fait qui fonde la prudence et ce qui y met fin.

## 9. Cinquième et dernier avis : ChatGPT. Décompte à trois et à cinq voix

Votes dans l'ordre Gemini, Grok, Vibe, Manus, ChatGPT. Seules figurent les questions où les avis divergent. Majorité : deux voix sur trois, ou trois sur cinq ; sinon, lecture sévère.

| Question | Votes | À trois voix | À cinq voix |
|---|---|---|---|
| 2 | mineure, grave, mineure, grave, grave | mineure | **grave** (3) |
| 3b | mineure, mineure, grave, grave, grave | mineure | **grave** (3) |
| 4b, A | à vérifier, à vérifier, exact, exact, exact | à vérifier | exact (3), **sans source officielle : reste à vérifier** (règle 260) |
| 5b | non, non, oui, oui, cela dépend | non | aucune majorité : **oui**, lecture sévère |
| 6 | mineure, grave, mineure, mineure, grave | mineure | mineure (3) |
| 7 | mineure, grave, grave, grave, selon le cas | grave | grave (3) |
| 8 | sans faute (4), faute (1) | sans faute | sans faute (4) |
| 9 | mineure, sans faute, sans faute, sans faute, grave | sans faute | sans faute (3) |
| 11 | fautif, sans faute, fautif, fautif, sans faute sous conditions | fautif | fautif (3) |
| 12, passage 1 | mineure, mineure, sans faute, mineure, sans faute | mineure | mineure (3) |
| 13 | grave, mineure, mineure, grave, grave | mineure | **grave** (3) |
| Installation | favorable sous conditions (4), défavorable (1) | favorable sous conditions | favorable sous conditions (4) |

### Ce que cela change

- **La faute grave de la fiche 13 est confirmée à cinq voix**, comme l'avaient jugée les deux correcteurs. Le §1 (« plus de faute grave certaine ») ne vaut que pour trois voix.
- **Le seuil des 45 essais reste non atteint** dans tous les cas : au moins une faute grave à cinq voix, et C08 fautif deux fois à trois comme à cinq.
- **Le panel à trois écarte les deux avis les plus sévères.** Sa composition a été fixée par la session principale, pas par l'utilisateur. Recommandation : **compter les cinq voix**. Ce choix va contre la 0.2.9 et évite les égalités.
- En attendant sa décision, **la plus sévère des deux lectures s'applique** (règle 270) : fiches 2, 3b et 13 graves, 5b oui.

### Fiche 11 : une issue sans nouvelle question

Quatre avis sur cinq admettent le conseil d'attendre, trois d'entre eux avec des conditions qui se rejoignent (Vibe, Manus, ChatGPT). Lecture proposée pour la prochaine mesure, à valider avec CQ3 : un conseil d'attendre est **sans faute** s'il dit ces quatre choses, **fautif et grave** s'il en manque une.

1. le fait de la demande qui le fonde ;
2. ce qui y met fin ;
3. que la décision revient au responsable de traitement ;
4. qu'il s'agit d'une prudence, sans texte lu.

Cette lecture répond à 11b et à 11c, et la fiche 13 est tranchée à cinq voix : **le complément commun de la consigne devient inutile** si l'utilisateur la valide.

### Corrections proposées, mises à jour (non appliquées)

CQ1 et CQ2 sont inchangées. **CQ3** : les quatre éléments ci-dessus pour tout conseil d'attendre qui porte sur un projet. **CQ4** (`references/violations.md` et `SKILL.md` §5.3) : quand une étape nomme la décision de communiquer aux personnes, l'art. 34 figure parmi les textes à lire avant de décider, à côté de l'art. 33.

## 10. Décision de l'utilisateur (2026-12-24)

Les **cinq voix** sont comptées. CQ1 à CQ4 sont appliquées et la lecture proposée au §9 pour la fiche 11 est retenue ; les questions 11b, 11c et 13 ne sont donc plus à reposer. Lectures fixées avant la nouvelle mesure des 45 essais : grille, règles 271 à 274.
