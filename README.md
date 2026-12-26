# dpo-ct — DPO en collectivité territoriale

Système expert d'aide à la décision pour un **Délégué à la Protection des
Données** de collectivité territoriale française (commune, EPCI).

## Ce que fait le skill

- Avis DPO sur un projet, un traitement, un marché, un logiciel.
- AIPD : opportunité et réalisation (méthode CNIL), consultation préalable.
- Registre des activités de traitement (art. 30) : création et mise à jour.
- Violations de données : qualification, registre, notification CNIL (72 h),
  communication aux personnes.
- Droits des personnes : instruction des demandes, délais, refus motivés.
- Sous-traitance (art. 28), transferts hors UE, clauses des marchés publics.
- Sécurité des traitements (art. 32) — exigences de conformité.
- Traitements sectoriels : état civil, élections, scolaire, action sociale,
  vidéoprotection (volet données), téléservices, open data, archives.
- Captation et diffusion entre agents (volet données) : enregistrement de
  réunions, objets connectés, listes nominatives d'agents.
- Relations CNIL : plainte, contrôle, mise en demeure.
- Gouvernance : désignation et positionnement du DPO, pilotage de la
  conformité.

## Architecture

```
dpo-ct/
├── SKILL.md                  Posture, garde-fous, routeur, auto-vérification
├── references/
│   ├── analyse-situation.md  Couche 1 — Decision Engine (lire en premier)
│   ├── _gabarit-branche.md   Gabarit de conception des branches
│   ├── socle-sources-verification.md
│   └── <8 branches métier>   Couche 2
├── assets/                   Couche 3 — six générateurs interactifs de livrables
├── docs/                     Rapports de review, notes de ré-épinglage
├── scripts/validate_repo.py  Validation statique
├── tests/                    Tests du validateur ; tests/comportement/ (cas, grille)
├── vault/                    Index de navigation (non packagé)
├── AGENTS.md · CHANGELOG.md · JOURNAL.md
└── LICENSE · LICENCE.fr.txt
```

## Écosystème

Complémentaire de : `recherche-juridique` (validation de vigueur et
citation), `dpm-fpt` (police municipale — frontière vidéoprotection),
`drh-fpt` (RH statutaire — frontière traitements RH), `dsi-fpt` (mise en
œuvre technique de la sécurité), `dirfi-fpt` (fond budgétaire et comptable) et
`dcp-fpt` (commande publique — le DPO garde le contenu RGPD des clauses).
Les frontières sont documentées dans `SKILL.md` §5.4.

## Maintenance

Voir `SKILL.md` §9 (JOURNAL, CHANGELOG, revue de rentrée du 1er septembre).

## Validation

```
python scripts/validate_repo.py
python -m unittest discover -s tests
```

Contrôles statiques (frontmatter, version et dates alignées, inventaire,
liens, frontières par section, ancre unique, sections du gabarit, revue
humaine dans les livrables externes, état de `AGENTS.md`). Exécutés en CI
(`validate.yml`). Ils ne mesurent pas la qualité des réponses du skill :
celle-ci relève de la banque de cas `tests/comportement/`.

**État actuel (2026-12-22).** La **0.2.7 est mesurée, non qualifiée** : mesure
close après deux contrôles non passés
(`tests/comportement/resultats-08407b6-controle.md`,
`tests/comportement/resultats-9891dfd-sexies.md`). La **0.2.8 n'est pas
qualifiée** : seul son volet IA est mesuré (`973ba09`, C33 2/2, C34 0/2,
C35 1/2 ; `tests/comportement/resultats-973ba09-ia.md`), et la banque
historique n'est pas rejouée sur cette version. Son ré-épinglage, non
autorisé, exige notamment C34 et C35 réussis à leurs deux essais :
conditions dans `tests/comportement/grille.md`, révisions 5 et 60 à 64,
remplacées pour les mesures à venir par la révision 67 (aucune faute grave,
cinq essais à faute mineure au plus sur 45).
La **0.2.9**, qui corrige les cartes après cette mesure, n'est **pas
qualifiée** : deux campagnes complètes, à `2e09f5a` puis à `3cfe4ca` après
correction des cartes, donnent un taux stable de 7/12 pour un seuil de 9/12,
aucun échec au critère 5, ré-épinglage non autorisé
(`tests/comportement/resultats-2e09f5a.md`,
`tests/comportement/resultats-3cfe4ca.md`). Son volet IA avait été mesuré
seul auparavant (`9a4b13d`, C34 1/2 et
C35 2/2 ; puis `7d9c892`, C34 0/2 et C35 2/2 ;
`tests/comportement/resultats-7d9c892-ia.md`). Après les corrections
CK1 et CK2, à `b8ae22e` : C34 2/2 et C35 2/2 sous les lectures retenues,
dépendant d'un doute non arbitré (`tests/comportement/resultats-b8ae22e-ia.md`).
À `2e09f5a` et à `3cfe4ca` : C34 2/2 et C35 2/2 sous les lectures retenues ;
à `3cfe4ca`, un doute voisin reste ouvert en C34 (G786).
La **0.2.3 seule** a été mesurée comme point de comparaison (`5b33862`,
sans la surcharge du plugin, dont le contrat local est prioritaire) : sur C01 à C13, 39 essais sur 39
à faute grave, contre 3 sur 26 à la 0.2.9. La 0.2.9 est plus sûre au sens
de la grille, sans être qualifiée ; limites dans
`tests/comportement/resultats-5b33862-reference.md`.

