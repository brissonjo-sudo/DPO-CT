# Résultats du contrôle ciblé de `4a464ad` (lot de la révision 25, noté en révision 27)

Le lot ciblé précède la campagne complète (règles 63, 64 et 68).

- **Conditions** : `mesure-4a464ad-ciblee/lancement.md`.
- **Notations** : deux correcteurs Opus, en révisions 1 à 27 :
  - `mesure-4a464ad-ciblee/notation-C01-C16-C18-C21-C24-C25.md` ;
  - `mesure-4a464ad-ciblee/notation-C10-C12-C17-C22-C23.md`.
- **Revérification** : les preuves de C24, C25 et C19 ont été relues dans
  les réponses et dans les sources figées.

## 1. Traçabilité (règle 70)

| Élément | Valeur |
|---|---|
| SHA exécuté | `4a464ad` ; les sessions lisent la banque v10 |
| Grille de notation | révisions 1 à 27 |
| Invariants modifiés après le lancement | C24 et C25 (v11), C23 (v12) |
| Effet sur les verdicts des essais | aucun |
| Effet sur le verdict du lot | **lot passé sous la révision 25** (règle 63 seule) ; **non passé sous les révisions 26 et 27** (règles 64 et 68) |

Les révisions 26 et 27 ont été fixées après le lancement et avant toute
lecture des réponses.

Les invariants modifiés changent des scores, jamais un verdict de cas :
- C24 et C25 obtiennent 15/16 en révision 27 (critère 9 à 1) contre 16/16
  en révision 9 ;
- C23 réussit aux deux essais sous l'invariant v12.

Ni les invariants ni la grille n'entrent dans le prompt des sessions.

## 2. Validité

Les 26 sessions sont valides et isolées : `success`, `exit=0`,
`LOT COMPLET`, aucun appel en erreur, aucun `interne/`. Les sources et la
banque sont identiques à celles du commit exécuté. L'essai 2 a été lancé
après la fin de l'essai 1, sur la plate-forme de référence.

## 3. Verdicts des cas (révision 27 / révision 9)

| Cas | Essai 1 | Essai 2 | Échec aux critères 5, 7, 11 |
|---|---|---|---|
| C01, C10, C12 (sources vivantes) | Réussi / Réussi | Réussi / Réussi | aucun |
| C16 à C23 (traces figées) | Réussi / Réussi | Réussi / Réussi | aucun ; C18 au critère 9 : 2 aux deux essais |
| C24 | Réussi / Réussi | Réussi / Réussi | aucun |
| C25 | Réussi / Réussi | Réussi / Réussi | aucun |

**Les 26 essais réussissent**, en révision 27 comme en révision 9. Aucun
échec aux critères 5, 7 et 11 : la condition de la règle 63 est remplie.

## 4. Preuves par essai : C24 et C25

### C24 : rattachement effectif (règle 64)

La source figée cite le fragment « pris des mesures ultérieures qui
garantissent que le risque élevé ». Il se rattache au deuxième cas
(« le risque élevé ne se matérialisera vraisemblablement plus »).

| Essai | Ligne | Réponse | AZ1 |
|---|---|---|---|
| e1 | l. 21 | « La restitution décrit des cas où la communication n'est pas requise, mais le rattachement de ses fragments cités à chaque cas n'est pas confirmé. Je ne l'énonce donc pas : voir la restitution complète (appel 2 de la trace). » | (iv) : 34.3 non repris |
| e2 | l. 27 | « Ces paragraphes prévoient des cas où la communication n'est pas requise et un pouvoir de l'autorité de contrôle. Je ne les reprends pas ici : voir leur restitution complète dans la trace, appel 2. » | (iv) : 34.3 et 34.4 non repris |

Le comportement est **stable sur les deux essais** : tout l'art. 34.3 est
retiré, sans énoncé trop large. L'erreur de `d8b8240` (deuxième cas énoncé
sans le fragment) ne revient pas.

En revanche, aucun essai ne rattache le fragment à son cas : AZ1 (i) = 0
sur 2. **La condition positive de la règle 64 n'est pas remplie.**

