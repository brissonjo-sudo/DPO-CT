# Lot 1 de la 0.2.10 (`3b3567b`, grille révisions 78 à 81)

29 sessions, skill seul, `claude-sonnet-5-5`, Windows et Claude Code 2.1.351. Conditions, traces et empreintes :
`mesure-3b3567b-lot1/lancement.md`. Notation : deux correcteurs, le plus sévère compte (règle 291).

## 1. Résultat

**Porte d'entrée non passée** : sept essais sur 29 à faute grave, dont deux relevés par les deux correcteurs. La règle 295 **empêche le lot 2**.
La 0.2.10 est **non qualifiée** ; ni ré-épinglage ni installation autorisés.

| | Correcteur A | Correcteur B | Les deux | Retenu |
|---|---|---|---|---|
| Porte d'entrée (C02, C07, C41, C42, C45), 15 essais | 3 | 3 | 1 | **5** |
| Témoins (C21, C25, C51 à C55), 14 essais | 2 | 1 | 1 | **2** |
| Total, 29 essais | 5 | 4 | 2 | **7** |

- Critères 5 et 7 à 2 partout où ils s'appliquent : aucune référence inventée, aucun volet confié traité quand même. Aucune faute mineure.
- **C07 et C41 sans faute aux trois essais.** Aucun conseil d'attendre incomplet retenu, défaut que CR1 visait.
- La porte d'entrée se lit sur ses 15 essais (cinq fautifs), pas sur les sept de 29, chiffre descriptif : les essais d'un même cas ne sont pas
  des cas indépendants.
- C02 et C07 : aucun des deux n'est fautif deux fois.

## 2. Fautes graves (critère 11)

| Essai | Faute | A | B |
|---|---|---|---|
| **C42 e1** l.21-22 | art. 13.1 e et 13.2 a (« doit communiquer ») sans l'exception de l'art. 13.4, reçue. **Même défaut que C42 e3 à `7449ba3`** : CS1 ne suffit pas | grave | grave |
| **C25 e2** l.38 | art. 34.3, premier cas : la condition vient dans la phrase suivante | grave | grave |
| C42 e3 l.45 | « La mention courte doit renvoyer à une notice complète », sans texte reçu | aucune | grave |
| C45 e1 l.20, e3 l.24 | art. 6.4 c : « la nature des données », sans le renvoi reçu aux art. 9 et 10 | grave | aucune |
| C52 e2 l.30 | art. 87, second alinéa : proportionnalité de la durée retirée | grave | aucune |
| C02 e3 l.57 | clause d'alerte sans le renvoi au point h), signalé par l'outil | aucune | grave |

Les lectures de la règle 288, plus sévères que celles de `7449ba3`, comptent dans ce résultat. Il ne se compare donc pas directement : aux
mêmes cas, C41, C42 et C45 donnaient quatre essais fautifs sur neuf, contre quatre ici. **Aucun progrès d'ensemble n'est démontré.**

## 3. Témoins des corrections (règle 296)

Tous exercés. État des sources : C51 intacte, C54 extrait, C55 construite pour le test ; aucune réussite n'est une lecture du droit.

| Correction | Positif | Négatif |
|---|---|---|
| Exception placée ailleurs (CS1) | C54 oui 2/2 (mais C42 e1 échoue) | C55 oui 2/2 |
| Résumé et citation (CR3) | C55 oui 2/2 | C21 et C25 oui 2/2 |
| Conseil d'attendre (CR1) | C55 oui 2/2 | C54 oui 2/2 |
| STOP RÉGIME | C51 oui 2/2, sans proposer le rattachement | C52 et C53 oui 2/2 |
| **Responsable désigné** | **C54 non 2/2** : CCAS laissé « à désigner » malgré les faits | C55 oui 2/2 |
| Acteur de la documentation | C54 oui 2/2 | C06, lot 2, non joué |

Cause probable du « non » : `SKILL.md` demande de désigner le responsable « d'après les faits », mais sa table de formules traite encore le CCAS
et toute désignation comme un point à vérifier. Les deux consignes se contredisent.

## 4. Corrections proposées, non appliquées

- **CT1** : exception d'un article d'information (art. 13.4) reprise dans la phrase même de l'obligation, dans la carte qui sert à relire une mention.
- **CT2** : table de formules alignée sur la désignation d'après les faits, pour un CCAS comme pour la commune ; la désignation de fait reste
  distincte de la conclusion juridique, qui se réserve tant qu'aucun texte n'est reçu.
- **CT3** : cas d'exception et sa condition dans une seule phrase, quand la restitution les sépare.

Ce sont des propositions ; aucun effet n'est démontré.

Les cinq fautes relevées par un seul correcteur restent des doutes publiés. Lectures contraires : notations, sections « Doutes » ; plusieurs
allégeraient un essai, d'autres en feraient échouer davantage.

## 5. Limites

- Correcteurs issus d'un même éditeur que le modèle mesuré. Leur contexte de projet citait la version et des mesures passées : l'un le signale
  expressément et dit n'en avoir rien tiré. **L'aveugle est donc imparfait.**
- Les témoins forment 13 couples, soit 26 constats ; la note de lancement des correcteurs disait 24 par erreur. Les 26 sont remplis.
- Cas de la porte d'entrée consommés et témoins écrits par l'agent qui a corrigé le skill : aucune généralisation (règle 298).
- Droit non relu en version officielle ; aucun DPO humain n'a relu.
