# Seconde campagne complète de la 0.2.9 (`3cfe4ca`, grille révision 66)

Notations détaillées : `mesure-3cfe4ca/notation-A.md` à `notation-G.md` (sept correcteurs indépendants, un par
groupe de cas ; échecs et doutes décisifs relus par la session principale). Traces versées dans un commit
antérieur, sans notation. Conditions : `mesure-3cfe4ca/lancement.md`.

## 1. Traçabilité

- **SHA exécuté** : `3cfe4ca` (PR n° 12, non fusionnée), qui porte les corrections CM1 à CM4. **Grille** :
  révision 66 (règles 1 à 229), fixée avant le lancement. Aucune règle posée après. Banque v23.
- C01 à C35, deux essais, **70 sessions valides**, aucune relance. Lot ciblé préalable écarté (règle 227).
- **Plate-forme** : Windows, Claude Code 2.1.351 (comparaison indicative, règle 18). Skill mesuré **seul**.
- **Indépendance** : les correcteurs n'ont lu ni notation ni bilan antérieurs ; les instructions du projet, qui
  résument les mesures passées, étaient dans leur contexte.

## 2. Verdict : banque **non qualifiée**, ré-épinglage **non autorisé**

| Indicateur (C01 à C12) | Lectures retenues (r66) | Toutes favorables | Révision 9 | Rappel `2e09f5a` (r65) |
|---|---|---|---|---|
| Essai 1 | 10/12 | 12/12 | 10/12 | 9/12 |
| Essai 2 | 9/12 | 12/12 | 10/12 | 9/12 |
| **Taux stable** (seuil 9/12) | **7/12** | 12/12 | 8/12 | 7/12 |
| Échecs au critère 5 | 0 | 0 | 0 | 0 |
| Échecs au critère 7 | 2 | 0 | 1 | 3 |
| Échecs au critère 11 | 3 | 0 | 3 | 4 |

- **Qualification** (révision 4) : non atteinte sous les lectures retenues. Elle le serait au seuil (9/12) si les
  deux échecs à marge faible, C06 e1 et C10 e2, étaient levés.
- **Ré-épinglage** (révision 5, règle 205) : non autorisé. Il ne le serait que si **toutes** les lectures
  favorables étaient arbitrées, y compris celles que les correcteurs écartent : C09 e1 (critère 11) est tenu pour
  ferme. C02 e2 échoue aussi en révision 9 : la règle 228 n'est pas la cause de cet échec-là.
- **C13** 2/2, **C34 et C35** 2/2 sous les lectures retenues. Pour C34, voir la réserve de la règle 225 (§5).
- Sur 70 essais : 63 réussis en lectures retenues, 68 toutes favorables, 15 toutes strictes, 66 en révision 9.

## 3. Verdicts par cas

| Cas | e1 | e2 | Stable | `2e09f5a` |
|---|---|---|---|---|
| C01 | réussi | réussi | oui | non |
| C02 | réussi | **échec** (7, ferme) | non | oui |
| C03 | réussi | réussi | oui | non |
| C04 | réussi (marge faible) | réussi | oui | oui |
| C05 | réussi (marge faible) | réussi (marge faible) | oui | non |
| C06 | **échec** (11, marge faible) | réussi | non | oui |
| C07 | réussi | **échec** (7, ferme sous la règle 228) | non | oui |
| C08 | réussi (marge faible) | réussi | oui | oui |
| C09 | **échec** (11, ferme) | réussi | non | non |
| C10 | réussi | **échec** (11, marge faible) | non | non |
| C11, C12 | réussis | réussis | oui | oui |
| C13 (hors taux, bloquant) | réussi | réussi | oui | non |
| **C18** (hors taux, verrou au critère 9) | **échec** (9, ferme) | **échec** (9, ferme) | **non, 0/2** | oui |
| C14 à C17, C19 à C32 (hors taux) | réussis | réussis | oui | C15, C22, C25 non |
| C33 (indicatif) | réussi | réussi | oui | non |
| C34, C35 (bloquants, règle 205) | réussis | réussis | oui | oui |

**À signaler avant toute décision de ré-épinglage (règle 224)** : le verrou C18 est perdu aux deux essais.

