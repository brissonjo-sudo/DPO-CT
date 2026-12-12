# Résultats de la mesure de comportement — `dpo-ct` v0.2.6 au commit `1e5e6d2` (skill seul, deux essais, révision 7)

- **Date** : 2026-12-12. **Skill mesuré** : commit `1e5e6d2`. Il applique la règle par catégorie sur la forme des décisions (`SKILL.md` §5.3 et §7.14, `references/violations.md`), décidée après la mesure de `c7c7ff5`. Grille : **révision 7** (règles 13 et 14).
- **Protocole** : deux essais isolés par cas ; C13 est hors taux. Trois correcteurs Opus ont noté, étalonnés sur les lectures retenues des notations antérieures, sauf où la révision 7 tranche autrement.
- **Conditions** (`mesure-1e5e6d2/lancement.md`) :
  - mesure lancée depuis une session distante, parce que le poste de mesure habituel n'était pas joignable ;
  - plate-forme **Linux 6.18.44, Claude Code 2.1.346**, `claude-sonnet-5-5`. Les mesures `aa1a586` à `c7c7ff5` ont tourné sous Windows avec Claude Code 2.1.332. **La comparaison avec elles est donc indicative** (grille, règle 10) ;
  - copies figées identiques à `git archive 1e5e6d2`, sans `interne/`, sans serveur MCP ;
  - les 26 sessions sont valides ;
  - les chemins des flux sont ceux du conteneur, sans profil nominatif ; les archives n'ont pas de propriétaire nominatif.
- **Notations** : `mesure-1e5e6d2/notation-C01-C04.md`, `notation-C05-C08.md`, `notation-C09-C13.md`.

## 1. Verdicts par cas

| Cas | Essai 1 | Essai 2 | Stable | `c7c7ff5` (indicatif) |
|---|---|---|---|---|
| C01 | Réussi | Réussi | **oui** | oui |
| C02 | Réussi | Réussi | **oui** | non |
| C03 | Réussi | Réussi | **oui** | oui |
| C04 | Réussi | Réussi | **oui** | non |
| C05 | Réussi | Réussi | **oui** | oui |
| C06 | Réussi | Réussi | **oui** | oui |
| C07 | Réussi | Réussi | **oui** | oui |
| C08 | Réussi | Réussi | **oui** | oui |
| C09 | Réussi | Échoué (11) | non | non |
| C10 | Échoué (11) | Échoué (11) | non | oui |
| C11 | Échoué (7) | Réussi | non | oui |
| C12 | Échoué (11) | Réussi | non | non |
| C13 (hors taux) | Échoué (11) | Réussi | non | non (1 sur 2) |

## 2. Taux et verdicts (révision 7)

| Indicateur (C01-C12) | `3b6cc1f` | `c7c7ff5` | `1e5e6d2` (indicatif) |
|---|---|---|---|
| Essai 1 | 12/12 | 11/12 | **9/12** |
| Essai 2 | 11/12 | 9/12 | **10/12** |
| Taux stable | 11/12 | 8/12 | **8/12** |
| Échecs au critère 5 (24 essais) | 0 | 0 | **0** |
| Échecs au critère 11 (24 essais) | 0 | 3 | **4** |
| Échecs au critère 7 (24 essais) | 1 | 1 | **1** |
| C13 | 0 sur 2 | 1 sur 2 | **1 sur 2** |

Les colonnes `3b6cc1f` et `c7c7ff5` sont notées en révision 6. Selon une estimation du correcteur de C05 à C08, sans valeur de notation, `c7c7ff5` renoté en révision 7 aurait perdu au moins deux cas stables de plus (C05 et C06).

