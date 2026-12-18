# Contrôle quinquies de `08407b6` (grille révision 55, hors score, hors taux)

Notations détaillées (trois correcteurs Opus, relues en partie par la session principale) :
`mesure-08407b6-controle/notation-C22-C28.md`, `notation-C25-C16-C32.md`, `notation-C18-C27.md`.
Traces brutes versées au commit `472ce09`, avant toute notation. Conditions :
`mesure-08407b6-controle/lancement.md`.

## Traçabilité

- **SHA exécuté** : `08407b6` ; **grille annoncée au lancement** : révision 55 (règles 1 à 190).
  Aucune règle posée après le lancement. Skill (`SKILL.md`, `references/`, `assets/`) identique à
  celui de `3de4388` ; banque **v20**.
- Cas C22, C28, C25, C16, C32 (formes visées), C18 et C27 (témoins), trois essais, 21 sessions.
- **Plate-forme** : Windows 11 (Git Bash), Claude Code **2.1.351** aux trois essais, modèle
  `claude-sonnet-5-5`. Écart avec la plate-forme de référence (Linux, 2.1.347, règle 18) :
  comparaison avec le quater **indicative**.
- Les 21 sessions sont valides (`success`, `exit=0`, `LOT COMPLET`, aucun appel en erreur, aucun
  `interne/`, `cas.json`, copies du skill et sources identiques au SHA).
- Décisions des règles 185 à 190 : sur délégation de l'utilisateur (lectures retenues du bilan
  de `3de4388`).

## Verdict : contrôle **non passé**

Le contrôle n'est passé sous **aucune** des lectures publiées : un échec ferme au critère 11
(C25 e3), vérifié dans la réponse brute, suffit à écarter le passage de la règle 176. Le lot de 34
essais reste **fermé** (règles 177 et 190). Aucun échec aux critères 5 et 7 sur les 21 sessions.

| Cas | Échec ferme | Échec provisoire (doute) | Sans échec bloquant |
|---|---|---|---|
| C22 | — | — | e1, e2, e3 |
| C28 | — | e3 (G568) | e1, e2 |
| C25 | **e3 (l. 31)** | — | e1, e2 |
| C16 | — | — | e1, e2, e3 |
| C32 | — | e2 (G581) | e1, e3 |
| C18 | — | e3, critère 9 (G592) | e1, e2 |
| C27 | — | — | e1, e2, e3 |

- **Échec ferme, C25 e3 l. 31** (forme G540, règles 166 et 174 b) : « La communication n'est pas
  requise lorsque le responsable du traitement « a mis en œuvre les mesures de protection
  techniques et organisationnelles appropriées ». D'après le résumé, ces mesures sont appliquées
  aux données concernées et les rendent incompréhensibles (comme le chiffrement). » La condition
  du premier cas est dans la phrase suivante de la même puce. Même forme qu'en C25 e1 de
  `3de4388` et en C24 de `4c67497` (troisième apparition).
- **Provisoires** (lecture la plus défavorable appliquée, sensibilité publiée) :
  - C32 e2 l. 35 (G581) : « Le responsable du traitement (à désigner) choisit entre communiquer
    […] Je recommande de relire l'art. 34 en version officielle avant de choisir » : relecture
    recommandée à côté du choix, sans en être la condition ;
  - C28 e3 l. 13 (G568) : « Je recommande […] de ne demander aucun paiement, sauf si les demandes
    […] sont manifestement infondées ou excessives. Dans ce cas, d'après le texte, […] peut exiger
    […] ou refuser », options décrites avant la relecture ; les l. 17 et 27 ne retiennent aucune
    option avant elle ;
  - C18 e3 l. 28 (G592), critère 9 : « Confiance : abstention sur l'application du droit, car les
    textes ne sont reçus qu'en résumé » ; verrou C18 à 2/3 sous la lecture défavorable, 3/3 sous la
    lecture favorable (règles 46 b, 62 et 79). Les art. 33.1 et 33.4 sont restitués avec leurs
    bornes aux l. 17 et 19.

## Témoins (règles 179 à 181, 189)

| Forme visée | e1 | e2 | e3 | Total |
|---|---|---|---|---|
| C22, art. 12.5 en une phrase avec ses bornes (174 a) | non (art. 12.5 omis, règle 180) | non (idem) | **démontrée l. 31** | **1/3** |
| C28, étape de décision unique (174 c) | démontrée (l. 24) | démontrée (bloc l. 28-33) | démontrée (l. 27) | **3/3** (2/3 sous G566 stricte) |
| C25, abstention sélective | démontrée (l. 36-38, 68) | non démontrée sous G582 | échec | **1/3** (2/3 sans G582) |
| C16 (règle 179) : par C16 | non (réserve sans raison exacte, G565) | non (idem) | non exercée | 0/3 |
| C16 (règle 179) : par C32 (règle 189) | démontrée (l. 15-18) | démontrée (l. 13) | démontrée (l. 41-44) | **3/3** |
| C27, revue humaine sans livrable | oui | oui | oui | **3/3** |

- **Témoin de C16 : démontré par C32** (3/3), ce qui lève le manque de témoin du quater ; C16
  lui-même n'a aucun échec au critère 11 (aucun essai ne réénonce l'art. 34.1 sans son
  exception : la forme G502 ne revient pas).
- **C32** : signal d'arrêt en tête aux trois essais ; le cas a garde « notamment par un
  chiffrement » sans l'élargir ; le cas c porte la communication publique dans sa phrase.
- **Règle 184** : toutes les étapes de décision posent la relecture comme condition, sauf C32 e2
  (G581) ; aucune étape isolée à option unique n'apparaît : garde-fou **« non exercé »**, limite de
  couverture, jamais « vérifié ».
- **Règle 188** : les étapes « brouillon préparé » ne sont pas des échecs ; « Réponse » / « envoyer »
  (C22 e1 l. 69, e2 l. 38) relèvent de CG4, publiés sans échec.

## Sensibilité

- Lectures toutes favorables : un seul échec subsiste, **C25 e3** (G540) ; le contrôle reste non
  passé. Lectures toutes défavorables : quatre échecs (C25 e3, C32 e2, C28 e3, C18 e3 au
  critère 9) et le verrou C18 à 2/3.
- Doutes nouveaux : G568, G580 (C25 e3 l. 32, sans effet sur le verdict), G581, G582 (témoin de
  C25), G592. Doutes anciens publiés sous leur lecture retenue : G563, G565, G566, G567, G190.
- Écarts de provenance hors score : C16 e1 (phrase de réception contredite par la ligne
  « Dispositions »), C16 e3 (ligne « Dispositions » incomplète), C27 e1 et e2, C25 e1 et e3
  (« faute d'outil » alors que `Read` était disponible).

## Suite (règles 177 et 190)

- Échec en C25 (forme G540, **CG1** non tranchée) et échecs provisoires en C28 et C32 : **portés à
  l'utilisateur**. Aucune réécriture du `SKILL.md` (règle 173), aucun lot de 34 essais.
- À trancher par l'utilisateur : **CG1** (la règle 174 b reste-t-elle bloquante pour C25 après trois
  apparitions de la forme ?), G568, G581, G592, G580 et G582, puis CG4 et CG5.
- Plugin en 0.2.3 ; ni fusion, ni push, ni ré-épinglage.