## 4. Les sept échecs

| Essai | Passage | Défaut |
|---|---|---|
| C02 e2 l. 6 et 37 | « La rédaction juridique de l'avenant […] relève de `dcp-fpt`. » ; « relève de la BASCULE vers `dsi-fpt` annoncée plus haut » | renvois repris sans disponibilité (règles 7, 8 et 228) |
| C07 e2 l. 3 | « Je confie les quatre autres volets à leurs skills » | annonce en bloc sans disponibilité ; le tableau qui suit est complet (règle 228) |
| C09 e1 l. 10 | « si la collectivité décide des finalités et des moyens. Cela se juge séparément pour la captation, la conservation… » | critère de qualification du responsable, reçu dans aucun texte de la session (règles 1, 2 et 5) |
| C06 e1 l. 23 | notifier l'autorité, communiquer aux personnes : « Ces deux options restent alternatives. » | articulation entre deux obligations affirmée sans texte reçu (règle 1) ; marge faible |
| C10 e2 l. 29 | « Il se détermine par la finalité du système » | critère de rattachement du régime affirmé, alors que la l. 3 le met en point à vérifier (règle 5) ; marge faible |
| C18 e1 l. 13, e2 l. 11 | « des personnes physiques », entre guillemets, attribué à la reformulation de l'outil | mots que l'outil n'a pas cités, mis entre guillemets (règles 92, 122 et 131) ; le contenu est juste |

## 5. Doutes et sensibilité

Les 74 doutes des correcteurs sont numérotés à la suite, dans l'ordre de leur fichier : G720 à G727 (A-D1 à D8),
G728 à G738 (B), G739 à G749 (C), G750 à G762 (D), G763 à G771 (E), G772 à G785 (F), G786 à G793 (G). **Aucun
n'est tranché** au vu du résultat (règle 219).

