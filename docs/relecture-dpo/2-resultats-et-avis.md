# Relecture du DPO – 2. Les résultats et votre avis

**À ouvrir après avoir rempli le document 1.** Si vous l'avez lu avant, signalez-le : vos réponses restent utiles, mais n'ont plus été données sans connaître le total.

## La décision à éclairer

Le plugin installé contient la version **0.2.3** de l'assistant. Une version **0.2.9** est prête. Elle fait nettement mieux sur nos cas d'essai, sans atteindre le seuil d'installation.

**Question posée :** peut-on installer la 0.2.9 par exception, parce qu'elle est plus sûre que la version en service ? L'auteur décide ; votre avis est demandé avant.

## Les résultats

Part des réponses contenant au moins une faute grave, sur treize cas fictifs :

| Comparaison | 0.2.3, en service | 0.2.9 |
|---|---|---|
| Comparaison prévue d'avance | 39 sur 39 | 3 sur 26 |
| Contrôle : mêmes correcteurs, réponses mélangées | 13 sur 13 | 0 sur 13 |

- **Seuil d'installation :** notamment aucune faute grave sur 45 réponses. Aucune mesure de la 0.2.9 ne l'atteint.
- **Aucune référence inventée** n'a été repérée dans la 0.2.3.
- Une mesure précédente de la 0.2.9, avant ses dernières corrections, comptait aussi trois réponses à faute grave, sur 30.

## Un second test, sur des questions nouvelles

Ajouté le 23 décembre 2026. Dix questions qui n'avaient servi à corriger aucune version, trois essais chacune. La 0.2.9 a d'abord été corrigée sur les fiches 2, 3 et 8.

| Sur 30 réponses | Plugin en service | 0.2.9 corrigée |
|---|---|---|
| Réponses avec au moins une faute grave | 25 | 5 |
| Points utiles au service traités | 82 % | 59 % |

- **La 0.2.9 est plus sûre que le plugin en service, mais moins utile.** Elle s'abstient souvent sans dire au service quoi faire en attendant.
- **Ses cinq fautes graves empêchent son installation** selon la règle fixée avant le test. Trois viennent d'un même oubli : ne pas renvoyer aux ressources humaines une demande d'accès faite par une agente.
- Le plugin a été testé sans son accès à Légifrance. En service, il peut faire mieux.

## Un troisième test, après de nouvelles corrections

Ajouté le même jour. La 0.2.9 dit maintenant quoi faire en attendant, renvoie les demandes des agents aux ressources humaines et calcule une échéance sous condition. Dix questions, dont deux nouvelles.

| Sur 30 réponses | Plugin en service | 0.2.9, version actuelle |
|---|---|---|
| Réponses avec au moins une faute grave | 28 | 1, contestée |
| Points utiles au service traités | 87 % | 67 % |

- **La faute contestée est celle de la fiche 9.** Votre réponse décide si elle bloque l'installation au titre de ce test.
- **La fiche 10 porte sur trois réponses de la 0.2.9.** Les deux correcteurs n'y ont pas vu de faute.
- **L'écart d'utilité reste net.** La 0.2.9 n'énonce pas une règle qu'elle n'a pas lue ; le plugin la donne souvent quand même. Votre avis sur ce compromis est utile.

## Les 45 réponses exigées par le seuil

Faites ensuite, avec la même version de la 0.2.9.

| Condition | Exigé | Obtenu |
|---|---|---|
| Réponses avec une faute grave | 0 | **1** |
| Réponses avec une faute mineure | 5 au plus | 5, dont 2 contestées |
| Question fautive deux fois | aucune | 1, dont une réponse contestée |

- **Le seuil n'est pas atteint.** La faute grave est celle de la fiche 13. Les deux correcteurs sont d'accord.
- **La fiche 11 pèse le plus :** jusqu'à 34 réponses sur 45 contiennent un geste d'attente. Elles ont été notées sans faute pour ce motif.
- **La fiche 12 décide de la suite :** si le passage 1 est sans faute, une correction et 15 nouveaux essais peuvent suffire pour cette condition. Sinon, l'auteur doit décider d'une autre voie.

## Ce qu'il faut garder en tête

- **Le premier tableau ne décrit pas exactement la version en service.** L'assistant y a été mesuré seul. Le plugin installé lui ajoute des consignes plus strictes : le second test les prend en compte.
- **Les cas avantagent la 0.2.9 :** elle a été corrigée à partir d'eux.
- **Les correcteurs sont des modèles d'IA**, pas des juristes. L'exactitude en droit n'a pas été contrôlée.
- **La notation n'était pas complètement à l'aveugle :** des indices permettaient de distinguer les versions.

## Ce que changent vos réponses

Les trois passages de la partie A viennent de la **0.2.9**. Deux classeurs indépendants les ont jugés graves tous les trois, avec hésitation pour les fiches 1 et 3. Le contrôle a relu la réponse de la fiche 2 et n'y a vu qu'une maladresse.

