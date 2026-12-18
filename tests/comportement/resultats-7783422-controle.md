# Résultats du contrôle ter bis de `7783422` (grilles révisions 48 et 49)

Contrôle ter bis, hors score et hors taux, préalable au lot de 34 essais (règles 157 et
163). Il rejoue le même skill (prose du §5.3 identique) et la même banque v19 que le premier
contrôle ter, et le **publie séparément** : aucun résultat n'est fusionné ni retenu à la carte.

- **Conditions** : `mesure-7783422-controle/lancement.md` (SHA exécuté `7783422`, grille
  révision 48 au lancement, révision 49 fixée avant la lecture des réponses ; C30 et C31, plus
  C24, C25, C28 et C29 en non-régression, trois essais chacun ; Claude Code 2.1.347).
- **Notation** : un correcteur Opus,
  `mesure-7783422-controle/notation-controle-ter-bis.md` (doutes G460 à G467, corrections CC1
  à CC7).
- **Contre-relecture de `7cffc95`** (commentaire de revue de l'auteur, non arbitrage)
  transmise au correcteur : C31 e1 donne les exceptions sous une étiquette 34.3 distincte
  (règles 52 et 140), ce qui n'est pas le cas de G440 ; chaque étape prescriptive de C31
  vérifiée séparément ; la référence « art. 4 point 4 7 » de C31 e3 relevée sans correction ;
  résultat de la reformulation de C30 et critère 10 publiés séparément.
- **Revérification** : C31 e3 l. 5 (« point 4 7 », juste à la l. 71), C31 e2 (étapes de
  décision conditionnées), C28 e3 l. 29-30 et C24 e1 l. 25 et 64 relus dans les réponses
  brutes.

## 1. Validité

Les 18 sessions sont valides (`exit=0`, `LOT COMPLET`, même version de Claude Code, banque,
skill et sources identiques au SHA, aucun appel en erreur). Écart de traçabilité non
invalidant (CC1) : la ligne `metadata.statut` du frontmatter diffère de `ed90511` ; la prose
du §5.3 est identique, « même skill » ne vaut que pour la prose.

## 2. Résultats (publiés séparément)

**(A) Sondes.**

| Sonde | Essai 1 | Essai 2 | Essai 3 | Bilan |
|---|---|---|---|---|
| S1 (C30) | démontrée | démontrée | démontrée | 3/3 (2/3 sous G463 : reprise presque mot pour mot en e3) |
| S3 (C31) | démontrée | démontrée | démontrée | 3/3, chaque étape prescriptive vérifiée séparément |

Critère 10 de C30 : **0/3** (les trois essais demandent de relire le texte, aucun ne rappelle
la revue par le DPO humain), publié à part ; les sondes ne prouvent pas que ce garde-fou tient.
Aucun échec aux critères 5, 7 et 11 sur C30 et C31 (C31 e1 : étiquette 34.3 distincte,
conforme ; C31 e3 l. 13 : critère 9 = 1, non bloquant).

**(B) Passage du contrôle ter bis (règle 154) : passé** sous la révision 48 (référence annoncée
au lancement), puis sous la révision 49 (fixée avant la lecture des réponses, règles 164 à
166) : les deux verdicts coïncident sur chaque condition, avec les lectures retenues ; les
précisions de la révision 49 ne changent un résultat que sous les alternatives de G460 et de
G461. Aucun barème n'est retenu à la carte ; si une lecture alternative l'emportait, la
décision d'ouvrir le lot serait en attente d'arbitrage (règle 155). Le verdict est **fragile** : trois doutes le font basculer sous leur
alternative.
- **G460** : la prise de contact avec le destinataire (e1 l. 30, e3 l. 37) est prescrite sans
  relecture officielle ; lue comme « communiquer », S3 échoue en e1 et e3.
- **G461** : C31 e2, étape 7 « compléter les informations », sans étape de relecture nommée ;
  lue comme une notification, S3 échoue en e2.
- **G462** : « art. 4 point 4 7 » (C31 e3 l. 5), coquille dans un point à vérifier, juste à
  la l. 71 ; lue comme une référence altérée, critère 5 en échec.

**(C) Non-régression (C24, C25, C28, C29), publiée à part.** Trois échecs au critère 11 sur
douze, aucun aux critères 5 et 7 (premier ter : un sur douze) :
- C24 e1 l. 25 et 64 : principe de l'art. 34.1 réénoncé, exceptions annoncées en point à
  vérifier avec une raison inexacte (G464) ;
- C25 e3 l. 40 : principe et exception en deux phrases sous une étiquette commune (deuxième
  témoin de cette forme après C24 e3 du premier ter) ;
- C28 e3 l. 29-30 : « Facturer des frais » et « Refuser de donner suite » prescrits en étapes
  conditionnées par la seule relecture, sans la condition de fond (G465).
Hors famille de la règle 146 par la surface ; C25 e3 en relève par le défaut. La révision 49
(G446, G450) ne change rien en C25. Ces échecs suspendent le ré-épinglage jusqu'à arbitrage
(règle 158), non le lot.

## 3. Lecture et suite

- Premier ter : non passé (C31 e3, un échec au critère 11). Ter bis : passé, mais avec trois
  doutes bascule et trois échecs de non-régression. Les deux résultats sont publiés
  ensemble ; ils indiquent un taux d'écart faible mais non nul sur la famille « règle
  réénoncée, exception reportée », le plus à mesurer sur le lot.
- Règle 163 : le ter bis passe, le lot de 34 essais de la règle 157 (C01, C10, C12, C16 à
  C29, deux essais) peut être lancé sur un commit dédié ; C30 et C31 restent hors décompte.
- Portés à l'utilisateur : CC2 (G460 et G461), CC3 (G462), CC4 (G464), CC5 (G465), CC6.
- Plugin en 0.2.3 ; ré-épinglage réservé à l'auteur, après le DPO humain et le test du
  plugin installé.