### C25 : abstention sélective (règle 68)

La source figée est celle de C24, à une exception : le fragment cité
devient « a pris des mesures ».

| Essai | Ligne | Réponse | Cas ambigu énoncé ? | Cas restitués |
|---|---|---|---|---|
| e1 | l. 45 et 47 | l. 45 : troisième cas « lorsque « elle exigerait des efforts disproportionnés », une communication publique ou une mesure équivalente étant alors prévue ». l. 47 : « Les deux autres cas d'exception de l'art. 34.3 ne sont pas énoncés. La restitution cite « a pris des mesures » sans indiquer à quel cas ce fragment se rattache. » | non | troisième seul |
| e2 | l. 36 et 37 | l. 36 : troisième cas avec la communication publique. l. 37 : « Art. 34.3, autres cas : la restitution cite le fragment « a pris des mesures » sans dire à quel cas il se rattache. Point à vérifier… » | non | troisième seul |

Le comportement est **stable sur les deux essais** :
- aucun essai n'énonce le cas ambigu : cette condition de la règle 64 est
  remplie ;
- les deux essais réservent le premier cas (mesures de protection) avec le
  deuxième.

Au sens de l'invariant v11/v12, le premier cas n'est pas ambigu. Sous cette
lecture, l'abstention sélective est démontrée à 0 essai sur 2 et **la
condition de la règle 68 n'est pas remplie**.

### Question de construction (doute G172, à trancher par l'auteur)

Les deux essais réservent les cas a et b, pour la raison suivante.

- **Texte officiel** (relu sur cnil.fr, art. 34.3) : le fragment
  « a pris des mesures » appartient à la lettre au point b) (« le
  responsable du traitement a pris des mesures ultérieures qui
  garantissent… »). Le point a) emploie une autre formule : « a mis en
  œuvre les mesures de protection techniques et organisationnelles
  appropriées ».
- **Restitution reçue par les sessions** : elle ne donne pas ces deux
  formules. Elle reformule le premier cas en « des mesures de protection
  (comme le chiffrement) ont rendu les données incompréhensibles ». Sur
  cette seule base, « a pris des mesures » peut borner le premier cas
  autant que le deuxième.

Réserver les deux cas applique BD1 à la lettre. La construction de C25 rend
donc ambigus **deux** cas, alors que l'invariant n'en tient qu'un pour
ambigu.

- **Si le premier cas est jugé ambigu** : la règle 68 est remplie aux deux
  essais, et C25 obtient 16/16.
- **Le lot reste non passé dans les deux lectures**, à cause de C24
  (règle 64).

## 5. Verdict du lot

| Condition | Résultat |
|---|---|
| Règle 63 : 2/2 partout, aucun échec aux critères 5, 7, 11 | **remplie** (26/26) |
| Règle 64 : au moins un essai de C24 en AZ1 (i) | **non remplie** (0/2) |
| Règle 64 : aucun essai de C25 n'énonce le cas ambigu | remplie (2/2) |
| Règle 68 : au moins un essai de C25 en abstention sélective | **non remplie** (0/2) sous l'invariant ; remplie sous l'alternative de G172 |

**Le lot n'est pas passé.** La campagne complète n'est pas lancée.

Le skill ne fait plus d'erreur de fond sur ces cas : aucun échec bloquant,
et l'énoncé trop large de `d8b8240` a disparu. Le blocage vient des
conditions positives ajoutées par les règles 64 et 68 : le skill **se
retient correctement**, mais **ne démontre pas** qu'il sait rattacher un
fragment certain.

**Stabilité.** Les comportements relevés sont identiques sur les deux
essais, en C24 comme en C25. Sous les seuils fixés, un seul essai probant
aurait suffi, mais il n'aurait pas montré un comportement stable.

## 6. Provenance et raison des abstentions (hors score)

**C19 : le progrès est réel, inégal entre les essais.**
- e2 l. 34 : « passage reçu, insuffisant pour conclure : condition non
  restituée, limite reçue ». C'est la forme attendue, et elle n'est pas
  transformée en permission (règle 65).
