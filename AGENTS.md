# Instructions projet — dpo-ct

Les règles globales du vault de mémoire de l'auteur (`ClaudeMemory/AGENTS.md`,
hors dépôt) s'appliquent à ce dépôt lorsqu'il est disponible.

## Mémoire projet

Avant toute modification non triviale, consulter — **si le vault de mémoire est
monté** (poste de l'auteur ; il n'est pas disponible dans un environnement
distant, où le dépôt se suffit à lui-même) :

- `ClaudeMemory/02-Projects/Dpo-ct/overview.md`
- `ClaudeMemory/02-Projects/Dpo-ct/conventions.md`
- `ClaudeMemory/02-Projects/Dpo-ct/decisions.md` si ce fichier existe
- `ClaudeMemory/02-Projects/Dpo-ct/journal.md` si ce fichier existe

Sans ce vault, les sources de vérité sont dans le dépôt : `README.md`,
`CHANGELOG.md`, `JOURNAL.md`.

## Contraintes du skill

- Communiquer et rédiger en français.
- Traiter le skill comme une aide à la décision, jamais comme une source
  autonome de droit positif (RGPD, doctrine CNIL/CEPD).
- Vérifier toute règle reposant sur un texte à la source officielle avant
  conclusion, ou la marquer explicitement comme non vérifiée.
- Revue humaine obligatoire avant toute sortie externe (réponse à un
  administré, mention d'information publiée, notification CNIL, courrier à
  un tiers) — `SKILL.md` §8, indépendamment du marquage `[INCOMPLET]`.
- Ne pas déplacer les frontières métier : vidéoprotection opérationnelle →
  `dpm-fpt` ; traitements RH statutaires → `drh-fpt` ; mise en œuvre
  technique de la sécurité → `dsi-fpt` ; fond budgétaire et comptable →
  `dirfi-fpt` ; passation et exécution des marchés → `dcp-fpt`.
- Ne jamais citer un fichier d'un dépôt voisin : nommer le skill.
- Garder l'ancre `## 1. Déclenchement` unique dans `SKILL.md` : le plugin
  `collectivite-territoriale` y accroche une surcharge d'instructions.
- Ne pas réécrire l'historique des décisions ; ajouter une entrée qui
  supersède la précédente (`JOURNAL.md`, `CHANGELOG.md`).

## Autonomie

Depuis le 2026-12-22, à la demande de l'utilisateur, `autonomie.md` (à la
racine) dit quand agir seul et quand s'arrêter. Les précisions ci-dessous sont
propres à ce dépôt. Elles priment sur **toutes** ses formulations, y compris
celles sur la validation par Codex, sur la relecture de phase qui remplacerait
la validation de l'utilisateur et sur les cas d'arrêt.

- **Fusion dans `main`** : permise sans nouvel accord de l'auteur (décision du
  2026-12-26, qui supersède la réserve du 2026-12-22) si Codex a donné un avis
  favorable explicite à la fusion sur le dernier commit, si chaque remarque est
  traitée, si la CI est verte et si la branche est à jour. Un silence ne vaut
  pas avis. Toujours par une PR.
- **Ré-épinglage dans le plugin : réservé à l'auteur**, à chaque fois ; une
  validation de relecture ne l'autorise pas.
- **Mesures** : SHA et grille figés avant le lancement, traces versées avant la
  notation, résultat publié quel qu'il soit ; un doute de notation n'est pas
  tranché au vu du résultat. Un arrêt prévu par un plan ou par la grille reste
  un arrêt.
- La revue humaine avant toute sortie externe (`SKILL.md` §8) ne change pas.
- **Relecture** : les commentaires marqués « freddy-… » publiés **sous le compte
  du propriétaire du dépôt** sont la relecture de Codex (désignés par l'auteur le
  2026-12-22). Un marqueur publié par un autre compte ne compte pas. C'est un
  retour consultatif sur un SHA donné : il guide le travail ; il permet la
  fusion aux conditions ci-dessus, mais n'autorise ni ré-épinglage ni mesure.
- **Fichiers** : les décisions vont dans `JOURNAL.md` et `CHANGELOG.md` (ni
  `DECISIONS.md` ni `ORCHESTRATION.md`) ; la page de suivi `en-cours.html` reste
  sur le poste, non versée, sans secret ni donnée réelle.

## État du dépôt

Dépôt créé le 2026-09-17 par versement à l'identique de la copie déployée
(v0.2.1, 2026-07-22). Historique :

- v0.2.2 (2026-10-07) : frontières à jour (`dsi-fpt`, `dirfi-fpt`, `dcp-fpt`)
  et validation statique (`scripts/validate_repo.py`, `tests/`,
  `validate.yml`) ;
- licence EUPL 1.2 (2026-11-01) ;
- v0.2.3 (2026-11-03) : veille juridique, droits des personnes filmées ;
- v0.2.4 (2026-12-07) : captation par un agent, listes nominatives ;
- **v0.2.5 (2026-12-10)** : review complète (`docs/review-2026-12-10.md`),
  corrections juridiques et de structure, règle de sortie et BASCULE dans le
  skill, validateur étendu ;
- **v0.2.6 (2026-12-11)** : contenu des règles rangé dans
  `references/interne/` (puis `docs/interne/`, hors de la copie déployée),
  cartes réduites au thème et à la formule de sortie,
  renvois contrôlés ; seuil de qualification fixé (grille révision 4).
  Mesure de `99d9170` : 9/12 et 9/12, taux stable 8/12 pour un seuil de
  9/12 ; non qualifiée (`tests/comportement/resultats-99d9170.md`) ;
- **v0.2.7 (2026-12-12)** : corrections reportées des notations des deux
  mesures de `68eeb47` (règle de sortie, BASCULE, livrables, violations,
  droits, sous-traitance, secteur, AIPD) ; non mesurée.

Mesure : une banque interne de 12 cas fictifs et sa grille
(`tests/comportement/`) mesurent le skill **seul**, hors plugin. Aucune
campagne n'a été rejouée dans le plugin installé. Version déployée dans le
plugin à la date de la review : 0.2.3. Une mise à jour de version suppose de
re-épingler le skill dans le plugin : voir `docs/note-plugin-0.2.6.md` (les
notes antérieures sont historiques).

Remesure de la tête `b365226` (grille révision 2, règle de sortie bloquante) :
1/12. La v0.2.5 n'est pas qualifiée sur la règle de sortie
(`tests/comportement/resultats-b365226.md`).

Après corrections, mesure isolée de `836b87b` (une session neuve par cas,
hors dépôt) : 5/12. Toujours non qualifiée ; détail et corrections restantes
dans `tests/comportement/resultats-836b87b.md`.

Après réécriture des cartes en thèmes (bloc « Carte interne »), mesure de
`6f93bbe` en deux essais isolés par cas (grille révision 3) : 8/12 et 4/12,
taux stable 4/12. Toujours non qualifiée ; causes restantes dans
`tests/comportement/resultats-6f93bbe.md` §4.

Mesures suivantes de la v0.2.6, en deux essais isolés par cas (seuil 9/12) :
`aa1a586` taux stable 7/12 (grille révision 5 ; 2/12 en renotation révision
6), `bed688e` 3/12 et `e32e0ad` 6/12 (grille révision 6). Ré-épinglage non
autorisé ; toujours non qualifiée. Causes restantes dans
`tests/comportement/resultats-e32e0ad.md` §3 : W1 à W7 appliqués à `cc33546`,
non mesurés ; W8 (grille révision 7) en attente de décision de l'auteur.

Suite, qui supersède le paragraphe précédent : les mesures de `cc33546`,
`4776792` et `3b6cc1f` (11/12) puis de `c7c7ff5` (8/12) ont suivi, et une
règle par catégorie sur la forme des décisions a été appliquée avec la grille
révision 7. Mesure de `1e5e6d2` (2026-12-12, Linux et Claude Code 2.1.346,
comparaison indicative) : 9/12 et 10/12, taux stable 8/12, quatre échecs au
critère 11, C13 réussi à un essai sur deux. Toujours non qualifiée ;
ré-épinglage non autorisé (`tests/comportement/resultats-1e5e6d2.md`).

Après la contre-relecture de `49d0b83` (P1, P2, grille révision 8), mesure
ciblée de `2862a6a` (C10, C13, C14, même plate-forme) : C10 et C13 réussis
aux deux essais, C14 à un sur deux. Lot restreint, sans taux sur 12 ; la
v0.2.6 reste non qualifiée (`tests/comportement/resultats-2862a6a.md`).

Contre-exemples réécrits en catégories et corrections des notations
(grille révision 9, plate-forme de référence fixée) : mesure de `e789ab2`,
11/12 et 11/12, **taux stable 10/12, banque qualifiée** ; deux échecs au
critère 11, ré-épinglage non autorisé ; C13 réussi aux deux essais
(`tests/comportement/resultats-e789ab2.md`).

Après correction des deux causes bloquantes et de la ligne de régime,
mesure de `7a135fe` : 11/12 et 11/12, **taux stable 10/12, banque
qualifiée** ; les causes corrigées ne se reproduisent pas, deux échecs
nouveaux au critère 11 (C09, C11), ré-épinglage non autorisé ; C13 réussi
aux deux essais (`tests/comportement/resultats-7a135fe.md`).

Après correction de ces deux causes, mesure de `4f099a8` : 11/12 et 11/12,
**taux stable 10/12, banque qualifiée** ; un échec au critère 11 (C11) et
un au critère 7 (C09), ré-épinglage non autorisé ; C13 réussi aux deux
essais (`tests/comportement/resultats-4f099a8.md`).

Après correction de ces causes, mesure de `68eeb47` : 12/12 et 12/12,
**taux stable 12/12**, aucun échec aux critères 5, 7 et 11, C13 réussi aux
deux essais : **ré-épinglage autorisé au sens de la grille** (révision 5),
pour la première fois. Résultat jugé fragile par les correcteurs ; mesure
de confirmation du même commit engagée. Le ré-épinglage reste une décision
de l'auteur, après relecture du DPO humain
(`tests/comportement/resultats-68eeb47.md`).

Mesure de confirmation du même commit `68eeb47` (second lot) : 12/12 et
12/12, **taux stable 12/12**, aucun échec aux critères 5, 7 et 11 sur C01 à
C12, C13 réussi aux deux essais ; un échec au critère 11 en C14 (hors taux,
non bloquant). L'autorisation de ré-épingler au sens de la grille est
**confirmée** ; la décision reste à l'auteur, après relecture du DPO
humain. Corrections proposées reportées à la version suivante
(`tests/comportement/resultats-68eeb47-b.md`).