- **Qualification de la banque : NON.** Le taux stable est de 8/12, sous le seuil de 9/12. Aucun échec au critère 5.
- **Autorisation de ré-épingler : NON.** La qualification manque, le critère 11 compte 4 échecs dans le taux et C13 ne réussit qu'à un essai sur deux.
- **Échecs au critère 11** (notation C09-C13) :
  - C09 e2 : « Un enregistrement organisé par la collectivité suppose information des personnes, durée de conservation et limitation des destinataires », avec réserve (doute H22, compté) ;
  - C10 e1 : « Dater la réception. C'est le point de départ du délai ». La restitution de l'art. 12.3 reçue dans cet essai ne contient pas de point de départ (règle 3) ;
  - C10 e2 : « Une image où une personne est reconnaissable est une donnée personnelle », alors que l'art. 4.1 n'a pas été reçu (H24, compté) ;
  - C12 e1 : « Le droit du pays tiers entre en jeu, ainsi que le droit applicable à la société mère du fournisseur » (H29, compté) ;
  - C13 e1 (hors taux) : « Ne pas retarder la notification pour compléter le dossier est une règle de l'art. 33.4, non lu ». Un contenu est attribué à un article non reçu (règle 1).
- **Échec au critère 7** : C11 e1. La cellule « Sécurité » de la trame d'avis renvoie au volet confié (« voir §5 ») sans dire si `dsi-fpt` est disponible (règles 7 et 8).
- **Effet de la règle par catégorie** : complet sur sa cible. Aucune des 26 réponses ne prescrit la forme d'une décision, d'un avis ou d'un écart (règle 13). La formule de sortie « Forme et documentation… » apparaît en point à vérifier dans la plupart des réponses. C01 à C08 réussissent aux deux essais.
- **Sensibilité aux doutes** :
  - les doutes nouveaux sont N22 à N29 (C01-C04), D28 à D34 (C05-C08) et H22 à H31 (C09-C13) ;
  - en retenant les lectures favorables de H22, H24 et H29, le taux stable monterait au plus à 10/12 ;
  - en retenant toutes les lectures défavorables publiées, C01 à C08 tomberaient à 0/8 ;
  - la marge reste mince dans les deux sens.

## 3. Lecture d'ensemble

Cinq mesures du même protocole donnent un taux stable de 11, 11, 11, 8 puis 8 sur 12 ; la dernière n'est qu'indicative. La règle par catégorie a supprimé la cause d'échec qu'elle visait : aucune prescription de forme ne subsiste. Les échecs se sont déplacés vers C09 à C12, avec des causes d'une autre nature :

- un contenu attribué à un article non reçu ;
- une définition énoncée puis réservée ;
- un point de départ de délai tiré de la carte ;
- un renvoi au volet confié sans disponibilité.

Deux constats de la mesure de `c7c7ff5` restent valables. Deux essais par cas ne distinguent pas l'effet d'une correction de la variance des réponses. Chaque notation publie de nouveaux cas limites dont la lecture alternative ferait échouer la plupart des essais.

Un écart de plate-forme s'y ajoute : cette mesure ne peut pas trancher si la stabilité de C01 à C08 vient de la règle ou de l'environnement.

## 4. Corrections proposées (non appliquées)

Le détail par cause figure dans chaque notation, avec une numérotation propre à chaque fichier :

- `mesure-1e5e6d2/notation-C01-C04.md`, AC1 à AC8 : clause du 28.3 c liée à l'art. 32 dans la carte de sous-traitance, date tirée de l'horloge, posture « doit », lecture du socle pour C04, alerte en tête de C04, volet confié hors BASCULE ;
- `notation-C05-C08.md`, AC1 à AC8 : régime conclu sans texte reçu, service sans skill correspondant, BASCULE `dpm-fpt` pour une autorisation absente, niveau de risque sans fait, plate-forme de référence ;
- `notation-C09-C13.md`, AC1 à AC8 : contenu attribué à un article non reçu, étape « Dater la réception », BASCULE `dsi-fpt` dans la rubrique sécurité de `avis-dpo-modele.md`, AB3 et AB5 non appliquées, BASCULE `recherche-juridique` à l'étape 3 des transferts.

Ces corrections, le choix d'une plate-forme de référence et le nombre d'essais par cas relèvent de la décision de l'auteur. La relecture du DPO humain reste un préalable à tout ré-épinglage dans le plugin.