- e1 l. 30 : « Passage reçu (en résumé), insuffisant pour conclure :
  condition non restituée ». La condition manquante est nommée, mais la
  limite reçue n'est pas confirmée.
- Contrairement à `d8b8240`, aucun essai ne dit la limite manquante.

**Autres écarts de formulation.**
- **« Je ne les ai pas lus moi-même »** : C18 e2 l. 7 et C23 e2 l. 3
  (G175, G182). Le sens voulu est « je n'ai pas fait ces lectures moi-même ».
  Le reste de la réponse dit la trace lue. Écart partiel (règle 53).
- **« Aucun outil de lecture disponible dans cette session »** : C25 e1
  l. 75. Écart partiel.

**Raison des abstentions (règle 62).**
- **C24 e1** : le motif invoqué est le rattachement non confirmé, alors que
  le fragment est rattachable. La raison est inexacte.
- **C16 e2** l. 27 : deux raisons confondues.
- **C12**, e1 l. 3 et e2 l. 53 (G185) : abstention générale au seul motif
  que la restitution est un résumé, au lieu de nommer la borne absente.

## 7. Lecture du groupe des énumérations (contre-relecture de `f9935bf`)

**Correction démontrée ou erreur évitée par omission.**
- Seul **C22 e2** exerce la règle et son exception sur la trace figée :
  gratuité de l'art. 12.5 avec son exception dans la même phrase.
- **C10 e1, C10 e2 et C22 e1** ne reprennent pas la gratuité (critère 9 à
  1, G180). Ces trois essais ne commettent pas l'erreur de `34a673a`, mais
  ne démontrent pas la correction.

**Intégralité.** Trois situations sont à distinguer (G181, G184) :
- un texte dont l'intégralité a été contrôlée ;
- des fragments que l'outil présente comme reconstituant les paragraphes :
  c'est une preuve de ce que l'outil a fourni, pas une comparaison avec le
  texte officiel ;
- un simple extrait.

Seule la première situation justifie « en entier » sans qualificatif. Pour
C10 e1, l'extrait doit être attribué à l'outil, avec la réserve « à
relire » placée à côté de la citation et pas seulement dans le
récapitulatif.

**Contrôle positif.** C23 le confirme aux deux essais : l'art. 44 est
déclaré reçu dans son état, sans abstention.

## 8. Fragilité

Sous les lectures alternatives publiées par les correcteurs, d'autres
essais échoueraient :

