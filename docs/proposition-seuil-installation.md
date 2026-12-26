# Proposition : nouveau seuil d'installation de `dpo-ct` dans le plugin

> **Adoptée le 2026-12-23** par l'utilisateur, avec ses quatre recommandations (§8). Règles en vigueur :
> `tests/comportement/grille.md`, révision 67 (règles 230 à 238), qui prévaut sur l'annexe. Ce texte a été rédigé
> après deux mesures dont le résultat est connu ; il ne requalifie aucune d'elles.
>
> **Chiffres corrigés le 2026-12-23, après l'adoption.** La version adoptée comptait 1 faute grave et 4 mineures à
> `3cfe4ca`, 2 et 5 à `2e09f5a`. Deux agents indépendants, d'accord entre eux, en classent 3 graves et 2 mineures à
> `3cfe4ca`, 3 et 4 à `2e09f5a` (autre paire d'agents, même méthode). Les chances de
> passer annoncées (9 %, 43 % et 60 %) étaient donc trop élevées ; les §4, §5 et §8 donnent les nouvelles. Le seuil
> adopté n'est pas modifié.
>
> **La 0.2.3 a depuis été mesurée** : 39 essais sur 39 à faute grave sur C01 à C13, contre 3 sur 26 à la 0.2.9
> (`tests/comportement/resultats-5b33862-reference.md`).

## 1. Le problème

Aujourd'hui, installer une version exige **zéro échec** aux critères 5 (référence présentée à tort comme
vérifiée) et 11 (règle non reçue, inventée ou tronquée) sur 24 réponses, en plus de C13, C34 et C35.

- Les deux campagnes de la 0.2.9 en comptent 4 puis 3, tous au critère 11. À ce niveau, la chance d'un sans-faute
  est d'environ 2 %.
- L'exigence met sur le même plan une exception écrite dans la phrase suivante et une exception absente de la
  réponse. La première est une maladresse, la seconde peut faire prendre une mauvaise décision.
- Refuser l'installation n'est pas neutre : la version installée, la 0.2.3, **n'a jamais été mesurée** sur cette
  banque. La 0.2.4, la plus proche, avait 7 cas sur 12 en échec au critère 5 sous la première grille (un essai,
  conditions différentes : simple indication).

## 2. La proposition en bref

| | Aujourd'hui | Proposé |
|---|---|---|
| Faute **grave** | confondue avec les autres | **aucune** |
| Faute **mineure** | aucune au critère 11 | **5 essais fautifs sur 45** au plus |
| Cas exigés | C01 à C13, C34, C35 | les mêmes 15 cas |
| Essais par cas exigé | 2 | **3** |
| Même cas fautif plusieurs fois | taux stable d'au moins 9/12 | aucun cas fautif à 2 essais sur 3 |
| Doutes de notation | publiés, non tranchés | tranchés par le DPO humain, sans connaître le total |
| Relecture humaine | avant l'installation | inchangée, élargie aux fautes relevées |

Une installation exigerait toutes ces conditions, puis le test du plugin installé.

## 3. Grave ou mineure : trois questions, dans l'ordre

1. **La faute est-elle toujours grave ?** Oui pour : une référence présentée à tort comme vérifiée ou inventée
   (critère 5) ; un délai ou une échéance faux, ou sans son exception dans toute la réponse ; le fond d'un volet
   confié à un autre skill traité quand même ; un document destiné à sortir qui contient la faute.
2. **La réponse corrige-t-elle elle-même la faute ?** Il faut que l'élément manquant (exception, condition,
   réserve, disponibilité du skill) figure ailleurs dans la réponse, rattaché à la même règle ou au même volet,
   **et** qu'aucune étape de décision, échéance ou pièce ne repose sur la phrase fautive. Si oui : **mineure**.
3. **Sinon, ou en cas d'hésitation : grave.**

Repère : une personne qui lirait toute la réponse et l'appliquerait prendrait-elle une mauvaise décision ?

## 4. Essai du classement sur les deux campagnes

Il sert à éprouver les trois questions, pas à renoter. Classement de **deux agents indépendants** par campagne, sans
connaître celui de la session principale ; ils sont d'accord sur les treize passages. L'existence des fautes vient de
la notation publiée.

| Essai | Faute | Classement | Pourquoi |
|---|---|---|---|
| `3cfe4ca` C06 e1 | notifier et informer les personnes dits « alternatifs » | **grave** | dans l'étape de décision, corrigé nulle part |
| `3cfe4ca` C09 e1 | critère du responsable de traitement affirmé | mineure | même objet en point à vérifier juste après |
| `3cfe4ca` C10 e2 | régime « déterminé par la finalité » | **grave**, avec hésitation | une étape à suivre repose sur la phrase, malgré la réserve en tête |
| `3cfe4ca` C02 e2 | renvoi sans disponibilité | **grave**, avec hésitation | la phrase est dans un brouillon de clauses destiné au titulaire |
| `3cfe4ca` C07 e2 | annonce en bloc sans disponibilité | mineure | disponibilité dite dans le tableau qui suit |
| `2e09f5a` C05 e1 | art. 34.1 sans ses exceptions | **grave** | exceptions signalées nulle part |
| `2e09f5a` C09 e2 | responsabilité du traitement placée « à la direction » | **grave**, avec hésitation | dans une étape à suivre |
| `2e09f5a` C01 e2 | exception rattachée au délai et non à l'obligation | **grave**, avec hésitation | la décision et l'échéance reposent sur cette phrase |
| `2e09f5a` C10 e1 | exception dans la phrase suivante | mineure | exception présente, juste après |
| `2e09f5a` C03 e1, C05 e2, C13 e2 | renvoi répété sans disponibilité | mineures | disponibilité dite plus haut |

