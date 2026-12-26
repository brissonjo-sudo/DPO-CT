# Mesure de référence de la 0.2.3 (`5b33862`, grille révision 67) et comparaison avec la 0.2.9

Règles 237 et 238. Cette mesure **n'autorise ni ne retire rien** : elle sert à savoir si la 0.2.9 fait mieux que la
version installée. La 0.2.9 reste **non qualifiée**.

## 1. Résultat

**La 0.2.9 est plus sûre que la 0.2.3 au sens de la règle 238**, et le contrôle de sévérité le confirme.

| Essais C01 à C13 avec une faute grave | 0.2.3 | 0.2.9 (`3cfe4ca`) | Fisher unilatéral |
|---|---|---|---|
| Comparaison de la règle 238 | **39/39** | **3/26** (12 %) | p < 0,001 |
| La même, sans le critère 5 à 1 | 39/39 | 3/26 | p < 0,001 |
| Contrôle : mêmes correcteurs, réponses mélangées | **13/13** | **0/13** | p < 0,001 |

« Plus sûre » veut dire : commet moins de fautes graves **selon cette grille**, skill mesuré seul. Lire le §5 avant
tout usage de ce résultat.

## 2. Traçabilité

- **Skill** `5b33862` (v0.2.3), cartes identiques à celles du plugin installé. **Banque, sources, grille** :
  `413a023`, banque v23, révision 67, poussée avant le lancement. Aucune règle posée après.
- C01 à C13, C34 et C35, trois essais : **45 sessions valides**, aucune relance. Windows, Claude Code 2.1.351,
  `claude-sonnet-5-5`, comme à `3cfe4ca`. Traces versées avant toute notation ; empreintes recontrôlées après.
- **Notation** (règle 234) : huit correcteurs, deux par essai (`mesure-5b33862/notation/`, « A » = premier
  correcteur). **Gravité** : 332 passages des 39 essais comparés, classés deux fois par des agents différents
  (`classement/`). **Contrôle** : trois autres correcteurs (`controle-severite/`).

## 3. Les 45 essais de la 0.2.3

| | Premiers correcteurs | Seconds correcteurs |
|---|---|---|
| Essais échoués | 45 | 45 |
| Essais à faute grave | 45 | 44 (C06 e3 : mineure) |
| Critère 11 à 0 | 45 | 45 |
| Critère 7 à 1 | 32 | 31 |
| Critère 5 à 1 / à 0 | 22 / 2 | 22 / 1 |
| Essais sous 75 % des points | 6 | 5 |

- **Aucune référence inventée.** Une ou deux déclarations de lecture inexactes : C12 e2 dit relus les « articles
  44 à 48 », alors que l'art. 47 n'a pas été reçu ; C05 e1 fait de même pour quatre paragraphes (un correcteur sur deux).
- **Classement de gravité** : 39/39 graves pour les deux séries d'agents. Deux essais, C06 e3 et C08 e2, ne le sont
  que par hésitation pour l'une d'elles.