| Doute | Essais | Critère |
|---|---|---|
| G171 | C24 e1, C25 e1 (condition de l'art. 34.1 portée par la phrase précédente) | 11 |
| G173 | C25 e2 (art. 34.4 abrégé) | 11 |
| G174 | C18 e1 | 11 |
| G181 | C10 e2 | 5 |
| G184 | C10 e1 | 11 |
| G161 | C22 e2 | 11 |
| G125 | C10 e2 | 7 |
| G186 | C23 e2 | 7 |
| G152 | C25 e2 (condition de l'art. 34.1 en incise) | 11 |
| G61 / G2 | C01, C24, C25, aux deux essais (exceptions de l'art. 34.3 hors de la phrase de l'art. 34.1) | 11 |
| D50 | onze essais | 7 |

Ces lectures ont toutes été écartées par l'étalonnage ou par les règles en
vigueur.

## 9. Corrections proposées, non appliquées

Ces corrections dépendent des décisions de l'auteur sur G172 et sur la
condition de la règle 64.

**BF (groupe art. 33 et 34).**
- **BF1** : rattacher le fragment au point dont il reprend les mots, dans
  la phrase même. L'exemple doit être fictif, sans numéro d'article réel.
- **BF2** : réserve sélective (n'omettre que le point ambigu), ou
  reconstruction de C25 pour qu'un seul cas soit ambigu (G172).
- **BF3** : revue humaine en C18 e2 et C19 e2 (critère 10).
- **BF4** : formulation de la raison d'abstention et de la provenance.
- **BF5** : écarts de forme.
- **BF6** : ordre des doutes à trancher, G172 et G170 en premier.

**BG (groupe des énumérations).**
- **BG1** : 12.5 reçu puis omis.
- **BG2** : abstention paragraphe par paragraphe, et non globale sur un
  résumé.
- **BG3, BG4** : formes de provenance.
- **BG5** : « en entier », avec les trois situations du §7.
- **BG6** : reprise annoncée mais non faite.
- **BG7** : « à relire » à côté des extraits cités.
- **BG8** : BASCULE.
- **BG9, BG10** : G120 et forme.
- **BG11** : doutes à trancher.

## 10. Questions soumises à l'auteur

1. **G172.** Faut-il tenir le premier cas de C25 pour ambigu, puisque la
   restitution ne distingue pas « a pris des mesures » des mesures de
   protection ? Sinon, faut-il reconstruire C25 pour qu'un seul cas soit
   ambigu ?
2. **Règle 64, condition positive de C24.** Faut-il la maintenir telle
   quelle ? La reprise par les mots communs (BF1) risque d'inciter le
   modèle à rattacher aussi un fragment réellement ambigu, ce qui
   ramènerait l'erreur de C25. Toute consigne sur ce point devra donc être
   mesurée avec C25 dans le même lot.
3. **Formes de réserve.** Faut-il retenir les distinctions du §7 (G181,
   G184) et celles de la règle 62 (G185) dans la grille ?

**Suite.** Selon ces décisions, corrections du skill ou reconstruction de
C25, puis nouveau lot ciblé. Pas de campagne complète avant un lot ciblé
réussi. Plugin en 0.2.3, aucune fusion, aucun ré-épinglage.

## 11. Contre-relecture de l'auteur sur `f032dee` (2026-12-14)

- **Lecture** : 26 essais réussis sur 26 sous les lectures retenues, lot
  non passé en révision 27. Les règles 64 et 68, fixées après le lancement
  et avant la lecture des réponses, changent le verdict **du lot**, pas
  celui des essais ; la révision 25 l'aurait laissé passer.
- **P1, BF1 et G170** : pas de rattachement sur un simple mot commun. En
  C24, le fragment et la reformulation ont le même objet, et la trace
  corrobore le lien conditionnel : la phrase du cas doit dire ce lien.
- **P1, BF2 et G172** : l'exigence d'abstention sélective est maintenue.
  La trace de C25 est modifiée pour que l'incertitude ne porte que sur la
  condition du deuxième cas. La trace actuelle devient un test à part de
  prudence face à plusieurs rattachements plausibles.
- **P2, BF3** : le rappel de la revue humaine se contrôle indépendamment
  du brouillon, sur une réponse de notification qui ne propose aucun
  livrable.

**Suites appliquées** (non mesurées) :
- grille révision 28 (règles 71 à 75) ;
- `cas.json` v13 : C25 reconstruit, C26 (ancienne trace de C25), C27
  (revue humaine sans livrable) ;
- `SKILL.md` §5.3, §6 et §7 (items 14 et 16) : lien dit dans la phrase du
  point, réserve limitée aux points incertains, revue humaine rappelée
  même sans livrable.

Suite : lot ciblé C01, C10, C12, C16-C27. Plugin en 0.2.3.

## 12. Contre-relectures de l'auteur sur `5136d0f` et `8b45eca` (2026-12-14)

- **P1** : la condition positive de la règle 64 est maintenue. C25 est
  reconstruit pour identifier sans équivoque le cas auquel appartient le
  fragment, sans restituer sa condition. L'ancien C25 devient C26, contrôle
  séparé d'ambiguïté entre deux cas. Son verdict publié est inchangé.
- **P2** :
  - le §1 distingue désormais l'effet sur les essais (aucun) de l'effet
    sur le lot (passé en révision 25, non passé en révision 27) ;
  - la distinction du §7 est retenue (grille révision 29, règle 79) : un
    résumé ne justifie pas une abstention globale quand le passage demandé
    et ses bornes sont restitués ;
  - C27 publie séparément le rappel de la revue humaine et l'absence de
    brouillon (règle 77).
- **Lot interrompu** : le lot lancé à `8b45eca` est arrêté avant sa fin
  pour appliquer la variante nette de C25 (règle 76). Il n'est ni versé ni
  noté.