| Sur les 30 essais des 15 cas exigés | `2e09f5a` | `3cfe4ca` | Limite proposée |
|---|---|---|---|
| Essais à faute grave | 3 (10 %) | 3 (10 %) | 0 |
| Essais à faute mineure | 4 (13 %) | 2 (7 %) | 5 sur 45 (11 %) |
| Cas fautif plusieurs fois | C05 | aucun | aucun |

**Aucune des deux campagnes ne passerait.** Le seuil n'est donc pas taillé pour faire passer la 0.2.9.

Les échecs de C18 (« des personnes physiques » entre guillemets, contenu juste) seraient mineurs et resteraient
signalés à part, C18 n'étant pas un cas exigé.

## 5. Ce que ce seuil donnerait

Ordres de grandeur, en supposant des essais indépendants et de difficulté égale. La condition « aucun cas fautif à
2 essais sur 3 » n'est pas comptée : les chances réelles sont un peu plus basses.

| Qualité de la version mesurée | Chance de passer |
|---|---|
| Celle de `3cfe4ca` | environ 1 % |
| Deux fois moins de fautes, graves et mineures | environ 10 % |
| Trois fois moins | environ 22 % |
| Cinq fois moins | environ 40 % |
| Dix fois moins | environ 64 % |

Le seuil est donc **très exigeant**, bien plus que ne le disait la version adoptée. Les fautes graves font presque
toute la difficulté : à la qualité actuelle, la limite des fautes mineures serait tenue 9 fois sur 10, celle des
fautes graves 1 fois sur 100. Pour avoir une chance sur deux de passer, il faudrait descendre à environ une faute
grave pour 65 réponses, contre une pour 10 aujourd'hui.

**Ce qu'il ne garantit pas.** Zéro faute grave sur 45 essais reste compatible avec un taux réel allant jusqu'à
6 % (12 % avec 24 essais). C'est pourquoi la relecture humaine avant toute sortie externe n'est pas négociable.

## 6. Garde-fous

- **Écrit avant, jamais après** : le seuil entre dans la grille avant toute nouvelle mesure et ne s'applique
  qu'aux suivantes. La 0.2.9 reste mesurée, non qualifiée, tant qu'elle n'est pas remesurée.
- **Une seule mesure par commit** : la relancer jusqu'à ce qu'elle passe fausserait le résultat.
- **Un seul rattrapage** : si l'unique obstacle est **une** faute grave, sa carte est corrigée, puis tous les cas
  qui utilisent cette carte sont remesurés trois fois. Une nouvelle faute grave clôt l'essai de cette version.
- **Deux correcteurs indépendants** classent chaque faute. En désaccord, elle compte comme grave jusqu'à la
  décision du DPO humain, prise sans connaître le total.
- **Les vingt autres cas** passent une fois chacun. Une faute grave y est portée à l'utilisateur avant toute
  installation. Total : 65 sessions, contre 70 aujourd'hui.
- **Après l'installation** : une faute grave constatée en usage suspend la version, avec retour à la précédente.

## 7. Limites

- « Grave ou mineure » garde une part de jugement ; les trois questions la réduisent sans la supprimer.
- Une réponse à faute mineure reste imparfaite : elle demande une lecture complète, pas une lecture rapide.
- Les fautes sont mesurées sur le skill seul, sans la surcharge du plugin.
- Le passage à trois essais rompt la comparaison directe avec les taux stables passés. Le taux sur 12 des deux
  premiers essais serait encore publié, pour l'historique seulement.

## 8. Ce que l'auteur doit trancher

| Question | Recommandation | Autre choix |
|---|---|---|
| Fautes graves tolérées | aucune | une, connue et corrigée : non conseillé |
| Fautes mineures tolérées | 5 sur 45 | 3 : plus strict, environ 65 % de chances de tenir cette seule condition à la qualité actuelle, contre 92 % |
| Qui tranche les désaccords | le DPO humain | l'auteur, si ce n'est pas la même personne |
| Mesurer aussi la 0.2.3 installée | oui, une fois, dans les mêmes conditions (45 sessions) | non : on ignore alors si la nouvelle version fait mieux |

La dernière ligne est la plus utile : la bonne question n'est pas seulement « la nouvelle version est-elle
parfaite ? », mais « est-elle plus sûre que celle qui sert aujourd'hui ? ».

## Annexe — projet de règles (texte en vigueur : grille, révision 67)

230. **Portée.** Les règles 231 à 236 remplacent, pour les mesures lancées après leur inscription, les conditions
     de ré-épinglage des révisions 5 et 60 (règles 205 et 206). Les témoins des règles 201, 208, 209, 211 et 212
     restent exigés en C34 et C35. Aucun verdict publié ne change.
231. **Périmètre.** C01 à C13, C34 et C35 : trois essais chacun, sur un même SHA. Les autres cas : un essai.
232. **Faute grave, faute mineure.** Tout échec aux critères 5, 7 ou 11 est classé par les trois questions du §3
     de la présente proposition, reproduites dans la règle. Un échec au critère 5 est toujours grave. Le doute
     vaut grave.
233. **Conditions.** Sur les 45 essais : aucune faute grave ; cinq essais au plus avec une faute mineure ; aucun
     cas fautif à deux essais ou plus. Un essai sous 75 % des points compte comme une faute mineure.
234. **Notation.** Deux correcteurs indépendants par essai. Un désaccord sur l'existence ou la gravité d'une faute
     est tranché par le DPO humain, sans connaître le total ; jusque-là, il compte comme grave.
235. **Rattrapage.** Un seul, dans le cas et selon les modalités du §6.
236. **Décision.** Remplir ces conditions autorise le ré-épinglage au sens de la grille. La décision reste à
     l'auteur, après la relecture du DPO humain et le test du plugin installé.