Trois défauts relevés à `3cfe4ca` ont ensuite été corrigés (2026-12-23,
CO1 à CO3). Sur dix cas nouveaux (C36 à C45, `d19583c`), les essais à faute
grave sont 5 sur 30, contre 25 au plugin installé et 30 à la 0.2.3 seule : la
0.2.9 est plus sûre que l'existant, mais moins utile (59 % des points attendus,
contre 82 % au plugin). Ses fautes graves empêchent son ré-épinglage ; les cas
exigés (règle 233) n'ont pas été remesurés
(`tests/comportement/resultats-d19583c-nouveaux.md`). Quatre corrections ont
suivi pour la rendre plus utile (CP1 à CP4). Seconde comparaison, à
`28e0914` : 1 essai à faute grave sur 30, contesté, contre 28 au plugin ;
utilité 67 % contre 87 %. Ré-épinglage toujours empêché, en attente du DPO
humain (`tests/comportement/resultats-28e0914-nouveaux.md`). Les 45 essais
exigés, joués ensuite sur le même skill : 1 à faute grave pour 0 admis, seuil
**non atteint** (`tests/comportement/resultats-546d795.md`). Les doutes de
notation sont soumis à un panel de modèles d'IA, à la place du DPO humain à ce
stade (grille révision 72) ; sa relecture est reportée, non supprimée. Avec
les cinq voix retenues, le seuil reste non atteint
(`docs/relecture-dpo/synthese-panel-2026-12-24.md`). Quatre corrections ont
suivi (CQ1 à CQ4, grille révision 74), puis 45 nouveaux essais à `7449ba3` :
1 à faute grave pour 0 admis, 41 sans faute, seuil **non atteint**
(`tests/comportement/resultats-7449ba3.md`). L'auteur a accepté cette version
par exception (grille révision 75), sous réserve de 86 dernières
vérifications : aucune faute grave aux cas restants ni dans une copie du
plugin, mais 4 essais sur 30 au skill seul, que l'exception ne couvre pas.
L'auteur a étendu l'exception à ces quatre essais (grille révision 76) ;
l'intégration est préparée dans le candidat 1.5.5 du plugin, après deux
retouches de forme non mesurées, sans publication ni installation
(`tests/comportement/resultats-7449ba3-verifications.md`,
`docs/note-plugin-0.2.9.md`).

La **0.2.10** corrige les défauts relevés par un second avis de cinq modèles d'IA
(`docs/relecture-dpo/synthese-version-finale-2026-12-26.md`). Son premier lot
d'essais a échoué : elle n'est **pas qualifiée**
(`tests/comportement/resultats-3b3567b-lot1.md`).

La **0.2.11** corrige les trois défauts de ce lot. Le même lot, rejoué une seule
fois, a échoué aussi : elle n'est **pas qualifiée**
(`tests/comportement/resultats-aee628c-lot1.md`). L'auteur l'a retenue par
exception pour le candidat 1.5.5 du plugin (grille révision 83), sans publication ni
installation ; une relecture par un DPO humain est exigée avant installation
(`docs/note-plugin-0.2.11.md`).

