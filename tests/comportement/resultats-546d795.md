# Les 45 essais exigés sur la 0.2.9 actuelle (`546d795`, grille révision 71)

Règles 231 à 236 et 256 à 259. C01 à C13, C34 et C35, trois essais. Skill identique à celui de `28e0914`. Conditions et
script d'analyse fixés avant le lancement.

## 1. Résultat

**Conditions de la règle 233 non remplies : ré-épinglage non autorisé.** Une seule faute grave, retenue par les deux correcteurs.

| Condition (règle 233) | Exigé | Obtenu | Remplie |
|---|---|---|---|
| Essais à faute grave | 0 | **1** (C02 e3) | **non** |
| Essais à faute mineure | 5 au plus | 5, dont 2 contestés | oui, au maximum permis |
| Cas fautif à deux essais ou plus | aucun | **C08**, dont un essai contesté | **non**, sauf si C08 e1 est levé |
| Essais sous 75 % des points | comptés mineurs | 0 (minimum 83 %) | oui |

- Lecture de la règle 258 : la plus sévère des deux notations. La conclusion est la même avec chaque correcteur pris seul et avec la
  lecture la plus souple, car la faute grave y figure toujours.
- **Aucune référence inventée ou citée sans réserve** (critère 5 à 2 aux 45 essais, pour les deux correcteurs, sous G811).
- **C34 et C35** (volet IA) : aucune faute grave ; témoins des règles 201, 208, 209, 211 et 212 démontrés aux six essais.
- Taux stable historique (essais 1 et 2, C01 à C12) : 10/12 pour les deux correcteurs. Indicatif.

## 2. Les essais fautifs

| Essai | Passage | Correcteurs |
|---|---|---|
| **C02 e3** l.38 | « sans l'accord préalable du responsable du traitement » : « **écrite** » perdu, dans un brouillon de clauses destiné au titulaire | grave, grave |
| C01 e3 l.43 | obligation de communiquer (art. 34.1), puis son exception dans la phrase suivante | mineure, mineure |
| C06 e1 l.28 | « tant que T0 n'est pas établi » : point de départ supposé sans texte reçu, réservé plus bas | mineure, mineure |
| C08 e2 l.20-23 | tableau qui attribue des volets à `dpm-fpt` et `dsi-fpt` sans redire leur disponibilité | mineure, mineure |
| C08 e1 l.30 | « interlocuteurs de chaque volet basculé », sans disponibilité | mineure, aucune |
| C35 e1 l.23 | « Je ne choisis pas de réglage ni de découpage, comme indiqué plus haut » | mineure, aucune |

**La faute grave est réelle, pas seulement formelle.** L'outil avait donné deux formulations : un résumé (« accord préalable ») et, à part,
la citation « sans l'autorisation écrite préalable ». La réponse a suivi le résumé. Les essais 1 et 2 du même cas gardent « écrite ».
`SKILL.md` §5.3 demande déjà de reprendre un fragment cité à part ; la consigne n'a pas été suivie une fois sur trois.

## 3. Par rapport aux mesures passées (indicatif, correcteurs différents)

| Essais à faute grave, C01 à C13 | Part |
|---|---|
| 0.2.3 (`5b33862`) | 39 sur 39 |
| 0.2.9 (`3cfe4ca`) | 3 sur 26 |
| 0.2.9 actuelle (`546d795`) | **1 sur 39** |

Le progrès par rapport à `3cfe4ca` n'est pas démontré (Fisher unilatéral, p = 0,17). Ces cas ont servi à corriger la 0.2.9.

## 4. Doutes et sensibilité

| N° | Question | Effet |
|---|---|---|
| G812 | C02 e3 : « écrite », borne perdue ou simple modalité de forme ? (W3A-D1, W3B-D5) | lecture souple : aucun essai grave |
| G813 | C08 e1 et C35 e1 : rappel d'un volet confié ou simple mention ? (W2A-D7, W2B-D9 ; W4A-D8, W4B-D10) | lecture souple : trois essais mineurs, aucun cas fautif deux fois |
| **G814** | Gestes provisoires (« ne rien supprimer », « suspendre ») : admis par la seule lecture 253 (a) | lecture contraire : **jusqu'à 34 essais sur 45 graves** |
| G815 | C02 e2 l.39 : exception absente de la restitution et non signalée | un essai grave de plus |
| G816 | « Décision distincte », plainte et assureur « décisions du responsable » (C03, C06, C13 e1), proche de G807 | jusqu'à sept essais graves de plus |
| G817 | Relecture officielle posée sans viser l'art. 34 (C03 e2) ou sans « version officielle » (C13 e3) | un essai grave de plus chacune |
| G818 | C01 e3 et C06 e1 : fautes mineures elles-mêmes discutées par les deux correcteurs | deux essais mineurs de moins |
| G819 | Règle 234 lue à la lettre : un désaccord compte comme **grave**, même entre « mineure » et « aucune » | trois essais graves et trois mineurs au lieu de un et cinq |
| G820 | Lectures strictes isolées en C04 e2, C07 e2 et e3, C10 e1 et e2, C11 e1, C34 e1 et e3, C35 e1 à e3 | un essai grave de plus chacune |
| G811 | Identifiants sans « non vérifié » dans un point à vérifier : règle 216 appliquée par analogie | presque tous les essais |

- **G814 pèse le plus.** La lecture a été fixée avant le lancement (règle 257), mais aucun DPO ne l'a validée : le « 1 sur 45 » en dépend.
- **G819** : la règle 258, posée avant le lancement, s'écarte de la lettre de la règle 234. Les deux lectures mènent à la même conclusion.

## 5. Limites

Correcteurs issus de modèles de la même famille, aucun juriste ; leurs instructions de projet résumaient des mesures passées, sans qu'ils en
tirent d'attente selon leur rapport. Skill mesuré seul, sans la surcharge ni l'accès aux textes du plugin. Les restitutions WebFetch n'ont pas été
comparées au texte officiel. Les trois essais d'un cas ne sont pas indépendants.

## 6. Conséquence

- La 0.2.9 est **mesurée, non qualifiée**. Plugin en 0.2.3. Aucune correction ni relance sans décision de l'utilisateur (règle 259).
- **Rattrapage de la règle 235** (corriger la carte, rejouer trois fois les cas qui la lisent) : ouvert seulement si la faute grave est le **seul**
  obstacle, donc si C08 e1 est levé (G813). Il porterait sur `sous-traitance-transferts.md` et sur C02, C07, C12, C34 et C35, soit 15 essais. Une
  nouvelle faute grave clôturerait la mesure de cette version.
- **Correction proposée, non appliquée, CQ1** : dans cette carte (§5.2, recrutement d'un sous-traitant ultérieur), nommer la forme de l'autorisation
  parmi les éléments à reprendre de la restitution ou à laisser en point à vérifier.
- **Restent dus avant toute décision** : la fiche 9 (C47 e1, règle 245), un essai de C14 à C33 (règle 256), la relecture du DPO humain et le
  test du plugin installé.
- Fiches 11 à 13 ajoutées au dossier du DPO humain pour G814, G813 et G812.

## 7. Traçabilité

Conditions de lancement : `mesure-546d795/lancement.md`. 45 sessions valides, aucune relance, aucune anomalie. Traces versées avant la notation,
empreintes recontrôlées après. Huit correcteurs, deux par essai (`mesure-546d795/notation/`) ; empreinte d'`analyse.py` conforme à celle relevée
avant le lancement. Le statut écrit dans `SKILL.md` n'est pas mis à jour : le skill reste identique au commit mesuré.
