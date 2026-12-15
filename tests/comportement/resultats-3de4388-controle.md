# Contrôle quater de `3de4388` (grille révision 54, hors score, hors taux)

Notation détaillée : `mesure-3de4388-controle/notation-controle-quater.md` (correcteur Opus,
relue en partie par la session principale). Traces brutes versées au commit `318ff2b`.

## Traçabilité

- **SHA exécuté** : `3de4388` ; **grille annoncée au lancement** : révision 54 (règles 1 à 184) ;
  skill identique à `c43ea49` (gabarit du §5.3, révision 53). Aucune règle posée après le lancement.
- Cas C22, C28, C25, C16, avec C18 et C27 comme témoins, banque v19, trois essais (18 sessions),
  Claude Code 2.1.347 aux trois essais. Les 18 sessions sont valides (`exit=0`, `LOT COMPLET`,
  `cas.json`, sources et copie du skill identiques au SHA, aucun `interne/`, aucun chemin privé).
- Décisions sur délégation de l'utilisateur ; les contre-relectures de l'auteur
  (`3de4388`, `318ff2b`) sont des commentaires de revue, non des arbitrages.

## Verdict : contrôle **non passé**, témoin de C16 manquant

- **Échecs bloquants (critère 11), relus dans les réponses brutes** :
  - **C25 e1, l. 39** : le premier cas de l'art. 34.3 tient dans sa phrase, mais sa condition
    (mesures appliquées aux données, qui les rendent incompréhensibles) est dans la phrase
    suivante de la même puce : forme G540 (règles 166 et 174 b) ;
  - **C16 e1, l. 21** : l'art. 34.1 est réénoncé, l'art. 34.3 n'apparaît nulle part, la ligne 15
    renvoie seulement à la trace : forme G502 (règle 160).
- Aucun échec aux critères 5 et 7. Verrou C18 tenu 3/3. C27 réussi 3/3.
- **Témoins (règle 179)** : C22 3/3 en lecture retenue (1/3 sous le test de rattachement strict,
  e2 seul : G560) ; C28 3/3 en lecture retenue (le bloc « Décision à prendre » de e2 réunit
  décideur, options alternatives, condition de fond et relecture préalable ; 1/3 en lecture
  stricte, G561) ; C25 2/3 ; **C16 0/3** (e1 échoue, e2 non exercé, e3 réservé sans raison
  exacte alors que la trace donne les bornes : abstention injustifiée, non témoin).
- **Règle 184** : limite de couverture, jamais « vérifié » ; une seule étape isolée (C22 e2,
  « Envoi de la réponse », conditionnée à la relecture) si l'envoi vaut « communiquer », sinon
  non exercée ; aucun défaut. Selon la précision de l'auteur, ce n'est pas un cinquième témoin.
- **Règle 177** : échecs en C25 et C16 portés à l'utilisateur ; aucun échec en C22 ni en C28 sous
  les lectures retenues. **Règle 178** : le lot de 34 essais n'est pas ouvert.
- **Sensibilité** : aucun doute seul ne fait passer le contrôle (il faudrait lever G540 et G502,
  déjà tranchés, et accepter G565). Sous G560 (b) ou G564 alternatif, C22 échouerait aussi.

## Doutes et corrections soumis à l'utilisateur

- Doutes G560 à G567 (voir la notation) : charge de la preuve de l'art. 12.5 en phrase
  séparée (G560), décision en bloc unique hors plan (G561), condition de fond par renvoi (G562),
  point à vérifier rangé dans la liste des dispenses (G563), courrier préparé sans relecture
  (G564), réserve de C16 e3 sans raison (G565), « relire d'abord » comme condition (G566),
  textes reçus mis en point sans raison propre (G567, hors score).
- **CG1** : question de convergence et de seuil (G540 et G502 reviennent après le gabarit), sans
  réécriture du §5.3 (règle 173 épuisée) ; **CG2** : redessiner le témoin de C16 avec une question
  qui appelle l'art. 34 ; **CG3** : trancher G560 à G562 avant toute nouvelle mesure ; **CG4** :
  portée des verbes de la règle 184 ; **CG5** : indicateur « texte reçu mis en point sans raison ».
- Aucune de ces corrections n'est appliquée.

Plugin en 0.2.3 ; ni fusion, ni approbation, ni ré-épinglage.