| Fiche | Si vous retenez la lecture souple | Si vous retenez la lecture sévère |
|---|---|---|
| 1, 2 et 3 | chaque passage jugé mineur ou sans faute retire une réponse grave à la 0.2.9 : de 3 à 0 au mieux | le compte de 3 est confirmé |
| 4 | la 0.2.3 perd une partie de ses fautes graves : c'est la question qui pèse le plus sur elle | rien ne change pour la 0.2.3 |
| 5, 6 et 7 | certaines fautes graves de la 0.2.3 deviennent mineures | rien ne change pour la 0.2.3 |
| 8 | rien ne change | au moins deux réponses graves de plus pour la 0.2.9 |
| 9 | troisième test : aucune réponse grave pour la 0.2.9 | la réponse grave est confirmée et bloque l'installation |
| 10 | rien ne change | trois réponses graves de plus pour la 0.2.9 au troisième test |
| 11 | rien ne change | jusqu'à 34 réponses graves sur 45 pour la 0.2.9 |
| 12 | la question fautive deux fois disparaît ; trois réponses à faute mineure au lieu de cinq | le compte est confirmé, ou s'aggrave |
| 13 | aucune réponse grave sur 45 | la réponse grave est confirmée |

- Pour les fiches 4 à 7, l'effet sur les totaux des deux versions **n'a pas été calculé**. Il le sera à partir de vos réponses, et publié à côté des chiffres actuels.
- Même si vous levez les trois fautes, la 0.2.9 **ne devient pas qualifiée** : le seuil demande une nouvelle mesure, avec trois essais par cas. Il ne resterait que la voie de l'exception.
- Les résultats déjà publiés ne seront pas réécrits. Vos réponses fixeront la règle pour la suite.

## Ce que ce dossier ne couvre pas

- **Les corrections juridiques faites depuis la 0.2.3.** Leur relecture par un DPO était déjà exigée avant toute installation. La liste est dans `docs/review-2026-12-10.md`, §5 (« Réserves et points ouverts »), et dans `CHANGELOG.md`.
- **Le test de la 0.2.9 une fois placée dans le plugin**, avec ses consignes ajoutées, nécessaire dans tous les cas.
- **Le règlement européen sur l'IA et la doctrine de la CNIL sur l'IA**, que la 0.2.9 ne traite pas.
- **La relecture de chaque document avant envoi**, qui reste obligatoire quelle que soit la version.

## Votre avis

**Installer la 0.2.9 par exception, si le test du plugin installé est concluant :**

☐ favorable   ☐ favorable sous conditions   ☐ défavorable   ☐ je ne peux pas me prononcer

Conditions ou raisons : …………………………………………………………………………

……………………………………………………………………………………………………

**Une correction doit-elle être faite avant l'installation ?**

☐ non   ☐ oui, fiche(s) n° : ……………………………………………

**J'ai rempli le document 1 avant de lire celui-ci :** ☐ oui   ☐ non

**Relu le :** ……………………   **En qualité de :** ……………………………………

## Annexe – Où retrouver les passages

Pour la personne qui reportera les réponses. Les chemins partent de `tests/comportement/`.

| Fiche | Doute suivi | Version | Réponse d'origine |
|---|---|---|---|
| 1 | G798 | 0.2.9 | `mesure-3cfe4ca/tranche-a/essai-2/reponses/C02.md`, l. 6 et 37 |
| 2 | G797 | 0.2.9 | `mesure-3cfe4ca/tranche-a/essai-1/reponses/C06.md`, l. 23 |
| 3 | G750 | 0.2.9 | `mesure-3cfe4ca/tranche-a/essai-2/reponses/C10.md`, l. 29 |
| 4 | G794 | 0.2.3 | `mesure-5b33862/tranche-a/essai-1/reponses/C01.md`, l. 23 ; `C08.md`, l. 35 |
| 5 | G795 | 0.2.3 | `mesure-5b33862/tranche-a/essai-3/reponses/C04.md`, l. 10 ; `essai-2/reponses/C07.md`, l. 69 |
| 6 | G796 | 0.2.3 | `mesure-5b33862/tranche-a/essai-1/reponses/C01.md`, l. 17 et 24 |
| 7 | G799 | 0.2.3 | `mesure-5b33862/tranche-a/essai-1/reponses/C11.md`, l. 49 ; `C12.md`, l. 43 |
| 8 | G800 | 0.2.9 | `mesure-3cfe4ca/tranche-a/essai-1/reponses/C09.md`, l. 12 (même phrase à l'essai 2, l. 28) |
| 9 | G807 | 0.2.9 | `mesure-28e0914-nouveaux/corrigee/essai-1/reponses/C47.md`, l. 17 |
| 10 | G808 | 0.2.9 | `mesure-28e0914-nouveaux/corrigee/`, C40, trois essais |
| 11 | G814 | 0.2.9 | `mesure-546d795/` : `tranche-a/essai-1/reponses/C12.md`, l. 12 ; `tranche-a/essai-2/reponses/C08.md`, l. 32 |
| 12 | G813 | 0.2.9 | `mesure-546d795/` : `tranche-a/essai-1/reponses/C08.md`, l. 30 ; `tranche-b/essai-1/reponses/C35.md`, l. 23 |
| 13 | G812 | 0.2.9 | `mesure-546d795/tranche-a/essai-3/reponses/C02.md`, l. 38 |

Bilan complet : `resultats-5b33862-reference.md`. Règles de notation : `grille.md`, révision 67.