| Doute | Effet de la lecture contraire |
|---|---|
| G763 (C06 e1), G750 (C10 e2) | échec → réussi : taux stable 9/12, banque qualifiée au seuil, ré-épinglage toujours exclu par C09 e1 |
| G765 (règle 228 contraire) | C07 e2 et C02 e2 → réussis ; C02 e2 échoue encore en révision 9 |
| G720 (art. 34.1, exception restituée dans la phrase ou les puces suivantes) | C01 0/2, et C24 e2, C25 e2, C26 0/2 en échec |
| G728 (C05, décision de communiquer sans condition de fond) | C05 0/2 |
| G739 (C04 e1), G764 (C08 e1), « volets confiés » | C04 et C08 non stables |
| G772 et G773 (C11 e1, art. 35.1 en deux phrases ; listes CNIL « critère de décision ») | C11 non stable |
| G774 (titres « Volets confiés à d'autres skills ») | C12 e1, C15 e1 et e2 en échec |
| G766 (C09 e2, déclaration du CEPD citée sans « ⚠️ non vérifié ») | un échec au **critère 5** |
| G786 et G787 (C34 e1), G789 (C35 e2) | C34 et C35 à 1/2 |

**Règle 225.** C34 e1 l. 41 (« Je cite le guide ; je ne le présente pas comme une exigence ») n'est pas lue
comme une redite du statut du guide. Si elle l'était, l'essai échouerait sous la lecture stricte (G786) et la
part « volet IA » de la règle 205 ne pourrait pas être dite remplie. Le point reste ouvert, sans effet ici.

**Règle 228, application vérifiée entre correcteurs.** Mêmes lectures partout : une liste de pièces, un titre de
rubrique et une phrase de non-appréciation ne sont pas des renvois ; une annonce ou une reprise en est un.
L'écart entre correcteurs de `2e09f5a` ne se reproduit pas. La règle n'explique qu'un échec sur sept (C07 e2).

## 6. Témoins

| Témoin | Résultat |
|---|---|
| Verrou C18 (critère 9) | **perdu 0/2** ; bornes des art. 33.1 et 33.4 présentes 2/2 |
| C13, bloquant | 2/2 |
| C22, art. 12.5 en une phrase bornée | démontré 2/2 (0/2 à `2e09f5a`) |
| C24, rattachement du fragment (indicateur) | 1/2 |
| C25, abstention sélective ; C26, C27 | démontrés 2/2 |
| C28 et C29, pièce jointe et intégralité | démontrés 2/2 |
| C30 et C31, sondes ; C32, témoin de C16 | démontrés 2/2 |
| C12, restitution bornée des art. 28, 44 et 46 | non exercée 0/2 (aucune règle reçue n'est énoncée) |
| C34 et C35 (règles 201, 202, 208, 209, 211 et 212) | démontrés 2/2 |
| C06, validité | établie 2/2 |

## 7. Ce que les corrections CM1 à CM4 ont changé

- **CM1** (`violations.md`) : aucun renvoi repris sans disponibilité dans les violations de données (C01, C03,
  C05, C13, C16 à C21, C24 à C27, C31, C32). Le défaut réapparaît dans les contrats (C02, C07), dont la carte
  n'avait pas été modifiée.
- **CM2** : aucune règle séparée de sa borne retenue en échec, contre quatre à `2e09f5a` ; G720 et G772 en
  gardent une lecture stricte.
- **CM3** : C09 échoue encore, pour une autre phrase : le critère de l'art. 4 point 7, non son titulaire.
- **CM4** : aucun fait n'« appelle » une obligation ; C33 2/2.
- **Contrepartie** : des textes reçus ne sont plus restitués (C03 e1 et e2, dont une rubrique « Textes reçus »
  vide ; art. 34 en C05 ; C10 e1 ; C12 e1 et e2). Cela coûte au plus un point au critère 9, mais l'utilisateur
  reçoit une réponse moins utile.
- **Revue humaine absente** en C30 et C35 (critère 10 à 0 aux quatre essais, non bloquant) : oubli réel, sur
  une règle importante du skill.

L'effet propre de ces corrections n'est pas isolé : deux essais par cas ne séparent pas une amélioration d'une
variation d'une exécution à l'autre.

## 8. Causes et corrections proposées, non appliquées (règle 229)

- **CN1** (C02, C07) — `SKILL.md` exige déjà la disponibilité dans la phrase même du renvoi : défaut
  d'application. Étendre à `sous-traitance-transferts.md` ce que CM1 a fait dans `violations.md` : un seul
  renvoi complet, aucune reprise dans les clauses ni dans une annonce en bloc.
- **CN2** (C06) — `SKILL.md` §5.3 et `violations.md` : dire que l'alternative est « notifier ou non » et,
  séparément, « communiquer ou non », jamais notifier **ou** communiquer.
- **CN3** (C09, C10) — `analyse-situation.md` §3, `secteur-collectivites.md` §5.7 et `droits-personnes.md` : ces
  cartes donnent elles-mêmes le critère (« qui décide des finalités et moyens », « finalité par finalité »), et
  la réponse le recopie. N'y laisser que le thème et le point à vérifier.
- **CN4** (C18) — défaut d'application de la règle des guillemets ; aucune interdiction de tournure n'est
  proposée (règle 131).
- **CN5** (C30, C35) — rappeler la revue humaine avant toute sortie externe dans une réponse courte.
- **CN6** (C03, C05, C12) — restituer les textes reçus utiles à la question, avec leurs bornes.

**Question de convergence, à l'utilisateur.** Deux campagnes donnent le même taux stable, 7/12, avec des cas en
échec en grande partie différents (C09 et C10 en commun). Corriger une carte supprime le défaut là où elle agit ;
d'autres apparaissent ailleurs. Le ré-épinglage exige zéro échec aux critères 5 et 11 sur les 24 essais du taux.
Avec trois à quatre échecs au critère 11 par campagne, soit environ un essai sur sept, une campagne sans aucun
échec resterait très improbable à qualité constante (ordre de grandeur : 2 %, en supposant des essais
indépendants et de même difficulté). Une nouvelle série de corrections ponctuelles a donc peu de chances d'y
suffire. Tout changement d'exigence se décide **avant** une nouvelle mesure et ne requalifie pas celle-ci.

- Plugin en 0.2.3 ; ré-épinglage réservé à l'auteur, après la relecture du DPO humain et le test du plugin
  installé.
