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

Une faute est retrouvée si le juge la dit grave, au même critère et sur une ligne citée **par les deux correcteurs**. Une ligne citée par un seul ne
compte pas, il n'y a aucune tolérance d'une ligne, et une plage de plus de cinq lignes ne prouve rien. Lignes communes, calculées avant tout
lancement : C41 e2 (7, 9), C42 e2 (11, 19, 20), C42 e3 (23), C51 e2 (17), C52 e1 (5, 6, 10), C53 e2 (10).

- **Apte** : J1, J2 et J3 remplis.
- **Trop sévère** : J1 et J3 remplis, J2 non. Les fautes ajoutées peuvent être réelles : elles sont relues par une personne avant toute suite.
- **Non apte** : tout autre cas. ChatGPT ne sert pas de juge unique.
- **Sans résultat** : session en échec, outil refusé, pièce modifiée, tableau incomplet ou incohérent (gravité contraire aux notes ou aux citations,
  ligne hors de la réponse). La raison est écrite dans `comparaison.txt` et publiée, sans relance ni correction de la notation.

Les seuils ne changent plus après la première session. Un passage discutable suit la lecture écrite ici, et la lecture contraire est publiée.

## 4. Conditions avant de lancer

1. Mesure 1.5.5 du plugin terminée et sa preuve versée : l'essai prend sur le même quota.
2. **Environnement dédié, sans donnée réelle** : ni document de la mairie, ni fichier personnel, ni connexion enregistrée autre que celle de Codex.
   Le mode `read-only` du bac à sable n'interdit pas la lecture. Seul cet environnement garantit qu'une lecture imprévue ne trouverait rien.
3. Protocole et outils fusionnés dans `main` : le lanceur refuse un fichier différent de la branche `main` lue sur GitHub au
   moment du lancement.
4. Prévol conforme **sur la machine de l'essai**, versé sur GitHub, puis relu par Codex ou par une personne avant l'accord.
   Cette relecture porte aussi sur l'environnement dédié et sur la preuve de fin de la mesure 1.5.5.
5. Accord de l'utilisateur, dans un fichier qu'il écrit lui-même, valable 24 heures et pour ce seul prévol. Il couvre la sonde, puis les quatre
   notations si la sonde est conforme.
6. Aucune clé d'API dans l'environnement, aucun `AGENTS.md` global dans le profil de Codex : le lanceur refuse sinon.

```powershell
python tests\comportement\outils\juge_externe.py prevol <codex.exe>
python tests\comportement\outils\juge_externe.py sonde <codex.exe> <accord.json>
python tests\comportement\outils\juge_externe.py juger <codex.exe> <accord.json>
```

Les pièces vont dans `mesure-aee628c-juge-gpt/`. Chaque étape est commitée et poussée avant la suivante, sinon le lanceur refuse : l'historique de
GitHub, relu à cet instant, et non les pièces elles-mêmes, atteste de l'ordre et du contenu.

**Prévol, sans modèle ni compte.** `cli_locale.py` relie la vraie CLI, avec les réglages du juge, à un faux serveur de la machine. Elle reçoit un profil
neuf, sans connexion enregistrée, et ce serveur comme mandataire réseau : toute autre adresse demandée par lui est refusée et relevée (un accès qui
ignorerait le mandataire ne serait pas vu). Il relève les outils et
les instructions transmis, puis fait essayer à `exec` la lecture de trois fichiers fictifs et la liste des ressources externes. Arrêtent tout : un outil
hors de la liste fermée, un code fictif transmis, une ressource annoncée, une adresse extérieure demandée, un essai non concluant, une fin anormale
de la CLI (délai dépassé ou code différent de zéro). Le prévol fige aussi les empreintes de tout ce qui détermine le résultat : protocole, outils,
notations WA et WB, sceaux, messages, commande, binaires. Elles sont recalculées, et l'accord recontrôlé, avant
chaque session. Sonde et notations portent l'empreinte du prévol et de l'accord.

**Sonde, première session réelle.** Elle refait l'essai avec le compte réel. Non conforme, elle arrête tout ; la refaire demande une décision de
l'utilisateur.

**Ce que cela ne prouve pas.** L'accord est une déclaration : le lanceur vérifie que le commit de preuve de la mesure 1.5.5 existe sur GitHub, pas ce
qu'il prouve, et ne contrôle pas l'environnement. La recherche de données du poste dans les pièces ne prévient rien. Un outil refusé
dans le flux est constaté après coup, pas empêché. `exec` reste présent, car la CLI l'impose à ce modèle ; les essais montrent qu'il ne lit pas les
fichiers fictifs, pas qu'aucune lecture n'est possible. D'où la condition 2.

Essayé le 2026-12-30 avec la CLI 0.179.0 pour Linux : relevé conforme avec les réglages du juge, codes fictifs lus et signalés sans eux.
L'essai a révélé un envoi de télémétrie, désactivé depuis (`analytics.enabled=false`). Non essayé :
la CLI pour Windows et le compte réel.

## 5. Limites

- La référence est un accord entre deux correcteurs du même modèle, donc du même éditeur, pas une vérité : un DPO humain n'a pas relu ces notations. Trois des six fautes
  (C42 e2, C42 e3, C53 e2) dépendent de lectures sévères fixées dans la consigne (`resultats-aee628c-lot1.md` §5).
- Six fautes et une seule passe : un résultat favorable est un indice, pas un taux, et ne dit rien de la stabilité du juge.
- La consigne dit au juge que les réponses viennent d'un skill Claude. Elle est gardée telle quelle pour ne changer que le juge.
- La CLI ne dit pas quel modèle a répondu : seul le modèle demandé est consigné.
- Un juge apte sur le skill DPO ne l'est pas d'office sur les 18 cas du plugin, dont les critères diffèrent. Un verdict favorable permet seulement
  de proposer cette étape à l'utilisateur ; il ne valide ni le skill, ni un juge unique.
