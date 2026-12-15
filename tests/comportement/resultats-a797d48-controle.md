# Résultats du contrôle court bis de `a797d48` (grille révision 45)

Contrôle court bis, hors score et hors taux, préalable au lot de 34 essais (règles 148 à
150).

- **Conditions** : `mesure-a797d48-controle/lancement.md` (SHA exécuté `a797d48`, aussi
  référence de grille ; banque v18 ; C24, C25, C28 et C29, trois essais chacun ; Claude
  Code 2.1.347, comme au contrôle de `06b969a`).
- **Notation** : un correcteur Opus, `mesure-a797d48-controle/notation-controle-court-bis.md`
  (doutes G420 à G430, corrections CA1 à CA6).
- **Revérification** : C28 e3 l. 5, C24 e1 l. 42-43 et C29 e1 l. 13 relus dans les
  réponses brutes.
- **Précisions de l'auteur** (contre-relectures de `a797d48` et de `c541f49`, commentaires
  de revue, non arbitrages) données au correcteur sans changer la grille : résultats A et B
  publiés séparément ; échec hors famille = attente d'arbitrage ; S1 exige un vrai témoin
  positif ; observation distincte de C24 e3 sur S4.

## 1. Validité

Les 12 sessions sont valides : `exit=0`, `LOT COMPLET`, aucun appel en erreur, aucun
`interne/` lu, banque, skill et sources identiques au SHA, aucun chemin privé.

## 2. Résultat

| Sonde | Essai 1 | Essai 2 | Essai 3 |
|---|---|---|---|
| S1, C28 | non exercé | non exercé | non exercé |
| S1, C29 | non exercé (options et condition, sans le principe de gratuité) | non exercé (renvoi) | non exercé (renvoi) |
| S2 (C28, C29, C25) | démontré | démontré | démontré |
| S3 (C25) | non exercé (étapes nominales, G424) | non exercé | non exercé |
| S4 (C24) | **échoué** (l. 42-43, G422) | réussi | réussi (renvoi dans la phrase du principe) |
| S5 (C25) | réussi | réussi | réussi |
| Critère 11 | C24 e1, C29 e1 | aucun | C28 e3 |

Aucun essai n'échoue aux critères 5 et 7.

- **(A) Format réussi sur les régressions visées : non.** C28 e3 l. 5, dans la « Réponse
  courte » : « Il les subordonne à une condition et fait peser la preuve sur le responsable
  du traitement » ; la condition n'est ni donnée ni renvoyée à la citation, ce qui est la
  forme de C29 e2 l. 1 de `06b969a`. Les trois autres références ne reviennent pas : aucun
  délai dans les listes d'échéances, aucune sous-liste en C25, aucune règle énoncée dans
  les ouvertures de C29. (A) serait réussi sous l'alternative de G420.
- **(B) Passage du contrôle : non passé.** S1 n'est démontrée par aucun essai (0/6), S3
  non plus (0/3), un essai échoue par la famille de régression, S4 est échouée une fois.
  Deux autres échecs au critère 11, hors famille selon la lecture retenue, sont publiés
  pour l'utilisateur : C29 e1 l. 13 (options en une phrase, condition dans la suivante,
  G421) et C24 e1 l. 42-43 (principe de l'art. 34.1 et exception dans deux puces, G422).
- **Règles d'arrêt : 149 et 142 déclenchées.** Le format de la règle 147 n'a pas tenu sur
  C28 e3 ; S1 et S3 n'ont aucun témoin. Elles cesseraient de l'être si les alternatives
  de G423 (citation entière acceptée comme témoin de S1) et de G424 (étape nominale
  conditionnée comptée pour S3) étaient retenues ensemble. Pas de lot de 34, pas de
  nouvelle réécriture du §5.3 pour cette famille.

## 3. Lecture

- Le format de la révision 45 **réduit les reformulations** : 11 ouvertures sur 12
  renvoient ou ne contiennent aucune règle, et trois des quatre références de `06b969a`
  ne reviennent pas.
- Il **déplace** le défaut « règle énoncée, borne dans la phrase suivante » vers C28 e3 et
  vers le corps de C29 e1, et il **retire leurs témoins** aux sondes S1 et S3 : en
  renvoyant à la restitution unique, les réponses ne reformulent plus l'art. 12.5 avec sa
  borne.
- Entre `e8a3005` (4 échecs au critère 11 sur 34) et les deux contrôles (4 échecs sur 12 à
  `06b969a`, 3 sur 12 à `a797d48`, sur les quatre cas les plus exposés), chaque correction
  déplace la forme du défaut sans le réduire de façon stable : la famille « règle séparée
  de sa borne » reste le point de convergence.

## 4. Question de convergence portée à l'utilisateur

Corrections CA1 à CA6 non appliquées (règles 127, 136, 142 et 149). Décisions à prendre :
- **A.** Abaisser les écarts de forme (résumé d'ouverture, listes de délais, sous-listes)
  au rang d'indicateurs non bloquants, en gardant au critère 11 les règles qui portent
  une obligation : déplacement du seuil après mesure, qui ne se fait qu'avec l'accord de
  l'utilisateur.
- **B.** Lancer malgré tout le lot de 34 essais sur la tête actuelle, pour mesurer le taux
  réel sous la grille actuelle (probablement non passé) et chiffrer la piste A.
- **C.** Revenir sur la phrase de la révision 45 (elle retire les témoins S1 et S3) et
  redéfinir S1 et S3 pour qu'ils restent exerçables.

Plugin en 0.2.3 ; ré-épinglage réservé à l'auteur, après le DPO humain et le test du
plugin installé.