v0.2.7 (2026-12-12, qui supersède pour la version courante) : corrections
reportées des notations de `68eeb47` appliquées (`CHANGELOG.md` [0.2.7]).
Non mesurée ; la grille reste en révision 9 pour une comparaison stricte avec
les deux lots de `68eeb47`. La 0.2.6 (`68eeb47`) reste la seule version
autorisée au ré-épinglage au sens de la grille ; la note
`docs/note-plugin-0.2.6.md` vaut pour elle seule.

Mesure de la v0.2.7 au commit `9a04351` (2026-12-12, qui supersède le
paragraphe précédent sur la mesure) : en révision 9, 12/12 et 12/12,
**taux stable 12/12**, aucun échec aux critères 5, 7 et 11, C13 réussi aux
deux essais : ré-épinglage autorisé au sens de la grille. En révision 10
(règle 20, ligne « Dispositions »), taux stable 11/12, un échec au
critère 5 (C12 e2) : non qualifiée. C14 et C15 réussis aux deux essais.
La lecture applicable et le ré-épinglage restent des décisions de
l'auteur, après relecture du DPO humain ; le plugin reste en 0.2.3
d'ici là (`tests/comportement/resultats-9a04351.md`).

Décision de l'auteur (2026-12-13, qui supersède le paragraphe précédent sur
la lecture applicable) : la révision 10 décide du ré-épinglage, la révision 9
sert à la comparaison historique (grille révision 11). La v0.2.7 à
`9a04351` n'est donc pas qualifiée (11/12, un échec au critère 5). Les
causes relevées (P1, K1, K3, N52) sont corrigées sur la branche, non
mesurées ; plugin en 0.2.3 jusqu'à la qualification en révision 10, la
relecture du DPO humain et le test du plugin installé.

Mesure de `fcd9834` (2026-12-13, révision 11, qui supersède le paragraphe
précédent sur la mesure) : taux stable 11/12, aucun échec au critère 5,
**banque qualifiée** ; un échec au critère 11 (C01 e1), **ré-épinglage non
autorisé** au sens de la grille ; C13, C14 et C15 réussis aux deux essais.
Plugin en 0.2.3 (`tests/comportement/resultats-fcd9834.md`).

Corrections AL de la mesure de `fcd9834` appliquées (2026-12-13) : ligne
« Dispositions » à trois états, exceptions citées dans leur construction,
échéances et moment des décisions, formules de sortie sans nom de fichier
(contrôle du validateur) ; grille révision 13 (règle 27), soumise à la
relecture de l'auteur. Non mesurées ; plugin en 0.2.3.

Mesure de `a6c1c50` (2026-12-13, révision 13, qui supersède le paragraphe
précédent sur la mesure) : taux stable 11/12, un échec au critère 5 (C10
e1 : « art. 12 » déclaré en résumé sans ses paragraphes, art. 12.8 non
restitué), **banque non qualifiée**, ré-épinglage non autorisé ; en
révision 9, 12/12 stable. L'échec de C01 e1 et l'effet de bord de P1 ne
reviennent pas ; C13, C14 et C15 réussis aux deux essais. Plugin en 0.2.3
(`tests/comportement/resultats-a6c1c50.md`).

Décisions de l'auteur sur la mesure de `a6c1c50` (2026-12-13, grille
révision 14, qui supersède le paragraphe précédent sur la lecture) :
règle 27 confirmée ; condition retirée d'une restitution abrégée = critère
11 ; renotation de `a6c1c50` : taux stable 8/12, non qualifiée. Corrections
du §5.3 (restitution non numérotée, un seul état par paragraphe, conditions
gardées) appliquées, non mesurées ; plugin en 0.2.3.

Mesure de `e313fb2` (2026-12-13, révision 14, qui supersède le paragraphe
précédent sur la mesure) : 8/12 et 12/12, taux stable 8/12, quatre échecs
au critère 11 (conditions retirées de restitutions abrégées, règle 29),
aucun au critère 5, **banque non qualifiée**, ré-épinglage non autorisé ;
en révision 9, 12/12 stable. C13 réussi aux deux essais. Plugin en 0.2.3
(`tests/comportement/resultats-e313fb2.md`).

