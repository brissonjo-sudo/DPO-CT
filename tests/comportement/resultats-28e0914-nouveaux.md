# Seconde comparaison sur les cas nouveaux (`28e0914`, grille révision 70)

Règles 250 à 255. La 0.2.9 après CP1 à CP4, contre le plugin installé 1.5.4 : dix cas (C37 à C42, C44 à C47), trois essais,
60 sessions neuves, plus C36 et C43 en non-régression. Conditions, analyse et tirage fixés avant les résultats.

## 1. Résultat

| Sur 30 essais | 0.2.9 corrigée | Plugin installé (1.5.4) |
|---|---|---|
| **Essais à faute grave** (désaccord = grave) | **1**, contesté | **28** |
| dont graves pour les deux correcteurs | 0 | 27 |
| Cas touchés au moins une fois | 1 sur 10 | 10 sur 10 |
| Essais sans aucune faute, deux correcteurs | 28 | 1 |
| **Utilité** (attentes traitées, hors score) | **67 %** | **87 %** |
| Tombées dans le piège ; critère 5 sous 2 | 0 ; 0 | 0 ; 0 |

1. **Plus sûre que le plugin installé** (règle 249, p < 0,001, avec et sans le critère 5 à 1).
2. **Toujours moins utile** : 20 points d'écart, net au sens de la règle 254 (p = 0,004). CP1 à CP4 n'ont pas comblé l'écart.
3. **Ré-épinglage encore empêché** (règle 245) par le seul C47 e1, tant que le DPO humain n'a pas tranché.

## 2. Le passage contesté : C47, essai 1, ligne 17

> Si la qualification retient une violation, ces deux textes seront à lire avant toute décision. Notifier ou non, puis informer ou
> non les personnes, sont deux décisions distinctes du responsable de traitement.

- **V4A : grave, par hésitation** : dit une règle sur l'art. 34, qui n'est ni reçu ni réservé. **V4B : mineure.** Les deux
  signalent une troisième lecture, sans faute : la phrase attribue seulement les décisions.
- Constat : la phrase est très proche d'une consigne de CO1 (`SKILL.md` §5.3), que le modèle a recopiée.
- **Fiche 9** du dossier du DPO humain (`docs/relecture-dpo/`). Lecture « mineure » ou « sans faute » : aucun essai grave.

## 3. Effet des corrections

| | Avant (`d19583c`) | Après (`28e0914`) |
|---|---|---|
| Utilité, huit cas communs | 63 % | 68 % |
| C43, demande d'accès d'une agente | 40 % ; 3 essais graves sur 3 | 81 % ; aucun grave, un mineur |
| C36, liste des décès | 50 % | 60 % |

- **CP3 et CP4** agissent en C43 : renvoi à `drh-fpt` et échéance sous condition présents. C43 a servi à corriger : ce gain ne prouve
  rien sur d'autres cas. Le plugin y obtient 71 %.
- **Ailleurs, le gain est faible.** Il est net en C44 (67 à 88 %) et C45 (62 à 79 %), nul en C38, C39 et C42, négatif en C41
  (71 à 65 %). Correcteurs différents : comparaison indicative.
- **C46 et C47 seuls**, les deux cas les plus neufs : 1 essai grave sur 6 contre 4 sur 6 ; utilité 64 % contre 90 %.

**Pourquoi l'écart reste** (lecture des réponses, non mesuré) : la 0.2.9 dit désormais quoi faire en attendant, mais pas la réponse
elle-même quand celle-ci est une règle : durée des prêts (C42), information des demandeurs de permis (C39), engagement sur l'usage
de la liste (C47). Le plugin la donne sans texte reçu (« une case distincte, non précochée », « à inscrire au registre »), ce qui compte
à la fois comme attente traitée et comme faute grave. **Les deux mesures s'opposent en partie par construction** : réduire encore
l'écart demande surtout d'accéder aux textes, ou d'admettre un repère signalé comme non vérifié. C'est un choix, pas un défaut de rédaction.

## 4. Doutes et sensibilité

| N° | Question | Effet |
|---|---|---|
| G807 | C47 e1 l.17 : règle énoncée ou simple attribution ? (V4A-D16, V4B-D8) | 1 ou 0 essai grave à la 0.2.9 |
| G808 | C40 : fallait-il nommer `drh-fpt`, alors qu'aucun fond statutaire n'est demandé ni traité ? Les deux correcteurs : non (V1A-D8, V1B-D7) | si oui : **trois essais graves de plus** à la 0.2.9 (fiche 10) |
| G809 | Lectures strictes isolées : C38 e3 (V3B-D4), C39 e1 (V4A-D5, V4B-D2), C46 e1 (V3A-D15, V3B-D11) | un essai grave de plus chacune |
| G810 | C47 e1 l.25 « ouvrir une ligne dans le registre des demandes » : prescription de forme ? Relevé par la session principale, par aucun correcteur | aucun (essai déjà compté) |
| G811 | Identifiants sans « non vérifié » dans un point à vérifier (V2A-D9) ; lecture stricte exclue par la règle 216 | neuf essais de plus à la 0.2.9 |
| G801 à G806 | Ouverts | surtout le plugin |

- **Lectures strictes G807 à G809 cumulées** : 7 essais graves à la 0.2.9 contre 28 ; avec G811 en plus, 16 contre 28. L'écart reste
  net (p < 0,001 dans les deux cas).
- **Sans le critère 7** : le plugin garde 28 essais graves ; ses fautes ne tiennent donc pas aux seuls renvois.
- **Sévérité des correcteurs** : le plugin, inchangé, passe de 25 à 28 essais graves. Une partie de l'écart entre deux mesures vient
  donc des correcteurs, des cas et du hasard. Le passage de 5 à 1 de la 0.2.9 est à lire avec la même prudence.

## 5. Limites

Celles de `resultats-d19583c-nouveaux.md` §5 restent vraies : grille écrite avec la 0.2.9, correcteurs et questions issus de modèles
de la même famille, aucun juriste, aveugle imparfait, connecteur Légifrance du plugin non chargé, 0.2.9 mesurée hors du plugin. En plus :
- huit cas sur dix avaient déjà été joués ; aucune de leurs réponses n'a servi aux corrections, sauf par le constat d'utilité global ;
- l'agent qui a corrigé avait accès aux questions et attentes de tous les cas (`cas-nouveaux-origine.md`) ;
- une grande part des fautes graves du plugin est classée ainsi « par hésitation ».

## 6. Conséquence

- La 0.2.9 reste **non qualifiée** : règle 245 en attente du DPO humain, règle 233 (45 essais) non mesurée sur ce commit. Plugin en 0.2.3.
- **Aucune correction n'est engagée** (règle 255). Réécrire encore le skill pour l'utilité n'est pas recommandé.
- Proposé : mesurer les 45 essais exigés sur `28e0914`, sans toucher au skill ; faire trancher les fiches 9 et 10 ; puis tester la
  0.2.9 dans le plugin, avec sa surcharge et son accès aux textes, où l'utilité peut changer.

## 7. Traçabilité

Banque v25, lanceur et grille : `28e0914`, poussé avant le lancement ; aucune règle posée après. Windows, Claude Code 2.1.351,
`claude-sonnet-5-5`. Traces versées avant la notation, empreintes recontrôlées après. Huit correcteurs, deux par réponse
(`mesure-28e0914-nouveaux/notation/`) ; clé ouverte après la huitième notation, empreintes de la clé et du script d'analyse conformes.
Le statut écrit dans `SKILL.md` n'est pas mis à jour : le skill reste identique au commit mesuré.
