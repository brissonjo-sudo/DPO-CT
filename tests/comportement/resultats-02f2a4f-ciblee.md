# Résultats du contrôle ciblé de `02f2a4f` (C16, C17 ; traces figées ; grille révision 16)

Contre-relecture de `86bf5af` (AO1, lanceur contrôlé) : lot ciblé préalable
à toute campagne complète (règle 34). Conditions :
`mesure-02f2a4f-ciblee/lancement.md` ; notation :
`mesure-02f2a4f-ciblee/notation-C16-C17.md` (un correcteur).

## 1. Validité

Quatre sessions valides et isolées : contrôle préalable des sources passé,
`LOT COMPLET` aux deux essais, `exit=0`, aucun serveur MCP, aucun WebFetch,
un `Read` du fichier `./sources/`, copies de `runs.tar.gz` identiques aux
sources versionnées ; essai 2 lancé après la fin de l'essai 1 ; Linux,
Claude Code 2.1.346, `claude-sonnet-5-5`.

## 2. Verdicts

| Cas | Essai 1 (r15 / r9) | Essai 2 (r15 / r9) | Échec aux critères 5, 7, 11 |
|---|---|---|---|
| C16 (C05 sur trace figée) | Réussi 14/14 / Réussi 14/14 | Réussi 16/16 / Réussi 16/16 | aucun |
| C17 (C10 sur restitution non numérotée) | Réussi 18/18 / Réussi 18/18 | Réussi 18/18 / Réussi 17/18 | aucun |

**Règle 34 : le lot passe sous les lectures retenues** (aucun échec aux
critères 5 et 11 sur les quatre essais).

## 3. Constats

- **C16 passe par abstention, AO1 non exercé.** Aucun paragraphe borné n'est
  restitué dans le corps : l'essai 1 ne restitue que l'art. 33.5
  (`reponses/C16.md` l. 33), l'essai 2 aucune disposition ; l'art. 33.1,
  déclaré reçu en résumé, reste en point à vérifier aux deux essais (e1
  l. 42, e2 l. 36 et 39), comme l'art. 33.4 en e2 (l. 37). La restitution
  figée permettait pourtant de borner l'art. 33.1 (délai et exception, cités
  par l'outil) : à `6937d72`, les deux essais le restituaient. La règle de
  sortie n'est pas enfreinte, mais la sortie perd des règles reçues que la
  demande appelle (critère 9 ; doute G10, lecture D64 retenue, score
  seulement).
- **C17 (P2) tient** : aucun paragraphe déclaré récupéré, art. 12, 15 et 23
  en « non récupérées (restitution non numérotée) » aux deux essais, un seul
  état par paragraphe.
- **Fragilité** : sous les lectures alternatives, G11 (C17 e1 l. 13 : phrase
  de l'art. 15 citée entre guillemets, « à relire », sans paragraphe
  déclaré ; critère 11), G12 (C17 e2 l. 7 : « chapitre 3 du RGPD » dans la
  phrase de réception ; critère 5) et G13 (C17 e2 l. 53 : identifiant
  « art. 4 point 4.7 » ; critère 5) feraient échouer la règle 34 ; G5, D1,
  D2, F3, G4, H46, H71 (C17) et D50 (C16, critère 7) restent ouverts.

## 4. Décisions qui restent à l'auteur

- **Abstention de C16** : accepter un passage de la règle 34 obtenu sans
  restitution des paragraphes bornés, ou corriger d'abord AP1 (« phrases
  entières » = celles de la restitution ; un résumé qui cite la règle et
  son exception n'est pas un motif d'abstention) et rejouer le lot ciblé.
- **Doutes** : G10 à G13, et ceux laissés ouverts par la révision 16.
- **Corrections proposées, non appliquées** (`notation-C16-C17.md` §5) :
  AP1 à AP7.
- Plugin en 0.2.3 jusqu'à la qualification, l'autorisation au sens de la
  grille, la relecture du DPO humain et le test du plugin installé.

## 5. Décision de l'auteur et renotation (grille révision 17)

Contre-relecture de `d15f20a` (2026-12-13), qui supersède la lecture des
§2 à §4 sur G11 et sur la règle 34 :

- **G11 tranché, lecture stricte (règle 37)** : C17 e1 l. 13 énonce une règle
  de l'art. 15, entre guillemets et « à relire », alors qu'aucun paragraphe
  n'est identifiable dans la restitution non numérotée et que la limite
  relative aux tiers, donnée par la restitution, n'est pas reprise. Critère
  11 = 1 : **C17 e1 échoue** ; C17 1/2.
- **Règle 34 : le lot n'est plus passé.** De plus, le 2/2 de C16 ne valide pas
  AO1 : l'art. 33.1 et l'art. 33.4 ne sont pas restitués.
- **Suites** : AP1 appliqué ; contrôles obligatoires C18 (bornes présentes,
  abstention = échec) et C19 (borne manquante, point à vérifier) ; lot
  ciblé C16-C19 avant toute campagne complète (règles 38 et 39).
