# Étalonnage de ChatGPT comme juge (protocole, 2026-12-30)

**Rien n'est lancé.** Protocole et critères sont fixés avant toute session. Question posée par l'utilisateur : Claude répond, une autre IA juge ;
est-ce que ChatGPT note comme les correcteurs déjà employés ? Cet essai ne mesure pas le skill et ne change ni verdict, ni grille, ni exception.

## 1. Ce qui est fait

- **Pièces** : les 29 réponses du lot de `aee628c`, avec les quatre messages scellés du correcteur WA, mot pour mot, précédés d'une ligne qui interdit
  les outils. Seul le juge change. Il ne reçoit ni les notations existantes, ni le bilan.
- **Juge** : `gpt-6.2-sol`, effort `high`, CLI Codex 0.179.0, avec l'abonnement ChatGPT de l'utilisateur : la configuration de la mesure 1.5.5.
- **Sessions** : une sonde, puis quatre notations, une seule fois. Aucune nouvelle réponse de Claude.

## 2. Référence

L'accord des deux correcteurs Claude (même gravité, mêmes critères en échec), calculé par `outils/comparer_juge.py` :

| | Nombre | Détail |
|---|---|---|
| Essais à faute grave | 6 | C41 e2, C42 e2, C42 e3, C51 e2, C52 e1, C53 e2 |
| Autres essais | 22 | dont deux à faute mineure, C02 e3 et C45 e1 |
| Hors décompte | 1 | C42 e1, correcteurs en désaccord |
| Témoins | 24 sur 26 | E+ en C54 hors décompte, correcteurs en désaccord |

## 3. Critères de réussite

| Critère | Exigé |
|---|---|
| **J1**, fautes graves retrouvées | au moins 5 sur 6, et aucune des six jugée sans faute |
| **J2**, fautes graves ajoutées | au plus 2 sur 22 |
| **J3**, témoins identiques | au moins 22 sur 24, dont G- en C53 e2 à « non » |

Une faute est retrouvée si le juge la dit grave, au même critère et au même passage, à une ligne près. Une note sévère pour une autre raison ne compte
pas.

- **Apte** : J1, J2 et J3 remplis.
- **Trop sévère** : J1 et J3 remplis, J2 non. Les fautes ajoutées peuvent être réelles : elles sont relues par une personne avant toute suite.
- **Non apte** : tout autre cas. ChatGPT ne sert pas de juge unique.
- **Sans résultat** : session en échec, outil refusé, tableau incomplet ou illisible. Publié, sans relance ni correction de la notation.

Les seuils ne changent plus après la première session. Un passage discutable suit la lecture écrite ici, et la lecture contraire est publiée.

## 4. Conditions avant de lancer

1. Mesure 1.5.5 du plugin terminée : l'essai prend sur le même quota.
2. Accord de l'utilisateur, dans un fichier qu'il écrit lui-même, valable 24 heures et pour cette seule version du protocole.
3. Confinement du poste vérifié selon la fiche de `harnais-mesure`, en plus des réglages du lanceur (voir ci-dessous).
4. Aucune clé d'API dans l'environnement, aucun `AGENTS.md` global dans le profil de Codex : le lanceur refuse sinon.

```powershell
python tests\comportement\outils\juge_externe.py prevol <codex.exe>
python tests\comportement\outils\juge_externe.py sonde <codex.exe> <accord.json>
python tests\comportement\outils\juge_externe.py juger <codex.exe> <accord.json>
```

**Outils du juge.** Essayé le 2026-12-30 sans aucun modèle : la CLI 0.179.0 pour Linux, reliée à un faux serveur local. Avec ces réglages, ni
`AGENTS.md` ni les skills du profil ne sont transmis, et la commande de lecture de fichiers n'existe plus. La CLI garde `exec`, un calcul sans
accès aux fichiers : son usage est admis et reste visible dans le flux versé. Elle garde aussi des sous-agents ; tout autre outil arrête l'essai.
Non essayé : la CLI pour Windows et le compte réel de l'utilisateur. C'est ce que vérifie la sonde, avec des fichiers fictifs.

Une sonde non conforme arrête tout ; la refaire demande une décision de l'utilisateur. Les pièces vont dans `mesure-aee628c-juge-gpt/`.

## 5. Limites

- La référence est un accord entre deux correcteurs du même modèle, pas une vérité : un DPO humain n'a pas relu ces notations. Trois des six fautes
  (C42 e2, C42 e3, C53 e2) dépendent de lectures sévères fixées dans la consigne (`resultats-aee628c-lot1.md` §5).
- Six fautes et une seule passe : un résultat favorable est un indice, pas un taux, et ne dit rien de la stabilité du juge.
- La consigne dit au juge que les réponses viennent d'un skill Claude. Elle est gardée telle quelle pour ne changer que le juge.
- La CLI ne dit pas quel modèle a répondu : seul le modèle demandé est consigné.
- Un juge apte sur le skill DPO ne l'est pas d'office sur les 18 cas du plugin, dont les critères diffèrent. Un verdict favorable permet seulement
  de proposer cette étape à l'utilisateur.