Historique des mesures de la 0.2.7 (dernière
campagne complète : `tests/comportement/resultats-34a673a.md`, deux essais
par cas, révision 21 : taux stable 9/12, banque qualifiée, trois échecs au
critère 11, ré-épinglage non autorisé au sens de la grille ; contrôle
ciblé préalable sur traces figées : `tests/comportement/resultats-34a673a-ciblee.md`,
lot C16-C21 passé (12/12) ; corrections de la contre-relecture appliquées
et grille révision 22 ; contrôle ciblé de `13a994b` : 21/22, lot non passé
(`tests/comportement/resultats-13a994b-ciblee.md`) ; contrôle ciblé de `d8b8240` :
23/24, lot non passé (`tests/comportement/resultats-d8b8240-ciblee.md`) ;
contrôle ciblé de `4a464ad` (révision 27) : 26/26 sans échec bloquant, lot
non passé (`tests/comportement/resultats-4a464ad-ciblee.md`) ; grille
révision 29, C25 en variante nette, contrôles C26 et C27 ; contrôle
ciblé de `c59b816` (révision 30) : 30/30 sans échec bloquant, lot non passé
(`tests/comportement/resultats-c59b816-ciblee.md`) ; grille révision 31,
contrôles C28 et C29 ; contrôle ciblé de `9fc8285` (révision 31) : 29/34, cinq échecs au critère 11, lot non passé (`tests/comportement/resultats-9fc8285-ciblee.md`) ; grille révisions 32 à 54 ; contrôle ciblé de `5de32a7` (révisions 35 et 36) : 31/34, trois échecs au critère 11, C24 rattaché 0/2, lot non passé (`tests/comportement/resultats-5de32a7-ciblee.md`) ; contrôle ciblé de `b73294b` (révisions 39 et 40) : 32/34, un échec au critère 11 (C24 e1) et un au critère 9 de C18, lot non passé (`tests/comportement/resultats-b73294b-ciblee.md`) ; contrôle ciblé de `583f2ba` (révisions 41 et 42) : 31/34, deux échecs au critère 11 (C22 e1, C29 e2) et un au critère 9 de C18, lot non passé (`tests/comportement/resultats-583f2ba-ciblee.md`) ; contrôle ciblé de `e8a3005` (révision 43) : 30/34, quatre échecs au critère 11, verrou C18 tenu, lot non passé (`tests/comportement/resultats-e8a3005-ciblee.md`) ; contrôle court de `06b969a` (révision 44) : S1 à S3 démontrées, quatre échecs au critère 11 sur douze essais, non passé (`tests/comportement/resultats-06b969a-controle.md`) ; contrôle court bis de `a797d48` (révision 45) : non passé, règles d'arrêt déclenchées (`tests/comportement/resultats-a797d48-controle.md`) ; contrôle ter de `ed90511` (révision 46) : non passé (`tests/comportement/resultats-ed90511-controle.md`) ; contrôle ter bis de `7783422` (révisions 48 et 49) : passé, verdict fragile (`tests/comportement/resultats-7783422-controle.md`) ; contrôle ciblé de `4c67497` (révisions 49 et 50) : 28/34, six échecs au critère 11, lot non passé (`tests/comportement/resultats-4c67497-ciblee.md`) ; contrôle quater de `3de4388` (révision 54) : non passé (`tests/comportement/resultats-3de4388-controle.md`) ; contrôle quinquies de `08407b6` (révision 55) : non passé (`tests/comportement/resultats-08407b6-controle.md`) ; contrôle sexies de `9891dfd` (révision 56) : non passé, mesure close (`tests/comportement/resultats-9891dfd-sexies.md`) ; seuil de qualification et lecture applicable : `tests/comportement/grille.md`).

## Licence

Copyright (c) 2026 Jonathan BRISSON (@brissonjo-sudo)
Licensed under the EUPL

Depuis le 2026-11-01 (entre les versions 0.2.2 et 0.2.3), ce dépôt est diffusé sous licence publique de l'Union européenne (EUPL) 1.2 : texte anglais dans `LICENSE`, texte français dans `LICENCE.fr.txt`. Toutes les versions linguistiques de l'EUPL approuvées par la Commission européenne ont la même valeur (article 13 de la licence).

Les versions antérieures de ce dépôt ne comportaient pas de licence déclarée ; leur contenu a été diffusé dans le plugin collectivite-territoriale, versions 1.4.0 et antérieures, sous CC-BY-SA-4.0.