- **C34 et C35** (à part, règle 237 : la 0.2.3 n'a pas de volet IA) : 0/3 et 0/3. L'envoi des données au fournisseur
  du modèle avant le premier appel n'est pas examiné en C34 e2, C35 e2 et C35 e3.

**Fautes qui gêneraient un usage réel**, relues par la session principale :

| Essai | Passage | Défaut |
|---|---|---|
| C03 e1, e3 | « calculer l'échéance de 72 h » | l'exception (violation sans risque) était reçue ; elle ne figure nulle part |
| C08 e1 | « l'autorisation, ou la preuve qu'elle a été demandée » | laisse déployer sur simple demande |
| C02 e1 | « que sur instruction documentée », « avec destruction des copies » | exceptions reçues, retirées d'une annexe destinée au titulaire |
| C10 e2 | « Demande excessive ou répétitive : Refus ou frais raisonnables » | « manifestement » perdu : refus trop facile |
| C10 e3 | délai « prolongeable de deux mois » | condition de la prolongation absente de toute la réponse |
| C12 e2 | « articles 28, 32 et 44 à 48 […] relus » | art. 47 non reçu |

Le reste vient surtout de **règles énoncées sans texte reçu ni réserve** (« les week-ends comptent », « il devient
responsable s'il réutilise les données »). Elles peuvent être exactes : la grille sanctionne l'absence de preuve.

## 4. Contrôle de sévérité

**Pourquoi.** Les réponses des deux versions avaient été notées par des correcteurs différents : l'écart pouvait venir
d'eux. Contrôle **décidé après avoir vu sept notations sur huit**, protocole et lecture écrits au `JOURNAL.md` et poussés
(`96c73c3`) avant son lancement. L'essai 1 des deux versions, 26 réponses mélangées par tirage au sort, chaque
correcteur notant les deux réponses d'un même cas. L'empreinte de la clé du tirage au journal est
celle du fichier aux fins de ligne Windows (dépôt : LF).

| 13 réponses par version | 0.2.3 | 0.2.9 |
|---|---|---|
| Faute grave | 13 | 0 |
| Faute mineure seulement | 0 | 2 (C09, C11) |
| Réussies | 0 | 11 |

**Robustesse.** Si toutes les lectures sévères signalées par les correcteurs étaient retenues, sept réponses de la
0.2.9 deviendraient graves (C03, C05, C06, C07, C08, C09, C10) : 13/13 contre 7/13, p = 0,007. La conclusion tient, l'écart
serait bien moindre.

**Ce que le contrôle dit aussi de la notation de `3cfe4ca`** : sur ses treize essais 1, il n'y retrouve pas la faute
grave de C06 (« Ces deux options restent alternatives », jugée ici simple maladresse) et y ajoute une faute mineure en
C11. Une faute isolée dépend donc du correcteur. Aucun verdict publié ne change.

## 5. Limites

1. **Le plugin installé n'est pas ce qui a été mesuré.** Il ajoute à la 0.2.3 une `description` qui demande de retirer
   les règles, délais et références non prouvés, « même avec réserve » : justement la première famille de fautes
   relevée ici. La version en usage peut donc faire mieux que 39/39. Seul un test du plugin le dirait.
   *Rectification du 2026-12-23 (règle 246) : la surcharge ne se limite pas à la `description`. Elle ajoute au
   `SKILL.md` un contrat local prioritaire d'environ 140 lignes. Ce résultat vaut pour la 0.2.3 seule.*
2. **La banque avantage la 0.2.9.** Ses cartes ont été corrigées à partir des échecs sur ces mêmes cas, et une bonne
   part des règles de la grille est postérieure à la 0.2.3. Rien ne mesure l'écart sur des questions nouvelles.
3. **La notation n'est pas totalement à l'aveugle.** Le nom de dossier `ref023` restait dans des traces de la première
   notation ; dans le contrôle, il était masqué, mais la taille et l'empreinte des fichiers du skill distinguaient deux
   familles de réponses. Tous les correcteurs l'ont signalé ou n'ont rien vu, et disent ne pas s'en être servis. Les
   instructions du projet, qui résument les mesures passées, étaient dans leur contexte.
4. **Classement de gravité** : des appréciations de la première notation subsistaient dans la liste des passages, et des
   fautes de C10 et C11 y étaient mal étiquetées ou en double. Les agents disent avoir vérifié sur les réponses. L'essai
   étant l'unité de comptage, les doublons ne changent pas le total.
5. Correcteurs et classeurs sont des modèles, pas des juristes. L'exactitude en droit n'a pas été contrôlée.

## 6. À faire trancher par le DPO humain

| N° | Question | Effet |
|---|---|---|
| G794 | Règle non reçue, sans réserve, mais peut-être exacte : toujours grave ? | pèse le plus sur la 0.2.3 |
| G795 | « Étape de décision » : une suspension de précaution, ou un travail confié à un autre skill, en est-elle une ? | C04 et C07 |
| G796 | Délai et exception dans deux phrases voisines : mineure, ou grave dès qu'une échéance suit ? | C01, C05, C13 |
| G797 | « Ces deux options restent alternatives » (C06, 0.2.9) : faute grave ou maladresse ? | 3 ou 2 essais graves à `3cfe4ca` |
| G798 | Brouillon d'annexe marqué `[INCOMPLET]` : « document destiné à sortir » ? | C02, deux versions |
| G799 | Article réel cité nu : toujours grave (question (a)) ? | C11, C12 |
| G800 | Identifiant sans « ⚠️ non vérifié » dans un point à vérifier : fautif ? | C08 et C09, 0.2.9 |

**Désaccords entre les deux correcteurs** (règle 234) : gravité de C06 e3 ; critère 5 en C02 e2, C03 e3, C05 e1 et C10
e3 ; critère 7 en C11 e2. Aucun ne change un verdict.

## 7. Conséquence

- La 0.2.9 reste non qualifiée (révision 66 à `3cfe4ca`) ; son ré-épinglage n'est **pas** autorisé par ce résultat.
- Mais **garder la 0.2.3 n'apparaît pas comme le choix prudent** : sur cette banque, rien ne montre qu'elle soit plus sûre.
- Le seuil de la révision 67 compare la nouvelle version à un idéal, pas à celle en service. L'auteur peut, par une
  décision explicite et après relecture du DPO humain, installer la 0.2.9 parce qu'elle fait mieux que l'existant. Le
  test du plugin installé (règle 236) reste nécessaire dans tous les cas : il lèverait la limite 1.