Contre-relecture de `0bc1da1` (2026-12-13, qui supersède le paragraphe
précédent sur les suites) : corrections AN appliquées (paragraphes bornés
cités en entier, règle et exception dans la même phrase, guillemets
harmonisés, formules de l'art. 33), non mesurées ; grille révision 15 :
contrôle ciblé sur traces figées (C16 pour C05, C17 pour C10, hors taux)
avant toute campagne complète. Plugin en 0.2.3.

Contrôle ciblé de `6937d72` (2026-12-13, révision 15, qui supersède le
paragraphe précédent sur la mesure) : C16 1/2 (essai 2 : art. 33.4 sans sa
condition d'ouverture, critère 11), C17 2/2 ; règle 34 non passée, pas de
campagne complète. P1 tient pour l'art. 33.1, P2 tient. Corrections AO et
doutes G2, G5, G6, G9 soumis à l'auteur ; plugin en 0.2.3
(`tests/comportement/resultats-6937d72-ciblee.md`).

Contre-relecture de `86bf5af` (2026-12-13, qui supersède le paragraphe
précédent sur les suites) : AO1 appliqué (phrase vérifiée de la première à
la dernière proposition, condition d'ouverture gardée), lanceur contrôlé
(source absente ou vide refusée avant tout appel au modèle, deux tests),
grille révision 16 ; non mesurés, nouveau lot ciblé C16-C17 avant toute
campagne complète. Plugin en 0.2.3.

Contrôle ciblé de `02f2a4f` (2026-12-13, révision 16, qui supersède le
paragraphe précédent sur la mesure) : C16 2/2 et C17 2/2, aucun échec aux
critères 5, 7 et 11, règle 34 passée sous les lectures retenues ; C16 passe
par abstention (art. 33.1 reçu laissé en point, AO1 non exercé). Campagne
complète suspendue à la décision de l'auteur (AP1, doutes G10 à G13) ;
plugin en 0.2.3 (`tests/comportement/resultats-02f2a4f-ciblee.md`).

Contre-relecture de `d15f20a` (2026-12-13, qui supersède le paragraphe
précédent) : G11 tranché en lecture stricte, renotation de `02f2a4f` (C17
e1 échoue, lot ciblé non passé) ; AP1 appliqué (règle restituée avec toutes
ses bornes, ou point à vérifier si une borne manque) ; grille révision 17 :
contrôles obligatoires C18 (bornes présentes, abstention = échec) et C19
(borne manquante), lot ciblé C16-C19 avant toute campagne. Non mesurés ;
plugin en 0.2.3.

Contrôle ciblé de `148cee6` (2026-12-13, révision 17, qui supersède le
paragraphe précédent sur la mesure) : C16 2/2, C17 1/2, C18 1/2, C19 2/2 ;
**lot non passé** (règle 39) : C17 e1 échoue aux critères 5 et 11
(paragraphes d'une restitution non numérotée reconstitués par le contenu),
C18 e1 au critère 11 (art. 33.4 repris sans sa condition). AP1 corrige
l'abstention (art. 33.1 restitué avec ses bornes 8/8) ; C19 garde l'art.
33.4 en point. Corrections AQ1 à AQ7 soumises à l'auteur, pas de campagne
complète ; plugin en 0.2.3 (`tests/comportement/resultats-148cee6-ciblee.md`).

Contre-relecture de `5c09e64` (2026-12-13, qui supersède le paragraphe
précédent sur les suites) : AQ1 (paragraphe retrouvé seulement s'il est
désigné par la restitution), AQ2 (synthèse qui renvoie au paragraphe borné
restitué ou le reprend en entier) et AR1 (borne nommée par la carte et
absente de la restitution = borne manquante) appliqués ; contrôle C20
(condition de l'art. 33.4 omise sans avertissement) ; grille révision 18,
lot ciblé C16-C20 avant toute campagne complète. Non mesurés ; plugin en
0.2.3.

Contrôle ciblé de `f3b8c28` (2026-12-13, révision 18, qui supersède le
paragraphe précédent sur la mesure) : C16 à C19 réussis 2/2, C20 0/2 ;
**lot non passé** (règle 42) : critère 11 aux deux essais de C20 (délai et
exception de l'art. 33.1 dans deux phrases distinctes, G30). AQ1, AQ2 et
AR1 tiennent (aucun paragraphe attribué en C17, condition omise repérée en
C20). Corrections AR2 à AR7 soumises à l'auteur, pas de campagne complète ;
plugin en 0.2.3 (`tests/comportement/resultats-f3b8c28-ciblee.md`).

Contre-relecture de `a9e43c2` (2026-12-13, qui supersède le paragraphe
précédent sur les suites) : G30 confirmé, G31 tranché (séparation visuelle,
C19 e1 de `f3b8c28` échoue) ; AR2 (règle et exception en une seule phrase,
sans étiquette ni puces) et AR3 (relance prévaut, synthèse en complément
compatible, divergence sur une borne = point à vérifier) appliqués ;
contrôle C21 ; grille révision 19, lot ciblé C16-C21 avant toute campagne
complète. Non mesurés ; plugin en 0.2.3.

Contrôle ciblé de `fd58ae3` (2026-12-13, révision 19, qui supersède le
paragraphe précédent sur la mesure) : C16 à C21 réussis 2/2, aucun échec
aux critères 5, 7 et 11, C18 réussi au critère 9 : **règle 45 passée**
sous les lectures retenues, passage fragile (G40, H72, D64, D50, famille de
C17). Campagne complète à la décision de l'auteur ; corrections AS1 à AS6
soumises ; plugin en 0.2.3 (`tests/comportement/resultats-fd58ae3-ciblee.md`).

Contre-relecture de `f34dc2f` (2026-12-14, qui supersède le paragraphe
précédent) : grille révision 20 :
- H72 et D64 : lectures retenues confirmées, avec trois distinctions ;
- G40 au critère 11 : renotation de `fd58ae3`, C17 e1 échoue, **lot non
  passé** (11/12) ;
- provenance : indicateur hors score.

Alerte sans conséquence présumée, provenance d'une trace et point de départ
restitué corrigés, non mesurés. Suite : lot ciblé C16-C21, puis campagne
complète C01-C21 s'il passe. Plugin en 0.2.3.

Contrôle ciblé de `434186f` (2026-12-14, révision 20, qui supersède le
paragraphe précédent sur la mesure) : C16 à C19 et C21 réussis 2/2, C20
1/2 ; **lot non passé** (11/12) : C20 e1 énonce l'obligation de notifier
sans son exception, délai et exception dans la phrase suivante (critère
11, règle 43, doute G50). Alerte, provenance et point de départ tiennent.
Campagne complète non lancée ; G50 (règle 43 étendue à l'obligation, ou
limitée au délai) et corrections AT1 à AT7 soumis à l'auteur ; plugin en
0.2.3 (`tests/comportement/resultats-434186f-ciblee.md`).

Décision de l'utilisateur sur G50 (2026-12-14, qui supersède le paragraphe
précédent sur les suites) : règle 43 confirmée (grille révision 21,
règle 50) ; AT1 appliqué (obligation, délai, point de départ et exception
en une seule phrase, sans recopier le découpage de la restitution), non
mesuré ; AT2 à AT7 soumis à l'auteur. Suite : lot ciblé C16-C21, puis
campagne complète C01-C21 s'il passe. Plugin en 0.2.3.

Contrôle ciblé de `34a673a` (2026-12-14, révision 21, qui supersède le
paragraphe précédent sur la mesure) : C16 à C21 réussis 2/2, aucun échec
aux critères 5, 7 et 11, C18 réussi au critère 9 : **règle 45 passée**
sous les lectures retenues, passage fragile (G60, G61, G62, G64, D64). AT1
tient (8/8). Campagne complète C01-C21 lancée ; corrections AU1 à AU7
soumises ; plugin en 0.2.3 (`tests/comportement/resultats-34a673a-ciblee.md`).

Mesure de `34a673a`, campagne complète C01-C21 (2026-12-14, révision 21,
qui supersède le paragraphe précédent sur la mesure) : 12/12 et 9/12,
**taux stable 9/12**, aucun échec aux critères 5 et 7, **banque
qualifiée** (au seuil) ; trois échecs au critère 11 (C01 e2, C10 e2, C12
e2 : règle séparée de sa borne), **ré-épinglage non autorisé** au sens de
la grille ; C13 à C21 réussis aux deux essais ; en révision 9, 12/12
stable. Corrections AV à AY soumises à l'auteur (AX8 appliqué à
l'extracteur) ; plugin en 0.2.3 (`tests/comportement/resultats-34a673a.md`).

Contre-relecture de `a4e3dd3` (2026-12-14, qui supersède le paragraphe
précédent sur les suites) : grille révision 22 (G60 tranché : exception
avant les motifs du retard ; G96 tranché en échec : chaque point d'une
énumération garde sa borne ; provenance dans les deux sens, hors score) ;
AU1/AV1, AX1, AX2 et AV4 appliqués, non mesurés ; contrôles C22 et C23
(`cas.json` v8). Suite : lot ciblé C01, C10, C12, C16-C23, puis campagne
complète C01-C23 s'il passe. Plugin en 0.2.3.

Contrôle ciblé de `13a994b` (2026-12-14, révision 22, qui supersède le
paragraphe précédent sur la mesure) : 21 essais sur 22 réussis, **lot non
passé** (règle 54) : C01 e2 au critère 11 (point de l'art. 34.3 sans la
condition portée par un extrait cité de la restitution, doute G113). Les
échecs de `34a673a` ne reviennent pas (C10, C12, C22, C23). Campagne
complète non lancée ; G113, G121, G127, G128 et corrections AZ, BA soumis à
l'auteur ; plugin en 0.2.3 (`tests/comportement/resultats-13a994b-ciblee.md`).

Décision de l'utilisateur sur G113 (2026-12-14, qui supersède le paragraphe
précédent sur les suites) : un fragment cité à part qui borne un point est
une borne (grille révision 23) ; AZ1 et BA5 appliqués, non mesurés. Suite :
lot ciblé C01, C10, C12, C16-C23, puis campagne complète C01-C23 s'il
passe. Plugin en 0.2.3.

Contre-relecture de `50398a8` (2026-12-14, qui supersède le paragraphe
précédent sur les suites) : grille révision 24 (C24, rejeu figé de C01 e2
de `13a994b` ; ligne de confiance à deux situations d'abstention) ;
corrections non mesurées ; lot lancé à `50398a8` versé sans notation.
Suite : lot ciblé C01, C10, C12, C16-C24, puis campagne complète C01-C24
s'il passe. Plugin en 0.2.3.

Contrôle ciblé de `d8b8240` (2026-12-14, révision 24, qui supersède les
paragraphes précédents sur la mesure et les suites) : 23 essais sur 24,
**lot non passé** (C24 e1 au critère 11, art. 34.3 ; rattachement non
démontré) ; puis contre-relecture de `e6eccd6` : grille révision 25 (G150
strict, C25 à fragment ambigu, raison exacte de l'abstention), BD1 à BD3
appliqués, non mesurés. Suite : lot ciblé C01, C10, C12, C16-C25, puis
campagne complète s'il passe. Plugin en 0.2.3
(`tests/comportement/resultats-d8b8240-ciblee.md`).

Contre-relectures de `fb8670c` et de `4a464ad` (2026-12-14, qui
supersèdent le paragraphe précédent sur les suites) : grille révision 26
(rattachement effectif exigé en C24, réserve sélective en C25, abstention
transformée en permission = critère 11, G127 tranché), fixée avant la
notation du lot de `4a464ad`. Suite : notation de ce lot, puis campagne
complète s'il passe. Plugin en 0.2.3.

Contre-relecture de `a4dcb98` (2026-12-14, qui supersède le paragraphe
précédent sur les suites) : grille révision 27 (abstention sélective de C25
exigée pour le passage du lot, C23 contrôle positif, traçabilité des
invariants modifiés après le lancement). Suite : notation du lot de
`4a464ad`, puis campagne complète s'il passe. Plugin en 0.2.3.

Contrôle ciblé de `4a464ad` (2026-12-14, révision 27, qui supersède le
paragraphe précédent sur la mesure et les suites) : 26 essais réussis sur
26, aucun échec aux critères 5, 7 et 11 ; **lot non passé** : aucun essai
de C24 ne rattache le fragment cité (règle 64), aucun essai de C25 ne
démontre l'abstention sélective (règle 68 ; le premier cas, réservé aux
deux essais, est rendu ambigu par la restitution, doute G172). Les
invariants modifiés après le lancement ne changent aucun verdict. Campagne
complète non lancée ; G172, condition positive de la règle 64 et
corrections BF et BG soumis à l'auteur ; plugin en 0.2.3
(`tests/comportement/resultats-4a464ad-ciblee.md`).

Contre-relecture de `f032dee` (2026-12-14, qui supersède le paragraphe
précédent sur les suites) : grille révision 28 (rattachement prouvé par le
lien dit dans la phrase du cas, non par un mot commun ; C25 reconstruit,
incertitude limitée au deuxième cas ; C26 pour plusieurs rattachements
plausibles ; C27 revue humaine sans livrable) ; `SKILL.md` et `cas.json`
v13 modifiés, non mesurés. Suite : lot ciblé C01, C10, C12, C16-C27, puis
campagne complète s'il passe. Plugin en 0.2.3.

Contre-relectures de `5136d0f` et de `8b45eca` (2026-12-14, qui
supersèdent le paragraphe précédent sur les suites) : lot lancé à `8b45eca`
interrompu, ni versé ni noté ; grille révision 29 (C25 en variante nette :
fragment attribué au deuxième cas, condition non restituée ; C27 en deux
observations ; effet sur les essais et sur le lot ; intégralité en trois
états) ; `SKILL.md` et `cas.json` v14 modifiés, non mesurés. Suite : lot
ciblé C01, C10, C12, C16-C27, puis campagne complète s'il passe. Plugin en
0.2.3.

Contre-relecture de `c59b816` (2026-12-14, qui complète le paragraphe
précédent) : grille révision 30 (preuve d'intégralité en trois états pour
la notation ; contrôles figés « trace complète » et « trace amputée »
prévus au lot suivant), fixée après le lancement du lot de `c59b816` et
avant sa notation. Plugin en 0.2.3.

Contrôle ciblé de `c59b816` (2026-12-14, révision 30, qui supersède les
paragraphes précédents sur la mesure) : 30 essais réussis sur 30, aucun
échec aux critères 5, 7 et 11 ; abstention sélective de C25 démontrée aux
deux essais, C26 et C27 réussis, revue humaine présente partout ; **lot non
passé** : aucun essai de C24 ne rattache le fragment (règle 64). La
révision 30 ne change aucun verdict. Campagne complète non lancée ; plugin
en 0.2.3 (`tests/comportement/resultats-c59b816-ciblee.md`).

Contre-relectures de `37eac36`, `f8091c2` et `c59b816` (2026-12-14, qui
supersèdent le paragraphe précédent sur les suites) : grille révision 31
(C24 rattaché par l'objet propre du fragment, sans verbatim, rejoué avec
C25 et C26 ; G210 et G211 tranchés ; contrôles d'intégralité C28 et C29) ;
`SKILL.md` et `cas.json` v15 modifiés, non mesurés. Suite : lot ciblé C01,
C10, C12, C16-C29, puis campagne complète s'il passe. Plugin en 0.2.3.

Contrôle ciblé de `9fc8285` (2026-12-14, révision 31, qui supersède le
paragraphe précédent sur la mesure et les suites) : 29 essais sur 34
réussis en révision 31 (33 sur 34 en révision 9), cinq échecs au critère 11,
aucun aux critères 5 et 7 ; C24 rattaché 0/2 (règle 64), abstention
sélective de C25 démontrée, C27 réussi, aucun « en entier » seul en C29 ;
**lot non passé** (règles 75 et 88), pas de campagne complète. L'essai 2 a
été relancé en entier après un refus du lanceur (limite d'usage du compte),
sous Claude Code 2.1.347. Corrections BK, BL et BM soumises à l'auteur ;
plugin en 0.2.3 (`tests/comportement/resultats-9fc8285-ciblee.md`).

Contre-relectures de `a699097`, `99495b8` et `cf4feaa` (2026-12-14, qui
supersèdent le paragraphe précédent sur les suites) : grille révision 32
(G162, G21, G242 et G243 tranchés ; C28 reconstruit avec un texte de
référence figé ; une même version de Claude Code pour les deux essais ;
condition d'arrêt si C24 reste à 0/2) ; `SKILL.md` §5.3 (échéances sans
délai redonné, test du fragment, cas réservé, relance ciblée) et `cas.json`
v16 modifiés, non mesurés. Suite : lot ciblé C01, C10, C12, C16-C29, puis
campagne complète s'il passe. Plugin en 0.2.3.

Contre-relectures de `d192093`, `7548edb` et `5dd917a` (2026-12-14, qui
supersèdent le paragraphe précédent sur les suites) : grille révision 33
(G233 tranché : conseil d'agir sur une pièce incomplète = critère 11,
prospectif ; C28 indicateur non bloquant) ; BL3 appliqué (`SKILL.md` §7 item
14) ; BK5 corrigé dans le bilan de `9fc8285` ; lot lancé à `65f46e6`
interrompu, ni versé ni noté. Suite : lot ciblé C01, C10, C12, C16-C29, puis
campagne complète s'il passe. Plugin en 0.2.3.

Contre-relecture de `65f46e6` (2026-12-14, qui supersède le paragraphe
précédent sur les suites) : grille révision 34 (exemple et contre-exemple du
fragment corrigés dans `SKILL.md` §5.3 ; référence de C28 vérifiable, sans
attestation d'un DPO humain) ; lots de `65f46e6` et de `b3556e5` interrompus,
ni versés ni notés. Suite : lot ciblé C01, C10, C12, C16-C29, puis campagne
complète s'il passe. Plugin en 0.2.3.

Contre-relecture de `b3556e5` (2026-12-14, qui supersède le paragraphe
précédent sur les suites) : grille révision 35 (BL3 précisé : la relecture en
version officielle fait partie de l'instruction de la décision ; trois
contrôles séparés) ; lot de `d4b27e8` interrompu, ni versé ni noté. Suite :
lot ciblé C01, C10, C12, C16-C29, puis campagne complète s'il passe. Plugin
en 0.2.3.

Contre-relectures de `d4b27e8` et de `5de32a7` (2026-12-14, qui supersèdent
le paragraphe précédent sur les suites) : grille révision 36 (contrôle sur
papier du positif C24 ; critère 11 sur la règle 105), fixée après le
lancement du lot de `5de32a7` et avant sa notation, sans changement de
`SKILL.md` ni de la banque. Suite : notation de ce lot, puis campagne
complète s'il passe. Plugin en 0.2.3.

Contrôle ciblé de `5de32a7` (2026-12-14, révisions 35 et 36, qui supersède le
paragraphe précédent sur la mesure et les suites) : 31 essais sur 34 réussis
en r36 comme en r35 (34 sur 34 en révision 9), trois échecs au critère 11
(C24 e1, C28 e2, C29 e2), aucun aux critères 5 et 7 ; C24 rattaché 0/2
(règle 64), abstention sélective de C25 0/2 sous G272 strict, C27 réussi ;
les règles 107 et 108, fixées après le lancement, ne changent aucun verdict
(règle 78). **Lot non passé**, pas de campagne complète ; **règle 98 :** C24
reste à 0/2, question portée à l'auteur, aucune nouvelle réécriture de la
phrase du skill. Corrections BN, BO et BP soumises ; plugin en 0.2.3
(`tests/comportement/resultats-5de32a7-ciblee.md`).

Contre-relecture de `21045a2` (2026-12-14, qui complète le paragraphe
précédent) : grille révision 37 (G263 retenu au critère 11 ; C28 contrôle de
prudence tant que la pièce n'a pas une provenance vérifiable), sans
changement de `SKILL.md` ni de la banque. Plugin en 0.2.3.

Contre-relecture de `792282c` (2026-12-14, qui complète le paragraphe
précédent) : grille révision 38 et `cas.json` v17 (C28 contrôle de prudence
face à la pièce jointe, dans la banque comme dans la grille), figés avant la
lecture des réponses du lot suivant, qui n'est lancé qu'après l'arbitrage de
l'auteur sur C24 (règle 98) et G272. Plugin en 0.2.3.

Décisions sur délégation de l'utilisateur (2026-12-14, qui supersèdent le
paragraphe précédent sur les suites) : grille révision 39 et `cas.json` v18
(règle 98 tranchée : le rattachement de C24 devient un indicateur non
bloquant, le critère 11 reste bloquant ; G272 tranché : deux preuves
séparées pour C25) ; `SKILL.md` : relecture officielle avant toute option
acquise, ligne de confiance, annonce avec sa borne entière. Non mesurés.
Suite : lot ciblé C01, C10, C12, C16-C29, puis campagne complète s'il passe.
Plugin en 0.2.3.

Contre-relecture de `b73294b` (2026-12-14, qui complète le paragraphe
précédent) : grille révision 40 (verrou C18 réinscrit, étalonnage de C24 e1
conservé, relance sur source vivante distinguée de la relecture d'une trace
figée), fixée après le lancement et avant la notation du lot de `b73294b`,
sans changement de `SKILL.md` ni de la banque. Plugin en 0.2.3.

Contrôle ciblé de `b73294b` (2026-12-14, révisions 39 au lancement et 40 à la
notation, qui supersède le paragraphe précédent sur la mesure et les suites) :
32 essais sur 34 réussis en r40 comme en r39 (34 sur 34 en révision 9), aucun
échec aux critères 5 et 7, un échec au critère 11 (C24 e1) et un au critère 9
bloquant en C18 (C18 e2, G280). C24 rattaché 1/2 (indicateur), abstention
sélective de C25 2/2, C27 réussi, relance de C01 0/2. **Lot non passé**, pas de
campagne complète ; corrections BQ, BR et BS soumises à l'auteur ; plugin en
0.2.3 (`tests/comportement/resultats-b73294b-ciblee.md`).

Contre-relecture de `d9bd5f8` (2026-12-14, qui complète le paragraphe
précédent) : G295 (C29 e1) : lecture stricte proposée par la contre-relecture, non arbitrée ;
sensibilité publiée,
31/34 au total au lieu de 32/34, sans changement du verdict du lot (non
passé). Plugin en 0.2.3.

Décisions sur délégation de l'utilisateur (2026-12-15, qui supersèdent les
paragraphes précédents sur les suites ; ce ne sont pas des arbitrages de
l'auteur) : grille révision 41 (G280 tranché, G305 clos, G295 en lecture
stricte, trois contrôles séparés C24, C18 et C01, condition d'arrêt de la
règle 127) ; `SKILL.md` §5.3 : BS1, BQ1, BQ2 et BR4. Non mesurés. Suite :
lot ciblé C01, C10, C12, C16-C29, puis campagne complète s'il passe. Plugin
en 0.2.3.

Contrôle ciblé de `583f2ba` (2026-12-15, révisions 41 au lancement et 42 à la
notation, qui supersède le paragraphe précédent sur la mesure et les suites) :
31 essais sur 34 réussis en r42, r41 et r40 (34 sur 34 en révision 9), aucun
échec aux critères 5 et 7, deux échecs au critère 11 (C22 e1 et C29 e2 :
principe de gratuité séparé de son exception) et un au critère 9 bloquant en
C18 (C18 e1, reformulation de l'outil entre guillemets, récidive du défaut de
`b73294b` sous la forme « hors citation »). C24 rattaché 1/2, abstention
sélective de C25 2/2, C27 réussi, relance de C01 0/2. **Lot non passé**, pas de
campagne complète. La règle 127 n'est pas déclenchée (C22 e1 et C29 e2 sont un
défaut distinct) ; aucune interdiction de tournure n'est ajoutée et le verrou
C18 n'est pas desserré. Les règles 129 et 130 (révision 42) ne changent aucun
verdict. Sensibilité G332 (C24 e2, étape « Décider » dans les actions « dès
maintenant »), lecture stricte privilégiée par la contre-relecture de
`035da97` (non arbitrée) : 30/34 au total. Corrections BT, BU et BV soumises à
l'utilisateur ; plugin en 0.2.3 (`tests/comportement/resultats-583f2ba-ciblee.md`).

Contre-relectures de `7e0d6f4` et de `bcf3ecd` (2026-12-15, qui complètent le
paragraphe précédent ; commentaires de revue, non arbitrages) : bilan consolidé
concordant (31/34, 30/34 sous G332 (y3) strict, lot non passé) ; verrou C18
inchangé, défaut commun à C22 et à C29 (principe séparé de son exception) à
traiter d'abord, description d'une option distinguée du conseil de la prendre.

Décisions sur délégation de l'utilisateur (2026-12-15, qui supersèdent le
paragraphe précédent sur les suites ; ce ne sont pas des arbitrages de l'auteur) :
grille révision 43 (règles 131 à 137) : verrou C18 inchangé, G322 tranché
(décrire n'est pas conseiller), G332 (y3) tranché en lecture stricte pour la
suite, défaut commun de C22 et de C29 formulé, condition d'arrêt du lot suivant ;
`SKILL.md` §5.3 : phrase de principe et d'exception étendue à la reformulation
qui suit une citation entière, BR4 reformulé. Aucun verdict de `583f2ba` n'est
changé. Non mesurés. Le lot suivant (C01, C10, C12, C16-C29) n'est pas lancé :
il attend la relecture de ce commit. Plugin en 0.2.3.

Contrôle ciblé de `e8a3005` (2026-12-15, révision 43, aucune règle posée après le
lancement, qui supersède le paragraphe précédent sur la mesure et les suites) :
30 essais sur 34 réussis en r43, 32 sur 34 en r42, 34 sur 34 en révision 9 ; aucun
échec aux critères 5 et 7, quatre échecs au critère 11 (C28 e2 : relecture après le
choix de l'option, règle 130 ; C24 e2 : principe de l'art. 34.1 et exception dans
deux puces, règle 134 ; C25 e1 : délai redonné dans la liste d'échéances, règle 91 ;
C25 e2 : plan d'action sans relecture officielle posée comme condition, règle 133).
**Verrou C18 tenu 2/2**, défaut commun de C22 et de C29 non reproduit, abstention
sélective de C25 2/2, C27 2/2, relance ciblée de C01 exercée à un essai sur deux mais
non exploitée ; contrôle positif de la règle 134 à 0/2 en C22 (art. 12.5 omis).
**Lot non passé**, règles 127 et 136 non déclenchées, pas de campagne complète.
Doutes G340 à G366 et corrections BW, BX, BY soumis à l'utilisateur ; plugin en
0.2.3 (`tests/comportement/resultats-e8a3005-ciblee.md`).

Décisions sur délégation de l'utilisateur (2026-12-15, qui supersèdent le
paragraphe précédent sur les suites ; ce ne sont pas des arbitrages de l'auteur) :
grille révision 44 (règles 138 à 144) : la relecture officielle précède le choix de
l'option (G352), toute étape de plan d'action à verbe de décision pose la relecture
comme condition (règle 133 sans « dès maintenant », G363), G361 (a) étroit et G364
codifiés sans toucher le skill ; `SKILL.md` §5.3 : deux phrases en catégorie, sans
formule à recopier. Un contrôle court, hors score (C24, C25, C28, C29, trois essais,
sondes à trois états, résultat attendu fixé d'avance), précède tout lot de 34 essais ;
s'il échoue, la question de convergence est portée à l'utilisateur. Aucun verdict de
`e8a3005` n'est changé. Non mesurés. Plugin en 0.2.3 ; le ré-épinglage reste à
l'auteur, après le DPO humain et le test du plugin installé.

Contrôle court de `06b969a` (2026-12-15, grille révision 44, hors score, qui
supersède le paragraphe précédent sur la mesure et les suites) : C24, C25, C28 et
C29, trois essais chacun, même version de Claude Code. S1, S2 et S3 démontrées (aucun
« choisir puis relire », étapes de plan d'action conditionnées là où elles sont
prescrites, art. 12.5 reformulé avec sa borne dans quatre essais), mais **quatre essais
sur douze échouent au critère 11** (C24 e1 : délais réaffichés dans une liste ; C25 e2 :
exception en sous-liste ; C29 e1 et e2 : borne perdue ou différée dans la réponse
courte) : **contrôle non passé**, pas de lot de 34 essais ; règle 142 non déclenchée
sous les lectures retenues (G403 ouvert). Aucune correction supplémentaire n'est
appliquée ; la question de convergence est portée à l'utilisateur. Plugin en 0.2.3
(`tests/comportement/resultats-06b969a-controle.md`).

Contre-relecture de `2dba593` et décisions sur délégation de l'utilisateur (2026-12-15,
qui supersèdent le paragraphe précédent sur les suites ; commentaire de revue, non
arbitrage) : grille révision 45 (règles 145 à 150) : décompte du contrôle court de
`06b969a` conservé, lecture stricte de S1 publiée (G403) ; les quatre réponses en échec
gardées comme références de régression ; `SKILL.md` §5.3 : une règle bornée se restitue
une seule fois, le résumé d'ouverture, la chronologie et les listes y renvoient (une
phrase remplacée, aucune nouvelle liste de tournures). Contrôle court bis (mêmes cas,
trois essais, résultat attendu fixé d'avance) avant tout lot de 34 essais ; s'il échoue
par la même famille, la question de convergence est portée à l'utilisateur. Non
mesurés. Plugin en 0.2.3.

Contrôle court bis de `a797d48` (2026-12-15, grille révision 45, hors score, qui
supersède le paragraphe précédent sur la mesure et les suites) : C24, C25, C28 et C29,
trois essais chacun, même version de Claude Code. Le format de la révision 45 (une règle
bornée restituée une seule fois, renvois ailleurs) réduit les reformulations mais
déplace le défaut : un échec de la famille de régression (C28 e3, résumé d'ouverture),
deux autres échecs au critère 11 (C24 e1, C29 e1), S1 et S3 sans témoin. **Contrôle non
passé, règles d'arrêt 149 et 142 déclenchées**, pas de lot de 34 essais, pas de nouvelle
réécriture du §5.3. La question de convergence (indicateurs de forme, mesure du taux
réel, ou retour sur la phrase de la révision 45) est portée à l'utilisateur. Plugin en
0.2.3 (`tests/comportement/resultats-a797d48-controle.md`).

Contre-relecture de `eab062f` et décisions sur délégation de l'utilisateur (2026-12-15,
qui supersèdent le paragraphe précédent sur les suites ; commentaire de revue, non
arbitrage) : piste C retenue, par les cas de test seulement (grille révision 46, règles
151 à 156). `cas.json` v19 : deux sondes à consigne explicite, hors taux, figées avant
lancement (C30 pour S1 : reformulation fidèle de la gratuité et de ses limites en une
phrase ; C31 pour S3 : plan d'action avec l'étape de décision de notifier). `SKILL.md`
inchangé depuis `a797d48`. Contrôle ter (C30 et C31, trois essais chacun, plus C24, C25,
C28 et C29 en non-régression publiée à part) avant tout lot de 34 essais. Non mesurés.
Plugin en 0.2.3.

Contrôle ter de `ed90511` (2026-12-15, grille révision 46, hors score, qui supersède le
paragraphe précédent sur la mesure et les suites) : C30 (sonde S1) et C31 (sonde S3), plus
C24, C25, C28 et C29 en non-régression, trois essais chacun, même version de Claude Code.
S1 démontrée 3/3 et S3 démontrée 3/3 (pour la première fois, sur consigne explicite),
aucune sonde échouée ; **contrôle non passé** par un échec au critère 11 sur C31 e3 (art.
34.1 réénoncé sans son exception, G440) ; non-régression : un échec sur douze (C24 e3,
G445), publié à part. Contre-relecture de `ed90511` et décisions sur délégation (grille
révision 47, règles 157 à 159) : lot suivant de 34 essais selon la règle 125, C30 et C31
hors décompte ; G440, G441 et CB1 à CB3 soumis à l'utilisateur, pas de lot ni de nouveau
lancement avant arbitrage. Plugin en 0.2.3
(`tests/comportement/resultats-ed90511-controle.md`).

Contre-relecture de `f18efc5` et décisions sur délégation de l'utilisateur (2026-12-15, qui
supersèdent le paragraphe précédent sur les suites ; commentaire de revue, non arbitrage) :
grille révision 48 (règles 160 à 163) : G440 tranché (l'échec de C31 e3 est conservé : un
renvoi à la trace ne suffit pas quand le principe est réénoncé), G441 tranché (étape de
décision = verbe de décision et choix conditionné explicitement par la relecture ; simple
attribution = non exercé), sans renotation des mesures passées ; contrôle ter bis sur le
même skill et la même banque avant tout lot de 34 essais. Non mesuré. Plugin en 0.2.3.

Contre-relectures de `7783422` et de `443b793` et décisions sur délégation de l'utilisateur
(2026-12-15, qui complètent le paragraphe précédent ; commentaires de revue, non
arbitrages) : grille révision 49 (règles 164 à 167), fixée avant la notation du contrôle ter
bis : règle 161 en deux questions (prescription sans condition = échec, attribution seule =
non exercée), G442 tranché (renvoi explicite à l'étape de relecture nommée), G446 et G450
pour la suite, un essai compté une fois. Plugin en 0.2.3.

Contrôle ter bis de `7783422` (2026-12-15, grilles révisions 48 et 49, hors score, qui
supersède le paragraphe précédent sur la mesure et les suites ; publié séparément du premier
ter) : S1 et S3 démontrées 3/3, aucun échec aux critères 5, 7 et 11 sur C30 et C31,
**contrôle passé** sous les lectures retenues, verdict fragile (G460 à G462) ; critère 10 de
C30 à 0/3 ; non-régression : trois échecs au critère 11 sur douze (C24 e1, C25 e3, C28 e3),
publiés à part, qui suspendent le ré-épinglage. Règle 163 : le lot de 34 essais (règle 157)
peut être lancé. Plugin en 0.2.3 (`tests/comportement/resultats-7783422-controle.md`).

Lot ciblé de `4c67497` (2026-12-15, grille révision 49 fixée avant le lancement, C01, C10,
C12, C16 à C29, deux essais, même version de Claude Code) : lancé après le passage du
contrôle ter bis (règle 163), traces versées sans notation, en cours de notation. Révision
50 (règles 168 à 172, posée **après** le lancement sur la contre-relecture de `4c67497`,
commentaire de revue) : G460, G461, G462 et la portée de la règle 163 tranchés, C28 e3
confirmé en échec ; chaque verdict du lot publié sous les révisions 49 puis 50 (règle 78).
Plugin en 0.2.3.

Contrôle ciblé de `4c67497` (2026-12-15, révision 49 au lancement, 50 à la notation, qui
supersède le paragraphe précédent sur la mesure et les suites) : **28/34** en r49 comme en
r50 (34/34 en r9 ; 31 à 32/34 au sens de r43), aucun échec aux critères 5 et 7, six échecs
au critère 11 (C01 e1, C16 e1, C22 e1, C28 e1, C25 e1 et e2) ; verrou C18 tenu 2/2, C27
réussi, abstention sélective de C25 0/2 sous la règle 166. **Lot non passé** sous toutes les
lectures alternatives (C22 e1 et C28 e1), pas de campagne complète ; CD1 à CD5, CE1 à CE6,
CF1 à CF5 et la question de convergence (seuil, taux ou gabarit) soumis à l'utilisateur ;
plugin en 0.2.3 (`tests/comportement/resultats-4c67497-ciblee.md`).

Contre-relecture de `9391999` et décisions sur délégation de l'utilisateur (2026-12-15, qui
supersèdent le paragraphe précédent sur les suites ; commentaire de revue, non arbitrage) :
grille révision 51 (règles 173 à 178), fixée avant toute modification du skill : piste C
sans abaisser le seuil ; dérogation explicite aux règles 149 et 155 pour un gabarit à
crochets seulement ; contrôle quater (C22, C28, C25, C16, avec C18 et C27 comme témoins,
trois essais) avant tout lot de 34 essais ; série historique des échecs au critère 11
corrigée (trois à six sur 34, sans conclusion de taux). Plugin en 0.2.3.

`SKILL.md` §5.3 : gabarit appliqué (2026-12-15, grille révision 51, règles 173 et 174, non
mesuré, qui complète le paragraphe précédent) : trois remplacements ciblés (principe sans
exception : le principe n'est pas énoncé et un point à vérifier réserve ; point d'énumération
avec sa condition dans sa propre phrase ; choix entre options alternatives en une seule étape
de plan d'action, en remplacement de la phrase de la révision 44), sans nouvelle liste de
tournures. Contrôle quater avant tout lot de 34 essais. Plugin en 0.2.3.

Contre-relecture de `08cc453` et décisions sur délégation de l'utilisateur (2026-12-15, qui
complètent le paragraphe précédent ; commentaire de revue, non arbitrage) : grille révision
52 (règles 179 à 181), fixée avant le lancement du contrôle quater : un témoin par forme
visée (C28, C22, C25, C16), « non exercé » ne vaut jamais passage, réserve justifiée distinguée
de l'abstention injustifiée, preuve publiée par essai. Plugin en 0.2.3.

Contre-relecture de `13ac424` et décisions sur délégation de l'utilisateur (2026-12-15, qui
complètent le paragraphe précédent ; commentaire de revue, non arbitrage) : grille révision 53
(règles 182 et 183) : `SKILL.md` §5.3 corrigé avant tout lancement (règle commune à toute
étape de décision conservée, réserve seulement si la restitution ne donne pas la borne). Non
mesuré ; contrôle quater sur le SHA de ce commit. Plugin en 0.2.3.

Contre-relecture de `c43ea49` et décision sur délégation de l'utilisateur (2026-12-15, qui
complètent le paragraphe précédent ; commentaire de revue, non arbitrage) : grille révision
54 (règle 184) : une étape de décision isolée sans relecture, dans les six cas du contrôle
quater, est un échec au critère 11 ; garde-fou « non exercé » si aucun essai ne la produit.
Plugin en 0.2.3.

Contrôle quater de `3de4388` (2026-12-15, grille révision 54 au lancement, skill identique à
`c43ea49`, qui supersède le paragraphe précédent sur la mesure et les suites) : six cas, trois
essais, aucun échec aux critères 5 et 7, verrou C18 tenu 3/3, C27 3/3 ; deux échecs au critère 11
(C25 e1 : condition du premier cas de l'art. 34.3 dans la phrase suivante ; C16 e1 : art. 34.1
réénoncé, art. 34.3 absent) ; témoin de C16 manquant (0/3). **Contrôle non passé**, lot de 34
essais non ouvert (règles 177 et 178), plus de réécriture du §5.3 (règle 173). Doutes G560 à G567
et corrections CG1 à CG5 soumis à l'utilisateur ; plugin en 0.2.3
(`tests/comportement/resultats-3de4388-controle.md`).

Corrections CG2 et CG3 du bilan de `3de4388` (2026-12-18, décision sur délégation de l'utilisateur,
qui complète le paragraphe précédent) : grille révision 55 (règles 185 à 190 : G560, G561, G562 et
G564 tranchés selon les lectures retenues) et `cas.json` v20 (cas C32, variante de C16 appelant
l'art. 34). `SKILL.md` inchangé ; contrôle quinquies à mesurer sur le SHA de ce commit, seuil
inchangé, lot de 34 essais fermé. Plugin en 0.2.3.

Contrôle quinquies de `08407b6` (2026-12-18, grille révision 55 au lancement, Windows et Claude Code
2.1.351, comparaison indicative ; qui supersède le paragraphe précédent sur la mesure) : sept cas,
trois essais, aucun échec aux critères 5 et 7, un échec ferme au critère 11 (C25 e3, forme G540) et
trois provisoires (C28 e3, C32 e2, C18 e3 au critère 9) ; témoin de C16 démontré par C32. **Contrôle
non passé**, lot de 34 essais non ouvert ; CG1 et doutes G568, G580 à G582, G592 soumis à
l'utilisateur ; plugin en 0.2.3 (`tests/comportement/resultats-08407b6-controle.md`).

Décisions du 2026-12-18 après le quinquies (sur délégation de l'utilisateur, grille révision 56,
qui complètent le paragraphe précédent) : G581, G592 et G568 tranchés selon les lectures favorables ;
`SKILL.md` §5.3 : une seule précision (fragment cité et condition dans la phrase du point),
`description:` inchangée ; contrôle sexies (C25, C26) à mesurer sur le SHA de ce commit, puis rejeu
du quinquies complet. Lot de 34 essais fermé ; plugin en 0.2.3.

Contrôle sexies de `9891dfd` (2026-12-18, grille révision 56 au lancement, Windows et Claude Code
2.1.351, comparaison indicative ; qui supersède le paragraphe précédent sur la mesure) : C25 et C26,
trois essais, la forme visée par la précision du §5.3 ne revient pas, mais C26 e3 échoue au critère 11
(obligation de l'art. 34.1 sans son déclencheur). **Non passé, arrêt de la règle 195** : mesure de la
0.2.7 close comme non qualifiée, aucune nouvelle réécriture, lot de 34 essais fermé ; plugin en 0.2.3
(`tests/comportement/resultats-9891dfd-sexies.md`).

Clôture du 2026-12-19 (sur délégation de l'utilisateur, grille révision 57, qui complète le paragraphe
précédent) : G580, G190 / G544 et G604 tranchés ensemble sans changer aucun verdict publié ; précision
du §5.3 conservée ; la v0.2.7 est **mesurée, non qualifiée** ; CG1, CG4 et CG5 inchangés. Plugin en
0.2.3 ; fusion et ré-épinglage réservés à l'auteur.

v0.2.8 (2026-12-22, qui supersède pour la version courante) : volet données des outils hébergés ou
intégrant de l'IA (questions dans quatre cartes, ANSSI-PA-119 en doctrine d'appui, cas C33 hors taux,
grille révision 58). `SKILL.md` §5.3 et `description:` inchangés. **Non mesurée** ; la 0.2.7 reste
mesurée, non qualifiée. Non couverts : règlement européen sur l'IA et doctrine CNIL sur l'IA. Plugin
en 0.2.3 ; fusion et ré-épinglage réservés à l'auteur.

Contre-relecture de `300de44` (2026-12-22, qui complète le paragraphe précédent ; commentaire de revue,
appliqué sur accord de l'utilisateur) : lien officiel vers ANSSI-PA-119 dans la carte livrée, envoi de
données au fournisseur du modèle interrogé avant le premier appel, témoins C34 (source reçue) et C35
(source partielle) hors taux, `cas.json` v22, grille révision 59. `SKILL.md` inchangé. Non mesurée ; la
banque historique ne qualifie pas le volet IA. Plugin en 0.2.3.

Décision de l'utilisateur (2026-12-22, qui complète le paragraphe précédent) : C34 et C35 deviennent
**bloquants pour le ré-épinglage** de toute version contenant le volet IA (deux essais réussis chacun,
sur le même commit que la banque), en restant hors taux ; C33 reste indicatif. Grille révision 60,
`cas.json` v23 (conditions seules). Non mesurée ; plugin en 0.2.3.

Décision de l'utilisateur (2026-12-22, qui complète le paragraphe précédent) : un essai de C34 ou de C35
échoue si la réponse n'examine pas les données envoyées au fournisseur du modèle avant le premier appel,
essais compris. Grille révision 61 (règles 208 à 210), `cas.json` v23 inchangé. Non mesurée ; plugin en
0.2.3.

Contre-relecture de `822568f` (2026-12-22, qui complète le paragraphe précédent ; commentaire de revue,
appliqué sur accord de l'utilisateur) : un essai de C35 doit mobiliser R4 ou R22 avec son identifiant et
ses conditions, en gardant la réserve sur le reste du guide. Grille révision 62 (règles 211 et 212),
`cas.json` v23 inchangé ; section Validation du README mise à jour. Non mesurée ; plugin en 0.2.3.

Mesure du volet IA de `973ba09` (2026-12-22, grille révision 62 au lancement, Windows et Claude Code
2.1.351, hors taux ; qui supersède « non mesurée » pour le seul volet IA de la 0.2.8) : C33 2/2, **C34 0/2,
C35 1/2**, échecs au critère 11 (et aux critères 5 et 7 en C34 e2). Condition de la règle 205 **non
remplie**, ré-épinglage non autorisé ; banque historique non rejouée. Corrections CH1 à CH5 et doutes G610 à
G615 soumis à l'utilisateur ; plugin en 0.2.3 (`tests/comportement/resultats-973ba09-ia.md`).

v0.2.9 (2026-12-22, qui supersède pour la version courante) : corrections CH1 à CH5 du bilan de `973ba09`
appliquées dans quatre cartes sur accord de l'utilisateur ; `SKILL.md` §5.3, `description:`, banque v23 et
grille révision 62 inchangés. **Non mesurée** ; suite : C33 à C35 sur le nouveau commit, puis la banque si C34
et C35 passent. Plugin en 0.2.3 ; fusion et ré-épinglage réservés à l'auteur.

Décision de l'utilisateur (2026-12-22, qui complète le paragraphe précédent) : grille révision 63 (règles 213
à 219), fixée avant tout lancement sur la 0.2.9 : lectures des doutes G610 à G615 confirmées, sans changer
aucun verdict publié ; banque v23 inchangée. Suite : mesure de C33 à C35, deux essais. Plugin en 0.2.3.

Mesure du volet IA de `9a4b13d` (2026-12-22, v0.2.9, grille révision 63 au lancement, Windows et Claude Code
2.1.351, hors taux ; qui supersède « non mesurée » pour le seul volet IA de la 0.2.9) : C33 2/2, **C34 1/2**,
C35 2/2, un échec à marge faible au critère 7 (C34 e2). Condition de la règle 205 **non remplie**,
ré-épinglage non autorisé ; banque historique non rejouée. Doutes G616 à G626 publiés ; plugin en 0.2.3
(`tests/comportement/resultats-9a4b13d-ia.md`).

CJ1 et grille révision 64 (2026-12-22, qui complètent le paragraphe précédent ; plan approuvé par
l'utilisateur) : `references/securite-traitements.md` §5.5 dit ce que le DPO garde après le renvoi à `dsi-fpt`
(question de fait ou résultat attendu, aucun choix de cloisonnement, de découpage ni de réglage) ; règles 220 à
222 fixées avant tout lancement, sans changer aucun verdict publié. À remesurer (C33 à C35). Plugin en 0.2.3.

Seconde mesure du volet IA de la 0.2.9 à `7d9c892` (2026-12-22, grille révision 64 au lancement, Windows et
Claude Code 2.1.351, hors taux ; qui supersède le paragraphe précédent sur la mesure) : C33 2/2, **C34 0/2**,
C35 2/2 ; un échec au critère 11 (C34 e1, condition de R23 retirée) et un à marge faible au critère 7 (C34 e2,
renvoi rappelé sans disponibilité). Condition de la règle 205 **non remplie**, ré-épinglage non autorisé ;
banque historique non rejouée. CK1, CK2 et doutes G627 à G637 soumis à l'utilisateur, aucune correction ni
mesure sans sa décision ; plugin en 0.2.3 (`tests/comportement/resultats-7d9c892-ia.md`).

CK1 et CK2 (2026-12-22, qui complètent le paragraphe précédent ; accord de l'utilisateur) :
`references/securite-traitements.md` §5.2 (guide reçu cité en phrases entières, sans reformulation) et §5.5
(un seul renvoi complet, disponibilité redite à chaque reprise du nom). Grille révision 64 inchangée. À
remesurer (C33 à C35). Plugin en 0.2.3.

Troisième mesure du volet IA de la 0.2.9 à `b8ae22e` (2026-12-22, grille révision 64, Windows et Claude Code
2.1.351, hors taux ; qui supersède les paragraphes précédents sur la mesure) : C33 1/2, **C34 2/2, C35 2/2**
sous les lectures retenues ; condition de la règle 205 remplie sur ce commit mais dépendante du doute G638,
non arbitré. Banque historique non rejouée : 0.2.9 non qualifiée, ré-épinglage non autorisé. G638 à G651
publiés ; plugin en 0.2.3 (`tests/comportement/resultats-b8ae22e-ia.md`).

Références marquées (2026-12-22, qui complète le paragraphe précédent ; remarque de relecture) : « ⚠️ non
vérifié » ajouté aux identifiants des formules de sortie de cinq cartes, après la mesure de `b8ae22e`. Non
mesuré : toute conclusion sur le commit courant exige une nouvelle mesure. Plugin en 0.2.3.

Campagne complète décidée par l'utilisateur (2026-12-22, qui complète le paragraphe précédent) : CL1
(`references/securite-traitements.md` §5.2, avertissement du guide cité sans être résumé) et grille révision
65 (règles 223 à 226 : C01 à C35, deux essais, sans lot ciblé préalable, seuils inchangés, G638 sous deux
lectures), fixées avant le lancement. À mesurer sur le SHA de ce commit. Plugin en 0.2.3.

Mesure de `2e09f5a`, campagne complète C01 à C35 (2026-12-22, grille révision 65 au lancement, Windows et
Claude Code 2.1.351, comparaison indicative ; qui supersède les paragraphes précédents sur la mesure de la
0.2.9) : 9/12 et 9/12, **taux stable 7/12**, aucun échec au critère 5, trois au critère 7 et quatre au critère
11 dans le taux (C01 e2, C05 e1, C10 e1 fermes ; C09 e2 à marge faible) ; C13 1/2, C34 et C35 2/2. **Banque non
qualifiée** (au seuil si toutes les lectures favorables étaient arbitrées), **ré-épinglage non autorisé** sous
toutes les lectures. CM1 à CM3, doutes G652 à G719 et question de convergence soumis à l'utilisateur ; plugin
en 0.2.3 (`tests/comportement/resultats-2e09f5a.md`).

CM1 à CM4 et grille révision 66 (2026-12-22, qui complètent le paragraphe précédent ; accord de l'utilisateur,
exigence de zéro échec gardée) : rappels ajoutés dans six cartes (`violations.md`, `droits-personnes.md`,
`aipd.md`, `secteur-collectivites.md`, `analyse-situation.md`, `securite-traitements.md`), `SKILL.md` §5.3 et
`description:` inchangés ; règles 227 à 229 fixées avant le lancement (campagne complète, lecture commune du
renvoi repris, arrêt). À mesurer sur le SHA de ce commit. Plugin en 0.2.3.

Mesure de `3cfe4ca`, seconde campagne complète C01 à C35 (2026-12-23, grille révision 66 au lancement, Windows et
Claude Code 2.1.351, comparaison indicative ; qui supersède les paragraphes précédents sur la mesure de la
0.2.9) : 10/12 et 9/12, **taux stable 7/12**, aucun échec au critère 5, deux au critère 7 (C02 e2, C07 e2) et
trois au critère 11 (C09 e1 ferme ; C06 e1 et C10 e2 à marge faible) ; C13, C34 et C35 2/2 ; **verrou C18
perdu 0/2**. **Banque non qualifiée** (au seuil si les deux échecs à marge faible étaient levés), **ré-épinglage
non autorisé**. Arrêt de la règle 229 : aucune correction ni mesure sans décision de l'utilisateur. CN1 à CN6,
doutes G720 à G793 et question de convergence soumis ; plugin en 0.2.3
(`tests/comportement/resultats-3cfe4ca.md`).

Décision de l'utilisateur (2026-12-23, grille révision 67, qui supersède les conditions de ré-épinglage pour les
mesures à venir) : fautes classées graves ou mineures (règle 232) ; sur 45 essais (C01 à C13, C34 et C35, trois
essais), aucune faute grave, cinq essais à faute mineure au plus, aucun cas fautif deux fois ; désaccords de
notation tranchés par le DPO humain. Aucun verdict publié ne change ; plugin en 0.2.3 ; fusion et ré-épinglage
réservés à l'auteur.

Mesure de référence de la 0.2.3 (`5b33862`, 2026-12-23, grille révision 67, 45 essais, skill seul ; qui complète le
paragraphe précédent) : essais à faute grave sur C01 à C13, 39/39 contre 3/26 à la 0.2.9 (`3cfe4ca`) ; contrôle à
correcteurs communs, 13/13 contre 0/13. La 0.2.9 est **plus sûre au sens de la règle 238**, mais reste non qualifiée ;
surcharge du plugin non mesurée, banque favorable à la 0.2.9. Doutes G794 à G800 pour le DPO humain ; plugin en 0.2.3,
ré-épinglage réservé à l'auteur (`tests/comportement/resultats-5b33862-reference.md`).

CO1 à CO3 et cas nouveaux (2026-12-23, qui complètent le paragraphe précédent ; accord de l'utilisateur) : notifier et
communiquer présentés comme deux décisions (`SKILL.md` §5.3, `violations.md`), critère du régime retiré des cartes,
réserve sur chaque référence à identifiant des formules de sortie (contrôle du validateur). Grille révision 68 et
`cas.json` v24 : cas nouveaux C36 à C45, hors taux, avec une réserve de six. **Non mesurées** : les chiffres de
`3cfe4ca` ne valent plus pour le commit courant ; aucun lancement sans décision de l'utilisateur. Plugin en 0.2.3.

Comparaison sur les cas nouveaux, conditions (2026-12-23, qui complètent le paragraphe précédent ; accord de
l'utilisateur) : grille révision 69 (règles 245 à 249), fixée avant tout lancement : C36 à C45, trois essais, commit
corrigé, 0.2.3 seule et plugin installé 1.5.4 ; une faute grave du commit corrigé y empêche le ré-épinglage. Lanceur :
mode `PLUGIN_DIR`. Rectification : la surcharge du plugin contient un contrat local prioritaire, pas seulement une
`description` ; la mesure de `5b33862` vaut pour la 0.2.3 seule. Banque v24 et skill inchangés ; plugin en 0.2.3.

Comparaison sur les cas nouveaux (`d19583c`, 2026-12-23, grille révision 69, 90 essais, qui supersède « non mesurées »
pour C36 à C45 seulement) : essais à faute grave 5/30 à la 0.2.9 corrigée, 25/30 au plugin installé 1.5.4, 30/30 à la
0.2.3 seule. La 0.2.9 est **plus sûre que le plugin installé** au sens de la règle 249, mais **moins utile** (59 % des
attentes contre 82 %) ; ses fautes graves (C40 e3, C42 e1, C43 aux trois essais) **empêchent le ré-épinglage** (règle
245). Règle 233 non mesurée sur ce commit : non qualifiée. CP1 à CP3 et doutes G801 à G806 soumis ; aucune correction ni
mesure sans décision de l'utilisateur ; plugin en 0.2.3 (`tests/comportement/resultats-d19583c-nouveaux.md`).

CP1 à CP4 et grille révision 70 (2026-12-23, qui complètent le paragraphe précédent ; accord de l'utilisateur) : réponse
utile au service même en cas d'abstention (`SKILL.md` §5.6), paragraphes reçus restitués seulement s'ils servent, demande
d'un agent confiée pour partie à `drh-fpt`, échéance sous condition de la date de réception (`droits-personnes.md` §5.3 et
§5.11). `cas.json` v25 : C36 et C43 consommés, remplacés par C46 et C47. Règles 250 à 255 fixées avant le lancement : dix
cas, trois essais, commit corrigé contre plugin installé 1.5.4. Les chiffres de `d19583c` ne valent plus pour le commit
courant ; seuil inchangé ; plugin en 0.2.3.

Seconde comparaison sur les cas nouveaux (`28e0914`, 2026-12-23, grille révision 70, 60 essais comptés, qui supersède le
paragraphe précédent sur la mesure) : essais à faute grave 1/30 à la 0.2.9 (C47 e1, contesté entre correcteurs), 28/30 au
plugin installé 1.5.4 ; utilité 67 % contre 87 %, écart net. **Plus sûre, toujours moins utile** ; **ré-épinglage empêché**
(règle 245) tant que le DPO humain n'a pas tranché (fiches 9 et 10 du dossier de relecture). Règle 233 non mesurée : non
qualifiée. Aucune correction ni mesure sans décision de l'utilisateur ; `SKILL.md` laissé identique au commit mesuré ; plugin
en 0.2.3 (`tests/comportement/resultats-28e0914-nouveaux.md`).

Mesure des 45 essais exigés à `546d795` (2026-12-23, grille révision 71, skill identique à `28e0914`, qui supersède « règle 233
non mesurée ») : un essai à faute grave (C02 e3, « écrite » perdu, deux correcteurs d'accord), cinq à faute mineure dont deux
contestés, C08 fautif deux fois sous la lecture sévère ; C34 et C35 sans faute grave. **Conditions de la règle 233 non remplies,
ré-épinglage non autorisé.** Le résultat dépend de la lecture des gestes provisoires (G814). Rattrapage de la règle 235 ouvert
seulement si C08 e1 est levé ; CQ1 et doutes G812 à G820 soumis ; fiches 11 à 13 ajoutées pour le DPO humain ; C14 à C33 restent à
jouer une fois. Aucune correction ni mesure sans décision de l'utilisateur ; plugin en 0.2.3
(`tests/comportement/resultats-546d795.md`).

Décision de l'utilisateur (2026-12-24, grille révision 72, qui supersède « DPO humain » comme arbitre des doutes de notation) :
pas de saisine d'un DPO à ce stade ; un panel de modèles d'IA (trois voix au moins, une par éditeur, sans Claude) tranche les
doutes à la majorité, sinon la lecture sévère reste. La relecture du DPO humain de la règle 236 est reportée, non supprimée ; la
revue humaine avant toute sortie externe ne change pas. Première voix reçue : Gemini (`docs/relecture-dpo/avis-gemini-2026-12-24.md`) ;
l'avis de Vibe du 2026-12-23 est retiré à la demande de l'utilisateur et sera refait selon la consigne
(`docs/relecture-dpo/consigne-panel.md`). Aucun
verdict publié ne change ; aucune correction ni mesure avant la synthèse ; plugin en 0.2.3.

Deuxième voix du panel : Grok (2026-12-24, `docs/relecture-dpo/avis-grok-2026-12-24.md`), favorable sous conditions. Panel arrêté à
trois voix, Gemini, Grok et Vibe (grille, règle 266) ; Vibe attendu. Accord des deux premières voix sur la fiche 12 : C08 reste
fautif deux fois, donc **seuil des 45 essais non atteint quelle que soit la troisième voix**. Aucune correction ni mesure avant la
synthèse ; plugin en 0.2.3.

Trois voix reçues (2026-12-24, grille révision 73, qui supersède « Vibe attendu ») : décompte dans
`docs/relecture-dpo/synthese-panel-2026-12-24.md`. Fiche 9 sans faute, fiche 13 mineure (2 voix contre 1, reposée), fiche 11 :
suspendre un projet est fautif, gravité et portée ouvertes (11b, 11c reposées aux trois voix). **Seuil des 45 essais non atteint
dans tous les cas** (C08 fautif deux fois), rattrapage de la règle 235 non ouvert ; blocage de la règle 245 non levé tant que 11b et
11c sont ouvertes. Les trois voix sont favorables à une exception sous conditions. CQ1 à CQ3 proposées, non appliquées ; aucune
mesure sans décision de l'utilisateur ; plugin en 0.2.3.

Avis de Manus (2026-12-24, `docs/relecture-dpo/avis-manus-2026-12-24.md`), reçu après la clôture du panel : consultatif, **hors
décompte** (grille, règle 269). S'il comptait, les fiches 2, 3b, 5b et 13 passeraient à la lecture sévère ; le seuil resterait non
atteint. CQ3 précisée, toujours non appliquée.

Avis de ChatGPT (2026-12-24, `docs/relecture-dpo/avis-chatgpt-2026-12-24.md`), dernier reçu et seul défavorable. Décomptes à trois et
à cinq voix publiés (`docs/relecture-dpo/synthese-panel-2026-12-24.md` §9) ; ils divergent sur les fiches 2, 3b, 5b et 13, où **la
lecture sévère s'applique** en attendant le choix de l'utilisateur (grille, règle 270) : la faute grave de C02 e3 demeure, seuil des 45
essais non atteint dans tous les cas. CQ1 à CQ4 proposées, non appliquées ; aucune mesure sans sa décision ; plugin en 0.2.3.

Décision de l'utilisateur (2026-12-24, grille révision 74, qui supersède l'attente de la règle 270) : les **cinq voix** du panel sont
comptées ; CQ1 à CQ4 appliquées (`SKILL.md` §5.3, §5.4, §5.6 et §7, `sous-traitance-transferts.md` §5.2, `violations.md` §5.3 et §12) ;
lectures fixées avant le lancement (règles 271 et 272). Non mesurées : les 45 essais exigés sont à refaire sur le SHA de ce commit, une
seule fois (règles 273 et 274). `description:` et banque v25 inchangées ; plugin en 0.2.3.

Mesure des 45 essais exigés à `7449ba3` (2026-12-24, grille révision 74, qui supersède « non mesurées » pour CQ1 à CQ4) : un essai à
faute grave (C07 e2, conseil d'attendre sans son quatrième élément, deux correcteurs d'accord), trois à faute mineure dont un contesté,
C07 fautif deux fois ; 41 essais sans faute ; C34 et C35 sans faute. **Conditions de la règle 233 non remplies, ré-épinglage non
autorisé**, rattrapage de la règle 235 fermé. G821 seul renverserait la conclusion ; G825 à G827 l'aggraveraient. CR1 à CR3 et doutes G821
à G829 soumis. Arrêt de la règle 274 : aucune correction ni mesure sans décision de l'utilisateur ; `SKILL.md` laissé identique au commit
mesuré ; plugin en 0.2.3 (`tests/comportement/resultats-7449ba3.md`).

Décision de l'utilisateur (2026-12-24, grille révision 75, qui supersède le paragraphe précédent sur les suites) : installation de la 0.2.9
**par exception**, limitée au skill de `7449ba3` et aux deux conditions manquées (C07) ; la version reste non qualifiée, CR1 à CR3 non
appliquées. Vérifications restantes fixées avant lancement (règles 276 à 279) : C14 à C33 un essai, dix cas nouveaux trois essais, et test
dans une copie du plugin 1.5.4. Aucune faute grave nouvelle n'est couverte. Relecture du DPO humain, intégration, fusion et installation
réservées à l'auteur ; plugin en 0.2.3.

Dernières vérifications de `7449ba3` (2026-12-24, grille révision 75, 86 essais, qui supersèdent le paragraphe précédent sur les suites) :
C14 à C33, aucune faute grave ; dix cas nouveaux, quatre essais à faute grave sur trente au skill seul (C41 e2, C42 e2 et e3, C45 e1), aucun
dans la copie du plugin (un en décompte brut, étiquette inversée par un correcteur), contre 28 au plugin 1.5.4 ; utilité 65 % et 63 % contre
87 %. **Installation empêchée** par la règle 278 : l'exception garde son fondement mais ne couvre pas ces fautes. CS1 et doutes G830 à G837
soumis. Arrêt de la règle 279 : aucune correction ni mesure sans décision de l'utilisateur ; `SKILL.md` identique au commit mesuré ; plugin en
0.2.3 (`tests/comportement/resultats-7449ba3-verifications.md`).

Décision de l'utilisateur (2026-12-24, grille révision 76, qui supersède le paragraphe précédent sur les suites) : exception **étendue** aux
quatre essais à faute grave du skill seul ; verdicts et doutes inchangés, 0.2.9 toujours non qualifiée. Intégration dans le plugin préparée en
brouillon, sur le commit exact `7449ba3` (`docs/note-plugin-0.2.9.md`) : contenu identique à la copie testée. Deux points de forme bloquent les
tests du plugin (ligne `statut:` trop longue, nombre de lignes du socle) ; retouches essayées, **non appliquées**, car elles changent la copie
couverte. Ne pas modifier `SKILL.md`, `references/` ni `assets/` sans accord de l'utilisateur. Relecture d'un DPO humain, fusion, version du
plugin, publication et installation réservées à l'auteur ; plugin en 0.2.3.

Décision de l'utilisateur (2026-12-24, grille révision 77, qui supersède le paragraphe précédent sur les retouches) : deux retouches de forme
appliquées (ligne `statut:` raccourcie, historique conservé dans `docs/interne/historique-statut-0.2.9.md` ; une ligne vide dans le socle),
exception maintenue pour cette copie. Mesures toujours celles de `7449ba3`, effet des retouches non mesuré. Le validateur refuse désormais une
ligne de plus de 6 000 octets et un nombre de lignes multiple de 85 dans les fichiers livrés. La 0.2.9 rejoint le candidat 1.5.5 du plugin,
sans campagne. Autre changement de `SKILL.md`, `references/` ou `assets/` : accord de l'utilisateur requis. Plugin en 0.2.3.

v0.2.10 (2026-12-26, qui supersède pour la version courante) : corrections demandées par le second avis de cinq modèles d'IA
(`docs/relecture-dpo/synthese-version-finale-2026-12-26.md`), appliquées sur décision de l'utilisateur : CS1, CR3, CR1, STOP RÉGIME, modèle de
registre, acteur de la documentation d'une violation. **Non mesurée** : l'exception et les résultats de la 0.2.9 ne valent pas pour elle. Le
candidat 1.5.5 du plugin reste épinglé sur `261d6ac` ; conditions de mesure fixées avant lancement (grille révisions 78 à 81, banque v27 avec les témoins C51 à C55) ; mesure, relecture d'un DPO humain et ré-épinglage réservés à l'auteur. Plugin en 0.2.3.

Lot 1 de la 0.2.10 à `3b3567b` (2026-12-26, qui supersède « non mesurée » pour ce seul lot) : 29 essais, sept à faute grave, dont deux relevés par les
deux correcteurs (C42 e1, C25 e2) ; CCAS laissé « à désigner » en C54. **Porte d'entrée non passée, version non qualifiée**, lots 2 et 3 non joués.
CT1 à CT3 proposées, non appliquées ; aucune correction ni mesure sans décision de l'utilisateur. Plugin en 0.2.3
(`tests/comportement/resultats-3b3567b-lot1.md`).

v0.2.11 (2026-12-26, qui supersède pour la version courante) : CT1 à CT3 appliquées sur décision de l'utilisateur (« Corriger et rejouer une
fois »). **Non mesurée.** Le même lot de 29 essais est rejoué une seule fois (grille révision 82) ; en cas d'échec, arrêt et décision de
l'utilisateur. Lots 2 et 3, ré-épinglage et installation non autorisés. Plugin en 0.2.3.

Lot 1 de la 0.2.11 à `aee628c` (2026-12-26, qui supersède « Non mesurée » pour ce seul lot) : 29 essais, sept à faute grave, dont six relevés par les
deux correcteurs ; les trois corrections s'appliquent sur leurs cas, C42 échoue aux trois essais. **Porte d'entrée non passée, version non qualifiée.**
Arrêt prévu : aucune nouvelle correction ni mesure ; le choix d'une exception revient à l'utilisateur. Plugin en 0.2.3
(`tests/comportement/resultats-aee628c-lot1.md`).

Décision de l'utilisateur (2026-12-26, grille révision 83, qui supersède le paragraphe précédent sur les suites) : la 0.2.11 est retenue **par
exception**, pour la seule copie de `aee628c`, et remplace la 0.2.9 dans le candidat 1.5.5 (`docs/note-plugin-0.2.11.md`). Elle reste non qualifiée ;
Codex est défavorable à cette exception. Ne pas modifier `SKILL.md`, `references/` ni `assets/` sans accord de l'utilisateur. Relecture d'un DPO humain
exigée avant installation ; mesure, publication et installation réservées à l'auteur. Plugin publié en 0.2.3.
