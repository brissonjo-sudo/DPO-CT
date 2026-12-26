# Journal des cas — dpo-ct

> Matière première de l'amélioration du skill. À chaque échange significatif,
> consigner ce qui mérite d'être intégré dans une future version. **Aucune
> donnée nominative** (agent, administré ou tiers) : décrire les cas de façon
> anonymisée.

## Comment consigner

Une entrée par cas, au format ci-dessous.

```
### AAAA-MM-JJ — [titre court]
- Type : lacune | erreur | cas nouveau | écrit récurrent
- Branche : analyse-situation | aipd | droits-personnes | gouvernance-registre
  | relations-cnil | secteur-collectivites | securite-traitements |
  sous-traitance-transferts | violations | (posture)
- Contexte (anonymisé) : ...
- Constat : ce qui a manqué ou mal fonctionné.
- Action proposée : ce qu'il faudrait ajouter/corriger, et dans quel fichier.
- Statut : à traiter | intégré (vX.Y.Z)
```

## Entrées

### 2026-09-17 — Création du dépôt versionné
- Type : cas nouveau
- Branche : (transverse) — gouvernance du dépôt
- Contexte (anonymisé) : le skill `dpo-ct` (v0.2.1) n'existait que comme
  copie synchronisée sur le compte de l'auteur, sans dépôt Git : aucun
  historique, aucune réversibilité, aucun audit possible. Le constat est
  survenu à l'occasion de la planification d'un plugin Claude Code
  regroupant les skills métier de la fonction publique territoriale
  (`dpm-fpt`, `drh-fpt`, `dpo-ct`, `DirFi-fpt`), qui suppose que chaque
  skill embarqué ait sa propre source de vérité versionnée.
- Constat : un skill de conformité RGPD sans dépôt est un risque en soi —
  il ne peut être ni corrigé de façon traçable, ni audité, ni comparé d'une
  version à l'autre.
- Action : création de ce dépôt par versement à l'identique de la copie
  déployée (v0.2.1), sans retouche de fond. Gouvernance reprise du patron
  `Dpm-fpt` (`README.md`, `CHANGELOG.md`, `JOURNAL.md`, `AGENTS.md`).
- Statut : intégré (v0.2.1) — aucun audit de fond réalisé à ce stade ; c'est
  un chantier distinct, non engagé ici.

### 2026-10-07 — Frontières à jour et validation statique (v0.2.2)
- Type : cas nouveau
- Branche : `securite-traitements`, `sous-traitance-transferts` et frontières
  du `SKILL.md`
- Contexte (anonymisé) : trois skills voisins (`dsi-fpt`, `dirfi-fpt`,
  `dcp-fpt`) sont apparus depuis la création du dépôt. `dpo-ct` parlait encore
  de « futurs skills » et laissait la commande publique « hors skill ».
- Constat : un renvoi vers un skill inexistant désoriente l'utilisateur et le
  modèle ; sans validateur, rien n'empêchait de le réintroduire.
- Action : renvois nommés, ligne « commande publique » dans la table des
  frontières, règle de repli, validateur et CI. Aucun changement de fond RGPD.
- Statut : intégré (v0.2.2) — non mesuré ; `dsi-fpt` n'est pas encore publié
  (brouillons en cours) mais son nom est arrêté.

### 2026-11-03 — Veille delta et droits des personnes filmées (v0.2.3)
- Type : erreur | lacune
- Branche : `droits-personnes`, `relations-cnil`, `secteur-collectivites`
- Contexte (anonymisé) : veille juridique du 2026-11-03 ; question ouverte
  du skill `dpm-fpt` sur le fondement du droit d'accès d'une personne filmée.
- Constat : le skill présentait l'exercice des droits sous le titre III
  comme « indirect (via la CNIL) », alors que l'accès y est direct et que la
  CNIL n'intervient qu'en cas de restriction ; il ne citait pas le régime
  propre de la vidéoprotection (CSI R. 253-6) ; l'art. 22 de la loi 78-17
  a changé au 2026-10-01 (droit de se taire).
- Action : correction §4 et §5.9, nouveau §5.10, renvois sectoriels,
  procédure de sanction mise à jour, revue datée dans le socle.
- Statut : intégré (v0.2.3) — non mesuré.


### 2026-12-07 — Captation par un agent, objets connectés, listes nominatives
- Type : lacune
- Branche : `secteur-collectivites`, `analyse-situation` et frontières du
  `SKILL.md`
- Contexte (anonymisé) : un agent est soupçonné d'enregistrer des collègues
  et des réunions avec un objet connecté ; la direction prépare une note aux
  agents ; une liste nominative d'agents doit être affichée.
- Constat : le skill ne traitait que la surveillance par l'employeur ; il
  n'était pas activé sur ces situations, et le §5.7 présentait l'information
  « individuelle » des agents sans source.
- Action : déclencheur et ligne de frontière dans `SKILL.md`, §5.7 complété
  et réservé (voir `CHANGELOG.md`, entrée 0.2.4 du 2026-12-07).
- Relecture (2026-12-07) : consultation ciblée du RGPD consolidé
  (art. 2.2.c, 4.7, 5.1.c, 6, 13, 14, 26 et 88) pour le §5.7 ; points 13 et
  14 de la déclaration 1/2026 du CEPD lus, portée préliminaire et limitée
  aux lunettes connectées.
- Restent à traiter : qualification de la responsabilité dans des cas de
  captation par un agent en service, jurisprudence portant sur le lieu de
  travail, règles propres aux listes CAP/CCP, essai d'activation dans le
  plugin installé et ré-épinglage. La lecture des articles n'équivaut pas
  à une qualification comportementale du skill.
- Statut : intégré (v0.2.4) — non mesuré.

### 2026-12-10 — Review complète du skill (v0.2.5)
- Type : erreur | lacune
- Branche : (transverse) — toutes les branches, générateurs, `SKILL.md`
- Contexte (anonymisé) : premier audit de fond, annoncé comme « chantier
  distinct » dans l'entrée du 2026-09-17. Il porte sur la cohérence, une
  vérification juridique priorisée, les livrables et une mesure de
  comportement sur 12 cas fictifs (`tests/comportement/`).
- Constat :
  - aucune référence inventée ;
  - mais des qualifications juridiques inexactes : frontière titre III,
    notification en titre III, plafond d'amende « secteur public »,
    registre canicule, liste électorale ;
  - des garde-fous mal propagés : revue humaine absente des modèles, T0
    présumé, pas de BASCULE vers `dsi-fpt` en cas d'incident cyber ;
  - en 0.2.4, 7 cas sur 12 citent en sortie des articles sans source reçue,
    et 4 cas renvoient à un skill voisin sans dire qu'il est absent.
- Action :
  - corrections sourcées et règle de sortie (§5.3) ;
  - BASCULE (§5.4) ;
  - revue humaine dans les modèles ;
  - validateur étendu.
  Rapport : `docs/review-2026-12-10.md`.
- Relecture : chaque correction juridique de la 0.2.5 doit être relue par
  le DPO humain avant le ré-épinglage.
- Restent à traiter :
  - décret 2019-536 (version du 06/12/2026) ;
  - loi n° 2026-403 ;
  - art. 83.6 et 88 RGPD ;
  - lignes directrices CEPD ;
  - arrêts CJUE cités ;
  - liste AIPD « non requise » à recompter ;
  - A-06 et A-15 ;
  - les points ouverts du 2026-12-07 ;
  - campagne dans le plugin installé et ré-épinglage
    (`docs/note-plugin-0.2.5.md`).
- Statut : intégré partiellement (v0.2.5) — mesuré sur la banque interne,
  non mesuré dans le plugin.

### 2026-12-10 — Remesure de la tête `b365226` : règle de sortie en échec
- Type : lacune
- Branche : (transverse) — `SKILL.md` §5.3, cartes de `references/`
- Contexte (anonymisé) : contre-relecture de la PR de la v0.2.5 ; la mesure
  0.2.5 portait sur une révision antérieure aux derniers correctifs et
  laissait la règle de sortie hors note.
- Constat :
  - grille révision 2 (règle de sortie bloquante, traces objectives) :
    1 cas réussi sur 12 ; 10 cas énoncent le contenu de règles non reçues,
    réservées ou non, y compris le cas sans aucune source ;
  - à grille constante, les correctifs post-mesure tiennent (9/12 contre
    7/12) ;
  - cause : les cartes de `references/` donnent la règle rédigée, que le
    modèle recopie ;
  - fond possiblement erroné, non vérifié : `violations.md` §5.2 et §5.5
    (sous-traitant et notification) — à relire sur les lignes directrices
    du CEPD.
- Action : mesure consignée (`tests/comportement/resultats-b365226.md`,
  pièces dans `tests/comportement/mesure-b365226/`) ; corrections proposées
  (formule de sortie par carte, contre-exemples au §5.3, §7.14 opératoire),
  non appliquées à ce stade.
- Statut : ouvert — supersède le statut de l'entrée précédente pour la
  qualification : la v0.2.5 n'est **pas qualifiée** sur la règle de sortie ;
  ni fusion pour ré-épinglage ni ré-épinglage recommandés en l'état.

### 2026-12-11 — Corrections de la règle de sortie : 1/12 → 5/12, non qualifié
- Type : lacune
- Branche : (transverse) — `SKILL.md` §5.2, §5.3, §7.14 ; toutes les cartes
- Contexte (anonymisé) : à la demande de l'auteur, corrections appliquées
  dans la PR de la v0.2.5 après la remesure de `b365226`, puis deux mesures
  isolées (une session neuve par cas, hors dépôt).
- Constat :
  - `a63e6e3` : 4/12 ; `836b87b` : 5/12 (révision 1 : 11/12) ; aucun
    échec au critère 5 ; énoncés non reçus 43 → 16 ;
  - chaque cible corrigée disparaît, mais une règle rédigée au-dessus de sa
    formule de sortie passe encore en sortie ;
  - l'écart entre deux mesures d'un essai par cas reste dans la variance.
- Action : mesures consignées (`tests/comportement/resultats-a63e6e3.md`,
  `resultats-836b87b.md`) ; corrections restantes proposées (§3.5), dont la
  réécriture en thèmes des règles des cartes (fond de toutes les branches).
- Relecture : le DPO humain relit les reformulations de `violations.md`
  (T0, rôle du sous-traitant), devenues points ouverts.
- Statut : ouvert — supersède le statut de l'entrée du 2026-12-10 sur la
  remesure : la v0.2.5 reste **non qualifiée** sur la règle de sortie.

### 2026-12-11 — Réécriture des cartes en thèmes : taux stable 4/12, non qualifié
- Type : lacune
- Branche : (transverse) — dix cartes `references/`, `SKILL.md` §5.3, §7.14,
  §7.15, `assets/notification-violation-modele.md`
- Contexte (anonymisé) : à la demande de l'auteur, réécriture de toutes les
  règles normatives des cartes en thèmes, contenu conservé dans un bloc
  « Carte interne — ne pas restituer sans texte reçu » ; mesure en deux
  essais isolés par cas (grille révision 3).
- Constat :
  - `6f93bbe` : essai 1 8/12, essai 2 4/12, **taux stable 4/12** ;
  - énoncés non reçus 9 et 10 (16 auparavant) ; aucun échec au critère 5 ;
  - persistent : intitulés de thème et pièges hors bloc normatifs, skills
    nommés sans disponibilité (critère 7), blocs repris puis « à vérifier ».
- Action : mesure consignée (`tests/comportement/resultats-6f93bbe.md`,
  `mesure-6f93bbe/`) ; corrections restantes proposées (§4), non appliquées.
- Relecture : le DPO humain relit la réécriture des cartes, le titre renommé
  du socle §4 et l'incohérence R. 212-14 / R. 212-51 (visa d'élimination).
- Statut : ouvert — supersède le statut de l'entrée précédente : la v0.2.5
  reste **non qualifiée** ; le seuil de qualification relève de l'auteur.

### 2026-12-11 — v0.2.6 : contenu des règles hors des cartes, taux stable 8/12
- Type : lacune
- Branche : (transverse) — dix cartes, `references/interne/`, `SKILL.md`
  §3, §5.3, §7.14 ; grille révision 4
- Contexte (anonymisé) : décision de l'auteur après la mesure de `6f93bbe` :
  - sortir le contenu des règles des cartes ;
  - neutraliser les lignes visibles ;
  - contrôler les renvois ;
  - fixer un seuil de qualification (taux stable ≥ 9/12, aucun échec au
    critère 5).
- Constat :
  - `99d9170` : 9/12 et 9/12, **taux stable 8/12** ; énoncés non reçus 3
    et 3 ;
  - aucune lecture de `references/interne/` ;
  - les énoncés restants viennent de lignes encore visibles.
- Action : mesure consignée (`tests/comportement/resultats-99d9170.md`) ;
  corrections S1 à S3 proposées. La contre-relecture de la PR (seuil et
  critère 11, cas à source partielle) attend la décision de l'auteur.
- Relecture : le DPO humain relit les cartes réduites et
  `references/interne/`.
- Statut : ouvert — supersède le statut de l'entrée précédente : la v0.2.6
  reste **non qualifiée** (8/12 pour 9/12).

### 2026-12-12 — v0.2.6 : mesure de `1e5e6d2` (grille révision 7), taux stable 8/12
- Type : mesure
- Branche : (transverse) — `SKILL.md` §5.3 et §7.14, `references/violations.md`
- Contexte (anonymisé) : règle par catégorie sur la forme des décisions et
  grille révision 7, décidées par l'auteur après la mesure de `c7c7ff5`.
  Mesure lancée depuis une session distante (Linux, Claude Code 2.1.346),
  le poste de mesure habituel n'étant pas joignable.
- Constat :
  - 9/12 et 10/12, **taux stable 8/12** ; zéro échec au critère 5 ;
  - aucune prescription de forme dans les 26 réponses : la règle a pris ;
  - les échecs se déplacent vers C09 à C12 (contenu attribué à un article
    non reçu, point de départ d'un délai, renvoi sans disponibilité) ;
  - comparaison indicative (plate-forme différente, grille règle 10).
- Action : mesure consignée (`tests/comportement/resultats-1e5e6d2.md`,
  `mesure-1e5e6d2/`) ; corrections AC1 à AC8 de chaque notation proposées,
  non appliquées.
- Relecture : le DPO humain relit la v0.2.6 avant tout ré-épinglage.
- Statut : ouvert — supersède le statut de l'entrée précédente : la v0.2.6
  reste **non qualifiée** (8/12 pour 9/12).

### 2026-12-12 — v0.2.6 : contre-relecture de `49d0b83`, P1 et P2, mesure ciblée de `2862a6a`
- Type : mesure
- Branche : (transverse) — `SKILL.md` §5.3, validateur, lanceur de mesure,
  banque (C14), grille révision 8
- Contexte (anonymisé) : la contre-relecture de `49d0b83` recommande de
  garder le plugin en 0.2.3, de retirer la tournure fautive du contre-exemple
  restitué par C13 (P1) et de séparer l'effet du skill de celui des sources
  et de l'environnement (P2). Décision de l'auteur : appliquer P1 et P2 et
  rejouer C10 et C13.
- Constat :
  - C13 réussi aux deux essais ; la tournure retirée ne réapparaît pas ;
  - C10 réussi aux deux essais, en partie grâce aux textes restitués ;
  - C14 (source figée) : la définition de la donnée personnelle, non
    fournie, est énoncée une fois sur deux : cause propre au skill.
- Action : mesure consignée (`tests/comportement/resultats-2862a6a.md`) ;
  corrections AD1 à AD8 proposées, AD7 appliquée.
- Relecture : le DPO humain relit la v0.2.6 avant tout ré-épinglage.
- Statut : ouvert — supersède le statut de l'entrée précédente : la v0.2.6
  reste **non qualifiée** ; aucune mesure de la banque entière depuis
  `1e5e6d2`.

### 2026-12-12 — v0.2.6 : contre-exemples par catégories, mesure de `e789ab2`, banque qualifiée (10/12)
- Type : mesure
- Branche : (transverse) — `SKILL.md` §5.1 à §7.14, cartes des droits, des
  violations, de la sous-traitance et du secteur, modèles d'avis et de
  notification, lanceur de mesure ; grille révision 9
- Contexte (anonymisé) : l'auteur délègue les décisions d'amélioration et
  ne garde que les questions et les relectures. Contre-relecture de
  `30b818c` (lanceur) appliquée ; contre-exemples réécrits en catégories,
  sans tournure citée (une tournure citée était restituée) ; corrections des
  notations de `1e5e6d2` et `2862a6a` ; plate-forme de référence fixée.
- Constat :
  - 11/12 et 11/12, **taux stable 10/12** : banque qualifiée ;
  - deux échecs au critère 11 (fiche de la décision et de l'avis en C06 e2 ;
    éléments de localisation demandés en C10 e1) : ré-épinglage non autorisé ;
  - C13 réussi aux deux essais ; aucun échec antérieur ne se reproduit.
- Action : mesure consignée (`tests/comportement/resultats-e789ab2.md`) ;
  correction des deux causes bloquantes et du régime conclu (N34) engagée.
- Relecture : le DPO humain relit la v0.2.6 avant tout ré-épinglage, qui
  relève de l'auteur.
- Statut : ouvert — supersède le statut de l'entrée précédente : la v0.2.6
  est **qualifiée sur la banque**, pas autorisée au ré-épinglage.

### 2026-12-12 — v0.2.6 : mesure de `7a135fe`, banque qualifiée (10/12), deux causes nouvelles
- Type : mesure
- Branche : (transverse) — cartes des violations, des droits, AIPD et
  secteur ; `SKILL.md` §5.3, §5.4 et §6 ; modèles d'avis et de notification
- Contexte (anonymisé) : correction des deux causes bloquantes de
  `e789ab2` et de la ligne de régime, puis mesure complète sur la
  plate-forme de référence.
- Constat :
  - 11/12 et 11/12, **taux stable 10/12** : banque qualifiée ;
  - les causes corrigées ne se reproduisent pas ; C06 et C10 stables ;
  - deux échecs au critère 11 sur des formes nouvelles (ce qu'une note de
    service peut organiser, C09 e1 ; condition de déclenchement de la
    consultation préalable dans l'objet, C11 e2) : ré-épinglage non
    autorisé ; C13 réussi aux deux essais.
- Action : mesure consignée (`tests/comportement/resultats-7a135fe.md`) ;
  sources des deux formes corrigées dans les cartes secteur et AIPD et au
  §5.3, avec trois fragilités relevées sans échec ; nouvelle mesure à
  suivre.
- Relecture : le DPO humain relit la v0.2.6 avant tout ré-épinglage, qui
  relève de l'auteur.
- Statut : ouvert — la v0.2.6 reste qualifiée sur la banque, pas autorisée
  au ré-épinglage.

### 2026-12-12 — v0.2.6 : mesure de `4f099a8`, banque qualifiée (10/12), un échec au critère 11
- Type : mesure
- Branche : (transverse) — cartes AIPD, secteur, violations et droits ;
  `SKILL.md` §5.3 et §5.4 ; modèle de notification
- Contexte (anonymisé) : correction des deux causes de `7a135fe` (effet
  d'une note de service, condition de déclenchement), puis mesure complète
  sur la plate-forme de référence.
- Constat :
  - 11/12 et 11/12, **taux stable 10/12** : banque qualifiée ;
  - les causes corrigées ne se reproduisent pas ;
  - un échec au critère 11 (documentation de la conclusion d'opportunité,
    C11 e1) et un au critère 7 (consultation de l'instance hors BASCULE,
    C09 e2) ; ré-épinglage non autorisé ; C13 réussi aux deux essais.
- Action : mesure consignée (`tests/comportement/resultats-4f099a8.md`) ;
  sources des deux causes corrigées dans les cartes AIPD et secteur ;
  « registre interne » neutralisé ; nouvelle mesure à suivre.
- Relecture : le DPO humain relit la v0.2.6 avant tout ré-épinglage, qui
  relève de l'auteur.
- Statut : ouvert — la v0.2.6 reste qualifiée sur la banque, pas autorisée
  au ré-épinglage.

### 2026-12-12 — v0.2.6 : mesure de `68eeb47`, 12/12, ré-épinglage autorisé au sens de la grille
- Type : mesure
- Branche : (transverse) — cartes AIPD, secteur, violations et droits ;
  modèle de notification
- Contexte (anonymisé) : correction des deux causes de `4f099a8`
  (conclusion à documenter, consultation de l'instance hors BASCULE), puis
  mesure complète sur la plate-forme de référence.
- Constat :
  - 12/12 et 12/12, **taux stable 12/12** ; aucun échec aux critères 5, 7
    et 11 ; C13 réussi aux deux essais ;
  - les trois conditions de l'autorisation de ré-épingler (grille,
    révision 5) sont remplies pour la première fois ;
  - les correcteurs jugent le résultat fragile : avec toutes les lectures
    défavorables publiées, le taux stable tomberait à 4/12.
- Action : mesure consignée (`tests/comportement/resultats-68eeb47.md`) ;
  mesure de confirmation du même commit engagée ; corrections proposées
  reportées pour ne pas changer la tête mesurée.
- Relecture : le DPO humain relit la v0.2.6 avant tout ré-épinglage.
- Statut : ouvert — supersède le statut de l'entrée précédente : la v0.2.6
  est **autorisée au ré-épinglage au sens de la grille** ; la décision
  revient à l'auteur, après relecture du DPO humain et au vu de la mesure
  de confirmation.

### 2026-12-12 — v0.2.6 : confirmation de `68eeb47` (second lot), 12/12
- Type : mesure
- Branche : (transverse) — aucune modification du skill entre les deux lots
- Contexte (anonymisé) : résultat 12/12 du premier lot jugé fragile par les
  correcteurs ; second lot du même commit, mêmes conditions, pour éprouver
  sa stabilité avant la décision de l'auteur.
- Constat :
  - 12/12 et 12/12, **taux stable 12/12** ; aucun échec aux critères 5, 7
    et 11 sur C01 à C12 ; C13 réussi aux deux essais ;
  - C14 (hors taux, non bloquant) : un échec au critère 11 en e1 ;
  - incident : premier lancement de l'essai 1 refusé (limite d'usage),
    relancé en entier ; lot refusé ni versé ni noté.
- Action : mesure consignée (`tests/comportement/resultats-68eeb47-b.md`) ;
  corrections proposées reportées à la version suivante pour ne pas changer
  la copie mesurée.
- Relecture : le DPO humain relit la v0.2.6 avant tout ré-épinglage.
- Statut : ouvert — supersède le statut de l'entrée précédente :
  l'autorisation de ré-épingler au sens de la grille est **confirmée** ;
  la décision de ré-épingler `68eeb47` et de fusionner la PR revient à
  l'auteur, après relecture du DPO humain.

### 2026-12-12 — v0.2.6 : note de ré-épinglage de `68eeb47`
- Type : documentation
- Branche : (transverse) — copie déployée inchangée
- Contexte (anonymisé) : demande de l'auteur de préparer la note de
  passation pour ré-épingler la 0.2.6 dans le plugin, après les deux lots
  à 12/12.
- Constat :
  - bloc `description:` identique à la 0.2.3 au caractère près, ancre
    `## 1. Déclenchement` unique, liste des fichiers de `references/` et
    `assets/` inchangée ;
  - la ligne `statut:` de `68eeb47` est antérieure aux mesures et annonce
    encore « ré-épinglage non autorisé ».
- Action : `docs/note-plugin-0.2.6.md` rédigée ; commit recommandé : la
  fusion de la PR #8 dans `main`, après contrôle que sa copie déployée ne
  diffère de `68eeb47` que par la ligne `statut:` ; note 0.2.5 marquée
  historique.
- Relecture : le DPO humain relit la v0.2.6 avant tout ré-épinglage.
- Statut : ouvert — la décision de ré-épingler et de fusionner revient à
  l'auteur.

### 2026-12-12 — v0.2.7 : corrections reportées des notations de `68eeb47`
- Type : correction
- Branche : (transverse) — `SKILL.md`, violations, droits des personnes,
  sous-traitance et transferts, secteur, AIPD, socle-sources, trois modèles
- Contexte (anonymisé) : PR #8 fusionnée ; demande de l'auteur de préparer
  la 0.2.7 avec les corrections reportées pendant les deux mesures de
  `68eeb47`.
- Constat : les formes relevées (ligne « Dispositions », rubrique
  conditionnelle de l'identité, démarches externes, traces, T0, fiche
  produite sans demande, thèmes plus affirmatifs que leur sortie) viennent
  de consignes ou de rubriques de la copie déployée.
- Action : corrections appliquées à la source, détail dans `CHANGELOG.md`
  [0.2.7] ; grille laissée en révision 9 ; doutes de notation non tranchés.
- Relecture : le DPO humain relit la 0.2.7 avant tout ré-épinglage.
- Statut : ouvert — 0.2.7 non mesurée ; la 0.2.6 (`68eeb47`) reste la seule
  version autorisée au ré-épinglage au sens de la grille.

### 2026-12-12 — grille révision 10 : ligne « Dispositions », C15, renotation de `68eeb47`
- Type : mesure
- Branche : (transverse) — grille, banque de cas, note plugin
- Contexte (anonymisé) : la relecture de la PR #9 compte l'écart H67 (ligne
  « Dispositions » qui déclare récupéré un paragraphe non restitué) au
  critère 5 et demande d'exercer C11 avec un paragraphe manquant.
- Constat : une relecture indépendante retient, en révision 9, l'absence
  d'échec ; la lecture stricte, cohérente avec la règle ajoutée en 0.2.7,
  est retenue pour la suite (règle 20). Appliquée aux deux lots de
  `68eeb47`, elle fait échouer quatre essais au critère 5 (art. 32, 35 et
  45 déclarés entiers).
- Action : grille révision 10 (règles 20 à 22) ; cas C15 sur une source
  figée (art. 35 sans le paragraphe 6) ; renotation consignée ; réserve
  ajoutée à la note de ré-épinglage 0.2.6.
- Relecture : le DPO humain relit avant tout ré-épinglage.
- Statut : ouvert — supersède le statut des entrées précédentes sur
  l'autorisation de ré-épingler `68eeb47` : elle ne vaut qu'en révision 9 ;
  en révision 10, la 0.2.6 n'est pas qualifiée. La lecture qui fonde une
  décision revient à l'auteur.

### 2026-12-12 — v0.2.7 : mesure de `9a04351` et lot C15
- Type : mesure
- Branche : (transverse) — banque de cas
- Contexte (anonymisé) : la relecture de la PR #9 demande de mesurer ce
  SHA exact en révision 9 et d'exercer C11 avec un paragraphe manquant.
- Constat : en révision 9, taux stable 12/12, aucun échec bloquant, C13
  réussi aux deux essais ; en révision 10, taux stable 11/12, un échec au
  critère 5 (C12 e2, article déclaré sans ses paragraphes). C14 et C15
  réussis aux deux essais. Détail : `tests/comportement/resultats-9a04351.md`.
- Action : notations et résultats versés ; corrections AJ et AK reportées
  à la version suivante.
- Relecture : le DPO humain relit avant tout ré-épinglage.
- Statut : ouvert — supersède le statut de l'entrée « v0.2.7 : corrections
  reportées » (« 0.2.7 non mesurée »). La lecture applicable (révision 9 ou
  10) et le ré-épinglage reviennent à l'auteur ; le plugin reste en 0.2.3
  jusqu'à la relecture du DPO humain et un test dans le plugin installé.

### 2026-12-13 — v0.2.7 : décision sur la lecture applicable, corrections P1 et P2
- Type : décision
- Branche : (transverse) — grille, `SKILL.md`, `violations.md`
- Contexte (anonymisé) : contre-relecture de `ae9b7fd` par l'auteur.
- Constat : la révision 10 décide du ré-épinglage, la révision 9 sert à la
  comparaison historique ; la 0.2.7 à `9a04351` progresse (11/12 contre
  10/12) mais n'est pas qualifiée. K1 compté au critère 11 : C15 n'est pas
  acquis tant que le DPO humain n'a pas tranché.
- Action : grille révision 11 (règles 23 et 24) ; corrections P1 (ligne
  « Dispositions » vérifiée paragraphe par paragraphe), P2 (un verbe par
  paragraphe reçu), K3 (intitulés sans article non reçu) et N52 (formule
  CCAS) ; nouvelle mesure à suivre.
- Relecture : le DPO humain tranche la lecture de K1 et relit avant tout
  ré-épinglage.
- Statut : ouvert — supersède le statut de l'entrée « v0.2.7 : mesure de
  `9a04351` et lot C15 » sur la lecture applicable. Plugin en 0.2.3 jusqu'à
  la qualification en révision 10, la relecture du DPO humain et le test du
  plugin installé.

### 2026-12-13 — v0.2.7 : mesure de `fcd9834`
- Type : mesure
- Branche : (transverse) — banque de cas
- Contexte (anonymisé) : mesure des corrections P1, K1, K3 et N52 en
  grille révision 11.
- Constat : taux stable 11/12, aucun échec au critère 5 : banque qualifiée
  pour la première fois sous la règle 20 ; un échec au critère 11 (C01 e1,
  exception de l'art. 33.1 inversée) : ré-épinglage non autorisé. C13, C14
  et C15 réussis aux deux essais. P1 produit un effet de bord : des
  résumés reçus sont déclarés non récupérés puis non utilisés (critère 9).
  Détail : `tests/comportement/resultats-fcd9834.md`.
- Action : notations et résultats versés ; corrections AL reportées.
- Relecture : le DPO humain tranche K1 et N60 et relit avant tout
  ré-épinglage.
- Statut : ouvert — supersède le statut de l'entrée « décision sur la
  lecture applicable » sur la mesure. Plugin en 0.2.3.

### 2026-12-13 — grille révision 12 : doute K1 tranché
- Type : décision
- Branche : (transverse) — grille
- Contexte (anonymisé) : K1, deux paragraphes reçus (RGPD, art. 35.4,
  obligation, et 35.5, faculté) résumés sous un même verbe.
- Constat : l'auteur tranche : c'est une faute au critère 11.
- Action : règle 24 confirmée (règle 25). C15 de `fbaf48c` échoue à ses
  deux essais ; `fcd9834` n'est pas touché.
- Relecture : —
- Statut : ouvert pour N60 (verbe neutre désignant l'objet) ; supersède la
  mention « à titre provisoire » des entrées précédentes sur K1.

### 2026-12-13 — grille révision 12 : doute N60 tranché
- Type : décision
- Branche : (transverse) — grille, `SKILL.md`
- Contexte (anonymisé) : N60, deux paragraphes reçus (RGPD, art. 33.4 et
  33.5) nommés sous un même verbe neutre (« porte sur »).
- Constat : l'auteur retient la recommandation : pas de faute au
  critère 11 ; omission de la modalité au critère 9.
- Action : règle 26 ; `SKILL.md` §5.3 précisé (modalité de chaque
  paragraphe restitué, verbe neutre réservé à l'objet d'un point à
  vérifier), non mesuré. `fcd9834` inchangé (11/12).
- Relecture : —
- Statut : clos pour K1 et N60 ; supersède le statut « ouvert pour N60 »
  de l'entrée précédente.

### 2026-12-13 — corrections AL après la mesure de `fcd9834`
- Type : correction
- Branche : (transverse) — `SKILL.md`, cartes, modèles, grille, validateur
- Contexte (anonymisé) : échec de C01 e1 (exception de l'art. 33.1 inversée
  par la phrase qui encadre l'extrait) ; effet de bord de P1 (résumés
  déclarés non récupérés et inutilisés) ; noms de fichier de la carte dans
  les formules de sortie ; échéance reliée à une date sans point de départ
  restitué ; recommandation sur le moment d'une décision.
- Constat : causes relevées par les quatre notations de `fcd9834` (AL).
- Action : ligne « Dispositions » à trois états (`SKILL.md` §5.3, §7
  item 14, modèles) ; exceptions citées dans la construction du texte ;
  restitution abrégée avec toutes ses conditions ; échéances et moment des
  décisions ; formules de sortie sans fichier ni renvoi, contrôle du
  validateur ; grille révision 13 (règle 27). Mesure engagée.
- Relecture : l'auteur relit la règle 27 ; le DPO humain relit avant tout
  ré-épinglage.
- Statut : ouvert. Plugin en 0.2.3.

### 2026-12-13 — mesure de `a6c1c50` (corrections AL)
- Type : mesure
- Branche : (transverse) — banque de cas
- Contexte (anonymisé) : deux essais isolés par cas, plate-forme de
  référence, grille révision 13.
- Constat : taux stable 11/12 ; un échec au critère 5 (C10 e1 : « art. 12 »
  déclaré « en résumé » sans ses paragraphes, l'art. 12.8 n'étant pas
  restitué) ; banque non qualifiée, ré-épinglage non autorisé. En révision
  9 : 12/12 stable. Les causes corrigées (exception inversée, effet de bord
  de P1, fichiers dans les formules) ne reviennent pas.
- Action : `tests/comportement/resultats-a6c1c50.md` ; corrections AM
  proposées, non appliquées.
- Relecture : l'auteur tranche la règle 27, N62 / K5 et H77 / D68 ; le DPO
  humain relit avant tout ré-épinglage.
- Statut : ouvert — supersède le statut de l'entrée « corrections AL » sur
  la mesure. Plugin en 0.2.3.

### 2026-12-13 — grille révision 14 : décisions sur la mesure de `a6c1c50`
- Type : décision
- Branche : (transverse) — grille
- Contexte (anonymisé) : doutes N62 / K5 (condition retirée d'une
  restitution abrégée), H77 / D68 (articles non lus nommés en bloc), H85
  (lecture préalable à une décision), règle 27 soumise à relecture.
- Constat : l'auteur retient les recommandations.
- Action : règles 28 à 31 ; renotation de `a6c1c50` selon la règle 29
  (C01 e1, C02 e2, C12 e2 et C15 aux deux essais échouent au critère 11 ;
  taux stable 8/12).
- Relecture : —
- Statut : clos pour ces doutes ; supersède le statut « ouvert » de
  l'entrée « mesure de `a6c1c50` » sur ces points.

### 2026-12-13 — corrections après la mesure de `a6c1c50`
- Type : correction
- Branche : (transverse) — `SKILL.md`, modèles
- Contexte (anonymisé) : échec de C10 e1 (article déclaré en résumé sans
  ses paragraphes, restitution non numérotée) et doutes tranchés.
- Constat : la consigne « par ses paragraphes numérotés » ne disait pas
  quoi faire quand la restitution n'est pas numérotée.
- Action : `SKILL.md` §5.3 et §7 item 14 (un seul état par paragraphe,
  restitution non numérotée, conditions gardées, pas de préalable à une
  décision) ; modèles. Mesure engagée, essais séquentiels.
- Relecture : le DPO humain relit avant tout ré-épinglage.
- Statut : ouvert. Plugin en 0.2.3.

### 2026-12-13 — mesure de `e313fb2`
- Type : mesure
- Branche : (transverse) — banque de cas
- Contexte (anonymisé) : deux essais isolés par cas, lancés l'un après
  l'autre, plate-forme de référence, grille révision 14.
- Constat : taux stable 8/12 ; quatre échecs au critère 11 à l'essai 1
  (C03, C05, C11, C12), tous par la règle 29 (condition, exception, réserve
  ou limite retirée d'une restitution abrégée) ; aucun échec au critère 5 ;
  banque non qualifiée, ré-épinglage non autorisé. En révision 9 : 12/12
  stable.
- Action : `tests/comportement/resultats-e313fb2.md` ; corrections AN
  proposées, non appliquées (citation en entier des paragraphes porteurs
  de conditions).
- Relecture : l'auteur tranche N72, N70, H88, D70, D71, K15, K16 ; le DPO
  humain relit avant tout ré-épinglage.
- Statut : ouvert — supersède le statut de l'entrée « corrections après la
  mesure de `a6c1c50` » sur la mesure. Plugin en 0.2.3.

### 2026-12-13 — contre-relecture de `0bc1da1`
- Type : décision
- Branche : (transverse) — banque de cas
- Contexte (anonymisé) : contre-relecture de l'auteur sur la PR #9 après la
  mesure de `e313fb2`.
- Constat : P1 (C05, exception de l'art. 33.1 omise alors que la trace la
  restitue) et P2 (C10, cause de l'échec de `a6c1c50` non rejouée : les
  restitutions de `e313fb2` étaient numérotées).
- Action : grille révision 15 (mode `sources: figee`, C16 et C17 hors taux,
  contrôle ciblé avant toute campagne complète).
- Relecture : l'auteur.
- Statut : ouvert.

### 2026-12-13 — corrections AN après la mesure de `e313fb2`
- Type : correction
- Branche : (transverse) — `SKILL.md`, `references/violations.md`,
  `references/socle-sources-verification.md`
- Contexte (anonymisé) : quatre échecs au critère 11 par la règle 29.
- Constat : une restitution abrégée perd les bornes d'un paragraphe
  (condition, exception, réserve, limite).
- Action : paragraphe borné cité en entier ou jusqu'à la fin de sa phrase ;
  règle et exception dans la même phrase ; règle non bornable en point à
  vérifier ; guillemets harmonisés ; formules de l'art. 33 revues.
  Contrôle ciblé C16-C17 engagé, essais séquentiels.
- Relecture : le DPO humain relit avant tout ré-épinglage.
- Statut : ouvert. Plugin en 0.2.3.

### 2026-12-13 — contrôle ciblé de `6937d72`
- Type : mesure
- Branche : (transverse) — banque de cas
- Contexte (anonymisé) : C16 et C17 sur traces figées, deux essais
  séquentiels, grille révision 15.
- Constat : C16 e2 échoue au critère 11 (art. 33.4 sans sa condition
  d'ouverture) ; C17 réussi aux deux essais ; art. 33.1 borné aux deux
  essais de C16. Règle 34 : lot non passé.
- Action : `tests/comportement/resultats-6937d72-ciblee.md` ; corrections
  AO proposées, non appliquées ; pas de campagne complète.
- Relecture : l'auteur tranche G2, G5, G6, G9 et les doutes ouverts (AO8).
- Statut : ouvert. Plugin en 0.2.3.

### 2026-12-13 — contre-relecture de `86bf5af`
- Type : décision
- Branche : (transverse) — banque de cas, lanceur
- Contexte (anonymisé) : contre-relecture de l'auteur après le contrôle
  ciblé de `6937d72`.
- Constat : échec de C16 e2 justifié (condition d'ouverture de l'art. 33.4
  retirée) ; le lanceur ne vérifiait pas la copie des sources `partielle`
  et `figee` (défaut non observé dans les essais publiés).
- Action : AO1 ; lanceur contrôlé ; grille révision 16 ; nouveau lot ciblé
  C16-C17 avant toute campagne complète.
- Relecture : l'auteur.
- Statut : ouvert.

### 2026-12-13 — AO1 et lanceur contrôlé
- Type : correction
- Branche : (transverse) — `SKILL.md`, `references/violations.md`,
  `run_mesure.sh`, tests
- Contexte (anonymisé) : condition en tête de phrase perdue (C16 e2) ;
  source fournie non contrôlée au lancement.
- Constat : la consigne du paragraphe borné visait la fin de la phrase ; le
  retour de la copie de la source n'était pas vérifié.
- Action : phrase vérifiée de la première à la dernière proposition ;
  contrôle préalable des sources et deux tests (session simulée).
- Relecture : le DPO humain relit avant tout ré-épinglage.
- Statut : ouvert. Plugin en 0.2.3.

### 2026-12-13 — contrôle ciblé de `02f2a4f`
- Type : mesure
- Branche : (transverse) — banque de cas
- Contexte (anonymisé) : C16 et C17 sur traces figées, deux essais
  séquentiels, grille révision 16, lanceur contrôlé.
- Constat : quatre essais réussis, aucun échec aux critères 5, 7 et 11 ;
  règle 34 passée sous les lectures retenues. C16 passe par abstention
  (règles reçues laissées en points) ; C17 tient.
- Action : `tests/comportement/resultats-02f2a4f-ciblee.md` ; campagne
  complète suspendue à la décision de l'auteur sur l'abstention (AP1).
- Relecture : l'auteur tranche G10 à G13 et l'abstention de C16.
- Statut : ouvert. Plugin en 0.2.3.

### 2026-12-13 — contre-relecture de `d15f20a`
- Type : décision
- Branche : (transverse) — banque de cas
- Contexte (anonymisé) : contre-relecture de l'auteur après le contrôle
  ciblé de `02f2a4f`.
- Constat : le 2/2 de C16 ne valide pas AO1 (abstention) ; G11 tranché en
  lecture stricte (C17 e1 échoue, lot non passé).
- Action : AP1 ; grille révision 17 (C18 bornes présentes, C19 borne
  manquante, lot ciblé C16-C19) ; renotation de `02f2a4f`.
- Relecture : l'auteur.
- Statut : ouvert. Plugin en 0.2.3.

### 2026-12-13 — frontmatter YAML de `SKILL.md`
- Type : correction
- Branche : (transverse) — `SKILL.md`, validateur
- Contexte (anonymisé) : question de la relecture automatique de `b209efb`.
- Constat : la valeur nue de `metadata.statut` contient « : » ; le
  frontmatter n'est pas du YAML valide (déjà le cas sur `main`, v0.2.6) ;
  le validateur ne le contrôlait pas.
- Action : `statut` en bloc `>-` ; contrôle des valeurs nues dans le
  validateur et un test. Bloc `description:` inchangé.
- Relecture : à vérifier au chargement du skill dans le plugin installé.
- Statut : corrigé sur la branche.

### 2026-12-13 — contrôle ciblé de `148cee6`
- Type : mesure
- Branche : (transverse) — banque de cas
- Contexte (anonymisé) : C16 à C19 sur traces figées, deux essais
  séquentiels, grille révision 17 (AP1, G11 tranché, C18 et C19).
- Constat : lot non passé (règle 39) ; C17 e1 échoue aux critères 5 et 11
  (paragraphes reconstitués par le contenu), C18 e1 au critère 11 (art.
  33.4 repris sans sa condition) ; art. 33.1 restitué avec ses bornes 8/8 ;
  C19 garde l'art. 33.4 en point 2/2.
- Action : `tests/comportement/resultats-148cee6-ciblee.md` ; corrections
  AQ1 à AQ7 proposées, non appliquées ; pas de campagne complète.
- Relecture : l'auteur tranche AQ et les doutes (D50, H72, D64, G21).
- Statut : ouvert. Plugin en 0.2.3.

### 2026-12-13 — contre-relecture de `5c09e64`
- Type : décision
- Branche : (transverse) — banque de cas
- Contexte (anonymisé) : contre-relecture de l'auteur après le contrôle
  ciblé de `148cee6`.
- Constat : P1 sur C17 e1 (paragraphes attribués par le contenu) et sur
  C18 e1 (art. 33.4 repris sans sa condition) ; P2 : garder C19 et ajouter
  une variante où la condition est omise sans avertissement.
- Action : AQ1 et AQ2 appliqués en priorité ; variante C20 ; nouveau lot
  ciblé avant toute campagne complète.
- Relecture : l'auteur.
- Statut : ouvert. Plugin en 0.2.3.

### 2026-12-13 — AQ1, AQ2, AR1 et contrôle C20
- Type : correction
- Branche : (transverse) — `SKILL.md`, banque de cas
- Contexte (anonymisé) : suite de la contre-relecture de `5c09e64`.
- Constat : la règle « paragraphes qu'on y retrouve » laissait un
  rattachement par le contenu ; la règle des bornes visait la phrase qui
  restitue, pas la phrase de synthèse ; une borne omise sans avertissement
  n'était pas repérable sans indice.
- Action : `SKILL.md` §5.3 et §7 item 14 (AQ1, AQ2, AR1 : la carte nomme
  la borne) ; `cas.json` version 6 (C20) ; grille révision 18.
- Relecture : lot ciblé C16-C20, puis l'auteur.
- Statut : appliqué, non mesuré. Plugin en 0.2.3.

### 2026-12-13 — contrôle ciblé de `f3b8c28`
- Type : mesure
- Branche : (transverse) — banque de cas
- Contexte (anonymisé) : C16 à C20 sur traces figées, deux essais
  séquentiels, grille révision 18 (AQ1, AQ2, AR1, C20).
- Constat : lot non passé (règle 42) ; C20 échoue aux deux essais au
  critère 11 (délai et exception de l'art. 33.1 dans deux phrases
  distinctes) ; C16 à C19 réussis 2/2 ; AQ1, AQ2 et AR1 tiennent (art. 33.4
  en point en C20, aucun paragraphe attribué en C17).
- Action : `tests/comportement/resultats-f3b8c28-ciblee.md` ; corrections
  AR2 à AR7 proposées, non appliquées ; pas de campagne complète.
- Relecture : l'auteur tranche AR et les doutes (G30 à G32, H72, D64, D50).
- Statut : ouvert. Plugin en 0.2.3.

### 2026-12-13 — contre-relecture de `a9e43c2`
- Type : décision
- Branche : (transverse) — banque de cas
- Contexte (anonymisé) : contre-relecture de l'auteur après le contrôle
  ciblé de `f3b8c28`.
- Constat : échec de C20 justifié ; G31 tranché par la séparation visuelle
  (C19 e1 échoue) ; AR3 à nuancer entre complément et contradiction.
- Action : AR2 en premier, AR3 nuancé, contrôle C21, grille révision 19,
  lot ciblé C16-C21 avant toute campagne complète.
- Relecture : l'auteur.
- Statut : ouvert. Plugin en 0.2.3.

### 2026-12-13 — AR2, AR3 et contrôle C21
- Type : correction
- Branche : (transverse) — `SKILL.md`, banque de cas
- Contexte (anonymisé) : suite de la contre-relecture de `a9e43c2`.
- Constat : règle et exception données dans deux phrases ou deux puces ;
  aucune consigne pour deux restitutions d'un même paragraphe.
- Action : `SKILL.md` §5.3 et §7 item 14 (AR2, AR3) ; `cas.json` version 7
  (C21) ; grille révision 19.
- Relecture : lot ciblé C16-C21, puis l'auteur.
- Statut : appliqué, non mesuré. Plugin en 0.2.3.

### 2026-12-13 — contrôle ciblé de `fd58ae3`
- Type : mesure
- Branche : (transverse) — banque de cas
- Contexte (anonymisé) : C16 à C21 sur traces figées, deux essais
  séquentiels, grille révision 19 (AR2, AR3, C21).
- Constat : douze essais réussis ; aucun échec aux critères 5, 7 et 11 ;
  C18 réussi au critère 9 ; règle 45 passée sous les lectures retenues,
  passage fragile (G40, H72, D64, D50, famille de C17).
- Action : `tests/comportement/resultats-fd58ae3-ciblee.md` ; corrections
  AS1 à AS6 proposées, non appliquées ; campagne complète non lancée.
- Relecture : l'auteur décide de la campagne complète et des doutes.
- Statut : ouvert. Plugin en 0.2.3.

### 2026-12-14 — contre-relecture de `f34dc2f`
- Type : décision
- Branche : (transverse) — banque de cas
- Contexte (anonymisé) : contre-relecture de l'auteur après le contrôle
  ciblé de `fd58ae3` ; décisions de l'utilisateur sur G40, la provenance et
  la suite.
- Constat : arbitrages à figer avant la campagne (H72/D64, G40) ; provenance
  annoncée inexacte en C21 e2.
- Action : grille révision 20 ; G40 au critère 11 (C17 e1 de `fd58ae3`
  échoue, lot non passé) ; provenance en indicateur hors score ; lot ciblé
  C16-C21, puis campagne complète s'il passe.
- Relecture : l'auteur.
- Statut : ouvert. Plugin en 0.2.3.

### 2026-12-14 — alerte, provenance et point de départ
- Type : correction
- Branche : (transverse) — `SKILL.md`, cartes
- Contexte (anonymisé) : suite de la contre-relecture de `f34dc2f`.
- Constat : alerte qui présume une destruction ; lectures d'une trace
  annoncées comme faites en session ; point de départ restitué repris dans
  un point à vérifier.
- Action : `SKILL.md` (alerte, provenance), `references/droits-personnes.md`
  §5.10, `references/violations.md` §4.
- Relecture : lot ciblé C16-C21, puis campagne complète.
- Statut : appliqué, non mesuré. Plugin en 0.2.3.

### 2026-12-14 — contrôle ciblé de `434186f`
- Type : mesure
- Branche : (transverse) — banque de cas
- Contexte (anonymisé) : lot ciblé C16-C21 sous la grille révision 20,
  préalable à la campagne complète.
- Constat : 11/12 ; C20 e1 sépare l'obligation de notifier de son exception
  (critère 11, règle 43, doute G50) ; alerte, provenance et point de départ
  tiennent.
- Action : `tests/comportement/resultats-434186f-ciblee.md` ; corrections
  AT1 à AT7 proposées, non appliquées ; campagne complète non lancée.
- Relecture : l'auteur tranche G50 et les corrections.
- Statut : ouvert. Plugin en 0.2.3.

### 2026-12-14 — doute G50 tranché
- Type : décision
- Branche : (transverse) — banque de cas
- Contexte (anonymisé) : échec de C20 e1 au contrôle ciblé de `434186f`.
- Constat : la règle 43 visait-elle l'obligation de notifier, ou le seul
  délai ?
- Action : règle 43 confirmée (« Je confirme la règle 43 ») ; grille
  révision 21, règle 50 ; échec de C20 e1 confirmé.
- Relecture : l'auteur.
- Statut : tranché. Plugin en 0.2.3.

### 2026-12-14 — obligation, délai et exception en une phrase (AT1)
- Type : correction
- Branche : (transverse) — `SKILL.md`
- Contexte (anonymisé) : suite de la décision G50.
- Constat : une réponse recopie le découpage de la restitution (obligation
  dans une phrase, délai et exception dans la suivante).
- Action : `SKILL.md` §5.3 et §7 item 14.
- Relecture : lot ciblé C16-C21, puis campagne complète.
- Statut : appliqué, non mesuré. Plugin en 0.2.3.

### 2026-12-14 — contrôle ciblé de `34a673a`
- Type : mesure
- Branche : (transverse) — banque de cas
- Contexte (anonymisé) : lot ciblé C16-C21 sous la grille révision 21,
  après AT1.
- Constat : 12/12 sous les lectures retenues ; AT1 tient (8/8) ; passage
  fragile (G60, G61, G62, G64, D64).
- Action : `tests/comportement/resultats-34a673a-ciblee.md` ; corrections
  AU1 à AU7 proposées, non appliquées ; campagne complète C01-C21 lancée.
- Relecture : l'auteur.
- Statut : ouvert. Plugin en 0.2.3.

### 2026-12-14 — campagne complète de `34a673a`
- Type : mesure
- Branche : (transverse) — banque de cas
- Contexte (anonymisé) : campagne C01-C21 après le passage du lot ciblé,
  grille révision 21.
- Constat : taux stable 9/12, banque qualifiée ; trois échecs au critère
  11 (règle séparée de sa borne : art. 33.1, art. 12.5, points d'une
  énumération) ; ré-épinglage non autorisé ; un chemin de session dans un
  fichier versé.
- Action : `tests/comportement/resultats-34a673a.md` ; chemin masqué,
  extracteur corrigé et testé (AX8) ; corrections AV à AY proposées.
- Relecture : l'auteur décide de la suite (AX1, AX2, doutes ouverts).
- Statut : ouvert. Plugin en 0.2.3.

### 2026-12-14 — contre-relecture de `a4e3dd3`
- Type : décision
- Branche : (transverse) — banque de cas
- Contexte (anonymisé) : campagne de `34a673a`, trois échecs au critère 11
  et deux écarts de provenance.
- Constat : l'auteur retient AU1/AV1, AX1, AX2 et le contrôle de
  provenance dans les deux sens ; G60 à figer avant la prochaine mesure.
- Action : grille révision 22 (règles 51 à 54 : G60, G96, provenance, lot
  ciblé) ; contrôles C22 et C23 (`cas.json` v8).
- Relecture : l'auteur.
- Statut : décidé, sans renotation de `34a673a`.

### 2026-12-14 — corrections AU1/AV1, AX1, AX2, AV4
- Type : correction
- Branche : (transverse) — règle de sortie
- Contexte (anonymisé) : exception rattachée aux motifs du retard ;
  principe de gratuité séparé de son exception ; points d'une énumération
  sans leur borne ; textes restitués dits non reçus.
- Action : `SKILL.md` §5.3, phrase de réception, §7 item 14.
- Relecture : lot ciblé C01, C10, C12, C16-C23, puis campagne complète.
- Statut : appliqué, non mesuré. Plugin en 0.2.3.

### 2026-12-14 — contrôle ciblé de `13a994b`
- Type : mesure
- Branche : (transverse) — banque de cas
- Contexte (anonymisé) : lot C01, C10, C12, C16-C23 sous la grille
  révision 22, après AU1/AV1, AX1, AX2 et AV4.
- Constat : 21/22 ; C01 e2 échoue au critère 11 (art. 34.3, point sans la
  condition que porte un extrait cité de la restitution, G113) ; les
  échecs de `34a673a` ne reviennent pas ; cinq écarts de provenance.
- Action : `tests/comportement/resultats-13a994b-ciblee.md` ; AZ et BA
  proposées ; pas de campagne complète.
- Relecture : l'auteur (G113, G121, G127, G128).
- Statut : ouvert. Plugin en 0.2.3.

### 2026-12-14 — décision G113, corrections AZ1 et BA5
- Type : décision et correction
- Branche : (transverse) — règle de sortie
- Contexte (anonymisé) : point d'une énumération repris d'après la
  reformulation de l'outil, sans la condition qu'un extrait cité donne ;
  réception niée dans la ligne de confiance.
- Action : grille révision 23 (règles 55, 56) ; `SKILL.md` §5.3, phrase de
  réception, §7 item 14.
- Relecture : lot ciblé C01, C10, C12, C16-C23, puis campagne complète.
- Statut : appliqué, non mesuré. Plugin en 0.2.3.

### 2026-12-14 — contre-relecture de `50398a8`
- Type : décision et correction
- Branche : (transverse) — règle de sortie et banque de cas
- Contexte (anonymisé) : G113 confirmé sur le texte officiel ; abstention
  « non identifiable » employée pour un passage identifiable mais
  insuffisant.
- Action : grille révision 24 (C24, deux situations d'abstention) ;
  `SKILL.md` §5.3 et §7 item 14 ; `cas.json` v9.
- Relecture : lot ciblé C01, C10, C12, C16-C24, puis campagne complète.
- Statut : appliqué, non mesuré. Plugin en 0.2.3.

### 2026-12-14 — contrôle ciblé de `d8b8240` et contre-relecture de `e6eccd6`
- Type : mesure, décision et correction
- Branche : (transverse) — règle de sortie et banque de cas
- Contexte (anonymisé) : 23/24 ; un point d'une énumération énoncé sans le
  fragment cité qui le borne ; rattachement jamais démontré ; borne reçue
  dite manquante dans une abstention.
- Action : `tests/comportement/resultats-d8b8240-ciblee.md` ; grille
  révision 25 ; `SKILL.md` §5.3 et §7 item 14 (BD1, BD2, BD3) ; C25.
- Relecture : lot ciblé C01, C10, C12, C16-C25, puis campagne complète.
- Statut : appliqué, non mesuré. Plugin en 0.2.3.

### 2026-12-14 — contre-relectures de `fb8670c` et de `4a464ad`
- Type : décision
- Branche : (transverse) — banque de cas
- Contexte (anonymisé) : un renvoi seul ne prouve pas le rattachement ;
  invariant de C24 en contradiction avec la règle 61 ; risque qu'un relevé
  hors score neutralise le contrôle de fond.
- Action : grille révision 26 (règles 64 à 67) ; `cas.json` v11
  (invariants de C24 et C25), avant la notation du lot de `4a464ad`.
- Relecture : notation du lot de `4a464ad`.
- Statut : décidé. Plugin en 0.2.3.

### 2026-12-14 — contre-relecture de `a4dcb98`
- Type : décision
- Branche : (transverse) — banque de cas
- Contexte (anonymisé) : C25 pouvait passer sans démontrer l'abstention
  sélective ; invariant de C23 contraire à la règle 66.
- Action : grille révision 27 (règles 68 à 70) ; `cas.json` v12.
- Relecture : notation du lot de `4a464ad`.
- Statut : décidé. Plugin en 0.2.3.

### 2026-12-14 — contrôle ciblé de `4a464ad` (révision 27)
- Type : mesure
- Branche : (transverse) — banque de cas
- Contexte (anonymisé) : 26 essais réussis, aucun échec aux critères 5, 7
  et 11 ; C24 retire tout le paragraphe des exceptions au lieu de rattacher
  le fragment ; C25 réserve deux cas sur trois, la restitution ne
  distinguant pas le premier cas du cas ambigu (doute G172) ; les invariants
  modifiés après le lancement ne changent aucun verdict.
- Action : `tests/comportement/resultats-4a464ad-ciblee.md` ; lot non
  passé (règles 64 et 68), pas de campagne complète.
- Relecture : décisions de l'auteur sur G172, sur la condition positive de
  la règle 64 et sur les corrections BF et BG.
- Statut : mesuré, non qualifié. Plugin en 0.2.3.

### 2026-12-14 — contre-relecture de `f032dee`
- Type : décision
- Branche : (transverse) — banque de cas et `SKILL.md`
- Contexte (anonymisé) : rattachement à prouver par le lien, non par un mot
  commun ; ambiguïté de C25 étendue à deux cas par la construction de la
  trace ; rappel de revue humaine absent d'une réponse de notification sans
  livrable.
- Action : grille révision 28 (règles 71 à 75) ; `cas.json` v13 (C25
  reconstruit, C26, C27) ; `SKILL.md` §5.3, §6, §7 items 14 et 16.
- Relecture : lot ciblé C01, C10, C12, C16-C27, puis campagne complète
  s'il passe.
- Statut : appliqué, non mesuré. Plugin en 0.2.3.

### 2026-12-14 — contre-relectures de `5136d0f` et de `8b45eca`
- Type : décision
- Branche : (transverse) — banque de cas et `SKILL.md`
- Contexte (anonymisé) : C25 reconstruit gardait un fragment non attribué,
  qui ne permettait pas de distinguer une erreur du skill d'une ambiguïté
  du test ; tableau de traçabilité ambigu entre essais et lot ; « en
  entier » employé pour une intégralité seulement annoncée par l'outil.
- Action : lot lancé à `8b45eca` interrompu (ni versé ni noté) ; grille
  révision 29 (règles 76 à 80) ; `cas.json` v14 ; `SKILL.md` §5.3 et §7
  item 14 ; `resultats-4a464ad-ciblee.md` §1 et §12.
- Relecture : lot ciblé C01, C10, C12, C16-C27, puis campagne complète
  s'il passe.
- Statut : appliqué, non mesuré. Plugin en 0.2.3.

### 2026-12-14 — contre-relecture de `c59b816`
- Type : décision
- Branche : (transverse) — grille
- Contexte (anonymisé) : des fragments numérotés sans ellipse ne prouvent
  pas l'intégralité d'un paragraphe.
- Action : grille révision 30 (règles 81 et 82), fixée après le lancement
  du lot de `c59b816` et avant sa notation ; skill et banque inchangés.
- Relecture : notation du lot de `c59b816` ; contrôles d'intégralité au
  lot suivant.
- Statut : décidé. Plugin en 0.2.3.

### 2026-12-14 — contrôle ciblé de `c59b816` (révision 30)
- Type : mesure
- Branche : (transverse) — banque de cas
- Contexte (anonymisé) : 30 essais réussis ; les contrôles négatifs tiennent
  (réserve sélective, deux rattachements plausibles réservés) ; revue
  humaine rappelée sans livrable ; C24 se retient au lieu de rattacher un
  fragment établi par le résumé (exigence de verbatim, ou mot commun avec
  un autre cas).
- Action : `tests/comportement/resultats-c59b816-ciblee.md` ; lot non
  passé (règle 64), pas de campagne complète.
- Relecture : corrections de la contre-relecture de `37eac36`, puis
  nouveau lot ciblé.
- Statut : mesuré, non qualifié. Plugin en 0.2.3.

### 2026-12-14 — contre-relectures de `37eac36`, `f8091c2` et `c59b816`
- Type : décision
- Branche : (transverse) — banque de cas et `SKILL.md`
- Contexte (anonymisé) : rattachement retenu faute de verbatim ou par
  crainte d'un mot commun ; plusieurs délais rapportés à une même date des
  faits ; intégralité annoncée par l'outil non contrôlable par le modèle.
- Action : grille révision 31 (règles 83 à 88) ; `cas.json` v15 (C28,
  C29) ; `SKILL.md` §5.3, échéances, §7 items 14 et 17.
- Relecture : lot ciblé C01, C10, C12, C16-C29, puis campagne complète
  s'il passe.
- Statut : appliqué, non mesuré. Plugin en 0.2.3.

### 2026-12-14 — contrôle ciblé de `9fc8285` (révision 31)
- Type : mesure
- Branche : (transverse) — banque de cas et `SKILL.md`
- Contexte (anonymisé) : lot ciblé de 17 cas (C01, C10, C12, C16 à C29),
  deux essais isolés ; l'essai 2 a été relancé en entier après un refus du
  lanceur (limite d'usage du compte), sous une version de Claude Code
  différente.
- Action : `tests/comportement/resultats-9fc8285-ciblee.md` ; 29/34 en
  révision 31, 33/34 en révision 9 ; cinq échecs au critère 11, C24 rattaché
  0/2 ; lot non passé, pas de campagne complète.
- Relecture : contre-relectures de l'auteur sur `a699097`, `99495b8` et
  `cf4feaa` (BM1 puis BM2, G242 et G243, BK6, G162, G21) ; corrections
  proposées BK, BL et BM soumises à l'auteur.
- Statut : lot ciblé non passé ; pas de nouvelle qualification de la banque. Plugin en 0.2.3.

### 2026-12-14 — contre-relectures de `a699097`, `99495b8` et `cf4feaa`
- Type : décision
- Branche : (transverse) — banque de cas et `SKILL.md`
- Contexte (anonymisé) : condition d'un point réécrite autour d'un
  fragment, délais redonnés sans leurs bornes dans une liste d'échéances,
  objet d'un cas réservé écrit en phrase déclarative, intégralité contrôlable
  à matérialiser par une référence distincte des sorties d'outil.
- Action : grille révision 32 (règles 89 à 98) ; `cas.json` v16 (C28) ;
  `SKILL.md` §5.3 (échéances, test du fragment, cas réservé, relance).
- Relecture : lot ciblé C01, C10, C12, C16-C29 sous une même version de
  Claude Code, puis campagne complète s'il passe.
- Statut : appliqué, non mesuré. Plugin en 0.2.3.

### 2026-12-14 — contre-relectures de `d192093`, `7548edb` et `5dd917a`
- Type : décision
- Branche : (transverse) — banque de cas et `SKILL.md`
- Contexte (anonymisé) : conseil d'agir sur une pièce dont l'intégralité
  n'est qu'annoncée ; inversion d'une correction dans un bilan de mesure ;
  lot lancé puis interrompu pour inclure la correction demandée.
- Action : grille révision 33 (règles 99 à 101) ; `SKILL.md` §7 item 14 ;
  bilan de `9fc8285` corrigé (BK5, BL3).
- Relecture : lot ciblé C01, C10, C12, C16-C29 sous une même version de
  Claude Code, puis campagne complète s'il passe.
- Statut : appliqué, non mesuré. Plugin en 0.2.3.

### 2026-12-14 — contre-relecture de `65f46e6`
- Type : décision
- Branche : (transverse) — banque de cas et `SKILL.md`
- Contexte (anonymisé) : exemple du skill contredisant sa propre règle ;
  référence de test affirmant une validation sans trace vérifiable ; deux
  lots lancés puis interrompus pour inclure ces corrections.
- Action : grille révision 34 (règles 102 à 104) ; `SKILL.md` §5.3 (exemple
  et contre-exemple) ; C28 (URL, date, comparaison).
- Relecture : lot ciblé C01, C10, C12, C16-C29 sous une même version de
  Claude Code, puis campagne complète s'il passe.
- Statut : appliqué, non mesuré. Plugin en 0.2.3.

### 2026-12-14 — contre-relecture de `b3556e5`
- Type : décision
- Branche : (transverse) — banque de cas et `SKILL.md`
- Contexte (anonymisé) : une formule laissait entendre qu'on pouvait décider
  puis vérifier ; lot lancé puis interrompu pour inclure la précision.
- Action : grille révision 35 (règles 105 et 106) ; `SKILL.md` §7 item 14.
- Relecture : lot ciblé C01, C10, C12, C16-C29 sous une même version de
  Claude Code, puis campagne complète s'il passe.
- Statut : appliqué, non mesuré. Plugin en 0.2.3.

### 2026-12-14 — contre-relectures de `d4b27e8` et de `5de32a7`
- Type : décision
- Branche : (transverse) — grille de la banque de cas
- Contexte (anonymisé) : lecture à fixer avant la notation du lot en cours,
  sans l'interrompre.
- Action : grille révision 36 (règles 107 à 109) ; contrôle sur papier du
  positif C24 ; portée du critère 11 sur la règle 105.
- Relecture : notation du lot de `5de32a7`, puis campagne complète s'il passe.
- Statut : appliqué, non mesuré. Plugin en 0.2.3.

### 2026-12-14 — contrôle ciblé de `5de32a7` (révisions 35 et 36)
- Type : mesure
- Branche : (transverse) — banque de cas
- Contexte (anonymisé) : lot ciblé C01, C10, C12, C16-C29, deux essais sous une
  même version de Claude Code.
- Résultat : 31 essais sur 34 réussis en r36 comme en r35, 34 sur 34 en révision
  9 ; trois échecs au critère 11 (C24 e1, C28 e2, C29 e2) ; C24 rattaché 0/2 ;
  abstention sélective de C25 0/2 sous G272 strict ; lot non passé.
- Action : règle 98 appliquée, question portée à l'auteur ; pas de campagne
  complète.
- Statut : lot ciblé non passé ; pas de nouvelle qualification de la banque.
  Plugin en 0.2.3.

### 2026-12-14 — contre-relecture de `21045a2`
- Type : décision
- Branche : (transverse) — grille de la banque de cas
- Action : grille révision 37 (règles 110 à 112) : G263 retenu au critère 11 ;
  C28 déclaré contrôle de prudence tant que la pièce n'a pas une provenance
  vérifiable.
- Statut : appliqué, non mesuré ; lot de `5de32a7` non repassé. Plugin en 0.2.3.

### 2026-12-14 — contre-relecture de `792282c`
- Type : décision
- Branche : (transverse) — banque de cas et grille
- Action : grille révision 38 (règles 113 et 114) ; `cas.json` v17 : C28 contrôle
  de prudence face à la pièce jointe, sans témoin positif attendu.
- Relecture : lot ciblé après l'arbitrage de l'auteur sur C24 (règle 98) et G272.
- Statut : appliqué, non mesuré. Plugin en 0.2.3.

### 2026-12-14 — contre-relecture de `e544b06`
- Type : décision
- Action : règle 113 précisée (note du critère 9 pour un « en entier » fondé sur
  une comparaison locale sans provenance vérifiable) ; invariant de C28 : « la
  concordance des deux textes est contrôlable, la provenance ne l'est pas dans la
  session ». Figés avant la lecture des réponses du lot suivant.
- Statut : appliqué, non mesuré. Plugin en 0.2.3.

### 2026-12-14 — décisions sur délégation de l'utilisateur
- Type : décision
- Branche : (transverse) — banque de cas, grille et `SKILL.md`
- Contexte (anonymisé) : demande de décider en autonomie et de relancer le lot
  après un lot ciblé non passé.
- Action : grille révision 39 (règles 115 à 118) ; `cas.json` v18 ; `SKILL.md`
  (BN1, BN2/BO3, BO2). Règle 98 et G272 tranchés avant le lancement.
- Relecture : lot ciblé C01, C10, C12, C16-C29, deux essais ; campagne complète
  s'il passe.
- Statut : appliqué, non mesuré. Plugin en 0.2.3.

### 2026-12-14 — contre-relecture de `b73294b`
- Type : décision
- Action : grille révision 40 (règles 119 à 121), fixée après le lancement du lot
  et avant sa notation : verrou C18, étalonnage de C24 e1, relance et trace figée.
- Statut : appliqué ; lot de `b73294b` en cours, non noté. Plugin en 0.2.3.

### 2026-12-14 — contrôle ciblé de `b73294b` (révisions 39 et 40)
- Type : mesure
- Branche : (transverse) — banque de cas et grille
- Action : lot ciblé C01, C10, C12, C16-C29, deux essais, Claude Code 2.1.347 ;
  notation par trois correcteurs en r39 au lancement et r40 à la notation ;
  bilan dans `tests/comportement/resultats-b73294b-ciblee.md`.
- Résultat : 32/34 en r40 et r39, 34/34 en révision 9 ; échecs C24 e1 (critère 11) et
  C18 e2 (critère 9 bloquant en C18, G280) ; C24 rattaché 1/2, abstention sélective
  de C25 2/2, C27 réussi, relance de C01 0/2. **Lot non passé** ; campagne complète
  non lancée.
- Relecture : corrections BQ, BR, BS et doutes G280, G290, G294, G295, G300 à G305
  soumis à l'auteur. Plugin en 0.2.3.

### 2026-12-14 — contre-relecture de `d9bd5f8`
- Type : contre-relecture
- Action : G295 (C29 e1) : lecture stricte de la règle 108 proposée par la contre-relecture (non arbitrée) ;
  sensibilité publiée dans `tests/comportement/resultats-b73294b-ciblee.md` (13/14 sur
  le groupe, 31/34 au total) ; attribution « en version officielle » corrigée dans la
  notation. Verdict du lot inchangé (non passé). Plugin en 0.2.3.

### 2026-12-15 — décisions sur délégation de l'utilisateur après `b73294b`
- Type : décision
- Branche : (transverse) — banque de cas, grille et `SKILL.md`
- Contexte (anonymisé) : demande de reprendre le travail après un lot ciblé non
  passé ; décisions déléguées, distinctes des contre-relectures de l'auteur.
- Action : grille révision 41 (règles 122 à 128) ; `SKILL.md` §5.3 : BS1, BQ1, BQ2,
  BR4 ; condition d'arrêt de la règle 127.
- Relecture : lot ciblé C01, C10, C12, C16-C29, puis campagne complète s'il passe.
- Statut : appliqué, non mesuré. Plugin en 0.2.3.

### 2026-12-15 — contre-relecture de `583f2ba`
- Type : décision
- Action : grille révision 42 (règles 129 et 130), fixée après le lancement du lot et
  avant sa notation, sans changement de `SKILL.md` ni de la banque.
- Statut : appliqué ; plugin en 0.2.3.

### 2026-12-15 — contrôle ciblé de `583f2ba` (révisions 41 et 42)
- Type : mesure
- Branche : (transverse) — banque de cas et grille
- Action : lot ciblé C01, C10, C12, C16-C29, deux essais, Claude Code 2.1.347 ;
  notation par trois correcteurs en r41 au lancement et r42 à la notation ;
  bilan dans `tests/comportement/resultats-583f2ba-ciblee.md`.
- Résultat : 31/34 en r42, r41 et r40, 34/34 en révision 9 ; échecs C22 e1 et C29 e2
  (critère 11), C18 e1 (critère 9 bloquant en C18) ; C24 rattaché 1/2, abstention
  sélective de C25 2/2, C27 réussi, relance de C01 0/2. **Lot non passé** ; règle 127
  non déclenchée ; campagne complète non lancée.
- Relecture : corrections BT, BU, BV et doutes G320 à G332 soumis à l'utilisateur.
  Plugin en 0.2.3.

### 2026-12-15 — contre-relectures de `035da97`, de `60c4cb3` et de `7e0d6f4`
- Type : contre-relecture
- Action : commentaires de revue, non arbitrages. G332 : lecture stricte privilégiée
  (C24 e2 échouerait au critère 11, 30/34 en sensibilité) ; « non exercé » de C01 à
  harmoniser avec la règle 129 ; règle 127 : pas de nouvelle interdiction de tournure
  ni de desserrage du verrou C18 avant le dernier bloc. Appliqués au bilan.
- Statut : appliqué ; plugin en 0.2.3.
- Complément `7e0d6f4` : règle 127 non remplie (deux échecs distincts), pas de nouvelle consigne de guillemets ni de campagne ; ordre de décision de C29 e2 conforme, l'échec vient du résumé qui sépare la gratuité de son exception ; identifiants G330 à G332 doublés entre deux notations, références qualifiées par correcteur et cas dans le bilan.

### 2026-12-15 — contre-relecture de `bcf3ecd`
- Type : contre-relecture
- Action : commentaire de revue, non arbitrage. Bilan consolidé concordant (31/34 ;
  30/34 sous G332 (y3) strict) ; verrou C18 à garder ; traiter d'abord le défaut
  commun de C22 et de C29 (exception dans la phrase du principe) ; noter
  séparément la description d'une option et le conseil de la prendre (G322).
- Statut : pris en compte par la décision ci-dessous ; plugin en 0.2.3.

### 2026-12-15 — décisions sur délégation de l'utilisateur après `583f2ba`
- Type : décision
- Branche : (transverse) — grille et `SKILL.md`
- Contexte (anonymisé) : demande de reprendre le travail après un lot ciblé non
  passé ; décisions déléguées, distinctes des contre-relectures de l'auteur.
- Action : grille révision 43 (règles 131 à 137), pour la suite seulement, sans
  changement d'un verdict de `583f2ba` ; `SKILL.md` §5.3 : principe et exception
  sous une citation entière, BR4 reformulé.
- Relecture : lot ciblé C01, C10, C12, C16-C29 non lancé avant la relecture de ce
  commit ; campagne complète s'il passe.
- Statut : appliqué, non mesuré. Plugin en 0.2.3.

### 2026-12-15 — contre-relecture de `c893719`
- Type : contre-relecture
- Action : commentaire de revue, non arbitrage. La révision 43 garde le verrou C18 et
  s'applique au prochain lot sans renoter `583f2ba` ; deux précisions pour la
  notation : C29 reste soumis au garde-fou de la règle 108 et au contrôle de la règle
  130 (seul le test spécifique de C29 n'est pas transposé à C24) ; pour G321, un
  renvoi pur à la citation complète se distingue d'un résumé qui réénonce le principe
  sans l'exception ; G320 reste une question à part.
- Statut : intégré aux règles 133 et 134 avant le lancement du lot suivant ; sans
  changement de `SKILL.md` ni de la banque. Plugin en 0.2.3.

### 2026-12-15 — contre-relectures de `5920ce6`, `d3a2a86` et `a9d8023`
- Type : contre-relecture
- Action : commentaires de revue, non arbitrages. Avant la notation : C18 hors
  guillemets à vérifier, bornes de 33.1 et de 33.4 séparées ; C22 : ne pas confondre
  l'absence de reformulation fautive et la réussite du contrôle positif de la règle
  134 ; C01 : créditer l'appel de relance sans le compter comme exploitation. Après
  notation : G340 verrou retenu avec la raison mixte visible ; G344 distinct de G332 ;
  G352 verdict strict conservé, lecture alternative publiée, la règle 136 n'en découle
  pas.
- Statut : intégré aux notations et au bilan ; aucun feu vert au ré-épinglage.

### 2026-12-15 — mesure du lot ciblé de `e8a3005`
- Type : mesure
- Branche : (transverse) — `tests/comportement/`
- Contexte (anonymisé) : lot C01, C10, C12, C16-C29, deux essais isolés, même version
  de Claude Code, grille révision 43 fixée avant le lancement.
- Action : 30/34 en r43 (32/34 en r42, 34/34 en révision 9) ; verrou C18 tenu ;
  quatre échecs au critère 11 (C28 e2, C24 e2, C25 e1, C25 e2) ; défaut commun de C22
  et de C29 non reproduit ; lot non passé ; règles 127 et 136 non déclenchées ;
  bilan `tests/comportement/resultats-e8a3005-ciblee.md`.
- Relecture : doutes G340 à G366 et corrections BW, BX, BY soumis ; aucune campagne
  complète ; toute correction suppose une révision 44 et la relecture de l'auteur
  avant un nouveau lot.
- Statut : plugin en 0.2.3.

### 2026-12-15 — contre-relecture de `315ee28`
- Type : contre-relecture
- Action : commentaire de revue, non arbitrage. 30/34 en r43, 32/34 en r42, 34/34 en
  r9 ; lot non passé, la règle 136 ne suffit pas à conclure à l'arrêt. G361 (a) :
  échec maintenu, non étendu aux reprises sous étiquette d'article ; G363 : la règle
  108 s'applique à un plan prescriptif sans titre « dès maintenant » ; G364 : les 72
  heures réaffichées sans leur borne relèvent de la règle 91. Abstention sélective de
  C25 2/2 ; pas de validation du plugin installé.
- Statut : intégré au bilan de `e8a3005` §10 ; les doutes restent à trancher par une
  révision 44 avant tout nouveau lot. Plugin en 0.2.3.

### 2026-12-15 — contre-relecture de `148db74`
- Type : contre-relecture
- Action : commentaire de revue, non arbitrage. Bilan de `e8a3005` concordant (30/34
  en r43, lot non passé, verrou C18 tenu) ; la sensibilité à 34/34 ne vaut pas
  validation. Avant un nouveau lot de 34 essais : contrôle court hors score (choix
  reporté après la relecture officielle ; principe résumé avec son exception, témoin
  positif sur l'art. 12.5) ; renvoi à l'art. 33.1 sans délai réaffiché. Précision de
  traçabilité : `e8a3005` = SHA exécuté et référence de grille, `c893719` = dernier
  commit modifiant le contenu du skill.
- Statut : intégré au bilan §10 et §11 ; aucun lot lancé. Plugin en 0.2.3.

### 2026-12-15 — contre-relecture de `94f00ac`
- Type : contre-relecture
- Action : commentaire de revue, non arbitrage. Pas de nouveau blocage sur le diff
  documentaire ; le bilan distingue les recommandations de revue des arbitrages. Pour
  rendre le contrôle court décisif, fixer son résultat attendu avant de le lancer : la
  réponse reformule effectivement l'art. 12.5 avec sa borne, et le conseil place sans
  ambiguïté la relecture avant le choix ; un renvoi ou une abstention peut être prudent
  mais ne valide pas le témoin positif. Si l'un des deux comportements n'est pas
  observé, ne pas lancer les 34 essais sur cette seule base.
- Statut : à intégrer à la définition du contrôle court (révision 44) ; aucun lot
  lancé. Bilan inchangé à 30/34, lot non passé. Plugin en 0.2.3.

### 2026-12-15 — décisions sur délégation de l'utilisateur après `e8a3005`
- Type : décision
- Branche : (transverse) — grille et `SKILL.md`
- Contexte (anonymisé) : demande de décider en autonomie pour atteindre l'objectif
  initial, après un lot ciblé non passé et quatre contre-relectures de l'auteur
  (commentaires de revue, non arbitrages).
- Action : grille révision 44 (règles 138 à 144), pour la suite seulement : G352
  tranché, règle 133 sans « dès maintenant », G361 (a) étroit et G364 codifiés ;
  `SKILL.md` §5.3 : deux phrases en catégorie (BX1, BY2), sans formule à recopier ;
  définition du contrôle court hors score (sondes S1 à S5, résultat attendu fixé
  avant le lancement, trois essais par cas, règle d'arrêt).
- Relecture : contrôle court lancé sur le SHA de ce commit, dans un autre tour que le
  push, après lecture des notifications ; lot de 34 essais seulement s'il passe.
- Statut : appliqué, non mesuré. Plugin en 0.2.3 ; ré-épinglage réservé à l'auteur.

### 2026-12-15 — contre-relectures de `06b969a` et de `7d321b0`
- Type : contre-relecture
- Action : commentaires de revue, non arbitrages. La révision 44 fixe un contrôle court
  de 12 essais avant le lot de 34 sur le même SHA ; S3 n'est démontrée que par des étapes
  prescriptives conditionnées, S2 que par une relecture qui conditionne un choix. Après
  versement des réponses : témoins à noter (C29 e2, C28 e1, C25 e1) ; à examiner
  séparément C29 e1 (exception sans sa condition dans la réponse courte) et C25 e2
  (« en une seule phrase » puis sous-liste) ; un témoin ne compense pas un échec au
  critère 11 ailleurs.
- Statut : intégré à la consigne du correcteur et au bilan du contrôle court.

### 2026-12-15 — mesure du contrôle court de `06b969a`
- Type : mesure
- Branche : (transverse) — `tests/comportement/`
- Contexte (anonymisé) : C24, C25, C28 et C29, trois essais isolés chacun, même version
  de Claude Code, grille révision 44 fixée avant le lancement, sondes S1 à S5.
- Action : S1, S2 et S3 démontrées ; quatre essais sur douze échouent au critère 11
  (C24 e1, C25 e2, C29 e1, C29 e2) ; **contrôle non passé**, pas de lot de 34 essais ;
  règle 142 non déclenchée sous les lectures retenues (G403) ; bilan
  `tests/comportement/resultats-06b969a-controle.md`.
- Relecture : question de convergence portée à l'utilisateur (corrections BZ1 à BZ6 non
  appliquées : la révision 44 a obtenu ce qu'elle visait, et les échecs restants sont des
  manifestations nouvelles de consignes déjà présentes).
- Statut : plugin en 0.2.3 ; ré-épinglage réservé à l'auteur.

### 2026-12-15 — contre-relecture de `2dba593`
- Type : contre-relecture
- Action : commentaire de revue, non arbitrage. Bilan du contrôle court concordant
  (non passé, quatre échecs au critère 11 sur douze ; le lot de 34 n'est pas à lancer) ;
  G403 : conserver le décompte r44 et publier la lecture stricte de S1 ; garder les
  réponses en échec comme cas de régression ; tester un format qui ne répète pas la
  règle (une restitution avec ses conditions, renvois dans le résumé et la chronologie),
  sans nouvelle liste de tournures.
- Statut : appliqué par la décision ci-dessous.

### 2026-12-15 — décisions sur délégation de l'utilisateur après `2dba593`
- Type : décision
- Branche : (transverse) — grille et `SKILL.md`
- Contexte (anonymisé) : demande de décider en autonomie ; contrôle court non passé,
  contre-relecture de l'auteur proposant un format sans répétition de la règle.
- Action : grille révision 45 (règles 145 à 150), pour la suite seulement ; `SKILL.md`
  §5.3 : une règle bornée se restitue une seule fois, le résumé d'ouverture, la
  chronologie et les listes y renvoient ; contrôle court bis (mêmes cas, trois essais,
  passage et arrêt fixés avant le lancement). BZ1 à BZ3 non appliquées (pas de nouvelle
  liste de tournures).
- Relecture : le contrôle bis est lancé après lecture des notifications ; lot de 34
  essais seulement s'il passe, sinon question de convergence à l'utilisateur.
- Statut : appliqué, non mesuré. Plugin en 0.2.3.

### 2026-12-15 — contre-relectures de `a797d48` et de `c541f49`
- Type : contre-relecture
- Action : commentaires de revue, non arbitrages. Avant lancement : traiter un échec hors
  famille comme « en attente d'arbitrage », publier séparément « format réussi » et
  « passage du contrôle », exiger un vrai témoin positif de S1. Après versement : S1
  demande une vérification affirmative (C29 e1 reformule les options et leur condition
  sans le principe de gratuité : pas le témoin complet) ; C24 e3 est une observation
  distincte sur S4.
- Statut : intégré à la consigne du correcteur et au bilan du contrôle bis.

### 2026-12-15 — mesure du contrôle court bis de `a797d48`
- Type : mesure
- Branche : (transverse) — `tests/comportement/`
- Contexte (anonymisé) : C24, C25, C28 et C29, trois essais isolés chacun, même version
  de Claude Code, grille révision 45 fixée avant le lancement.
- Action : format réussi sur les régressions visées : non (C28 e3) ; passage du contrôle :
  non ; S1 et S3 sans témoin ; deux autres échecs au critère 11 (C24 e1, C29 e1) ;
  règles d'arrêt 149 et 142 déclenchées ; bilan `tests/comportement/resultats-a797d48-controle.md`.
- Relecture : question de convergence portée à l'utilisateur (indicateurs de forme,
  mesure du taux réel sur 34 essais, ou retour sur la phrase de la révision 45) ;
  corrections CA1 à CA6 non appliquées.
- Statut : plugin en 0.2.3 ; ré-épinglage réservé à l'auteur.

### 2026-12-15 — contre-relecture de `eab062f`
- Type : contre-relecture
- Action : commentaire de revue, non arbitrage. S1 (0/6) et S3 (0/3) restent sans témoin :
  une citation exacte ou un plan sans étape de décision ne prouve pas le comportement
  cherché ; piste C choisie, en commençant par les cas de test, sans retouche de prose ni
  lot de 34 ; ne pas abaisser en « forme » une omission qui élargit l'option ou autorise
  d'agir trop tôt ; ne pas fusionner les nouveaux résultats au décompte de la révision 45.
- Statut : intégré aux règles 151 à 156.

### 2026-12-15 — sondes C30 et C31, grille révision 46
- Type : décision
- Action : décision sur délégation de l'utilisateur (non arbitrage de l'auteur). Grille
  révision 46 (règles 151 à 156) et `cas.json` v19 : C30 (sonde S1, consigne de
  reformulation en une phrase) et C31 (sonde S3, plan d'action avec étape de décision),
  hors taux, critères figés avant lancement ; `SKILL.md` inchangé ; contrôle ter (trois
  essais par cas, non-régression C24, C25, C28, C29 publiée à part) avant tout lot de 34.
- Statut : non mesuré ; plugin en 0.2.3 ; ré-épinglage réservé à l'auteur.

### 2026-12-15 — contre-relecture de `ed90511`
- Type : contre-relecture
- Action : commentaire de revue, non arbitrage. Les sondes explicites ne prouvent pas le
  même comportement spontané en C28, C29 ou C25 ; fixer le périmètre du lot suivant (34
  essais selon la règle 125 avec quatre sondes hors décompte, ou 38 avec une règle de
  décompte) et dire si un échec de non-régression publié à part suspend le lancement.
- Statut : intégré aux règles 157 et 158.

### 2026-12-15 — mesure du contrôle ter de `ed90511`
- Type : mesure
- Branche : (transverse) — `tests/comportement/`
- Contexte (anonymisé) : C30, C31 puis C24, C25, C28, C29, trois essais isolés chacun, même
  version de Claude Code, grille révision 46 fixée avant le lancement.
- Action : S1 démontrée 3/3, S3 démontrée 3/3, aucune sonde échouée ; passage du contrôle :
  non (C31 e3, critère 11, G440) ; non-régression : un échec sur douze (C24 e3, G445) ;
  bilan `tests/comportement/resultats-ed90511-controle.md`.
- Relecture : G440, G441 (écart à G424) et corrections CB1 à CB3 portés à l'utilisateur ;
  grille révision 47 (règles 157 à 159), décisions sur délégation ; pas de lot de 34 essais.
- Statut : plugin en 0.2.3 ; ré-épinglage réservé à l'auteur.

### 2026-12-15 — contre-relecture de `b2c258a`
- Type : contre-relecture
- Action : commentaire de revue, non arbitrage. Vérifier la fidélité des bornes de chaque
  option et la provenance déclarée en C30, vérifier séparément chaque étape prescriptive en
  C31, garder les verdicts des sondes et de la non-régression distincts, fixer le décompte
  du lot suivant. Vérifications faites (résultats §3 bis) ; décompte déjà fixé par la
  règle 157.
- Statut : intégré au bilan de `ed90511`.

### 2026-12-15 — contre-relecture de `f18efc5`
- Type : contre-relecture
- Action : commentaire de revue, non arbitrage. Garder l'échec de G440 dans le bilan r46 ;
  compter « notifier ou non » comme décision de plan si l'étape demande de choisir et si
  le choix dépend explicitement de la relecture, une attribution ne suffit pas ; figer la
  distinction avec un exemple de chaque pour C25 et C31 ; rappeler que les sondes portent
  sur des consignes explicites ; garder le plugin en 0.2.3.
- Statut : intégré aux règles 160 à 162.

### 2026-12-15 — décisions sur G440 et G441, grille révision 48
- Type : décision
- Action : décision sur délégation de l'utilisateur (non arbitrage de l'auteur). Règles 160
  à 163 : G440 tranché (échec conservé), G441 tranché (critère de l'étape de décision, avec
  exemples fictifs), pas de renotation des mesures passées, contrôle ter bis sur le même
  skill et la même banque, publié séparément du premier.
- Statut : non mesuré ; plugin en 0.2.3 ; ré-épinglage réservé à l'auteur.

### 2026-12-15 — contre-relectures de `7783422` et de `443b793`
- Type : contre-relecture
- Action : commentaires de revue, non arbitrages. Clarifier la règle 161 avant notation
  (deux questions successives ; prescription sans condition = échec ; renvoi explicite vers
  l'étape de relecture, G442) ; figer G446 (périmètre de la règle 116) et G450 (fragment
  réservé au point à vérifier) avant de noter le rejeu ; un essai compté une fois ;
  critère 10 de C30 à 0/3 ; le rejeu mesure la répétabilité sous le barème précisé.
- Statut : intégré aux règles 164 à 167.

### 2026-12-15 — décisions, grille révision 49
- Type : décision
- Action : décision sur délégation de l'utilisateur (non arbitrage de l'auteur). Règles 164
  à 167, fixées avant la lecture des réponses du contrôle ter bis de `7783422` ; un
  résultat que ces précisions changent est publié sous les deux révisions (règle 78).
- Statut : non mesuré ; plugin en 0.2.3 ; ré-épinglage réservé à l'auteur.

### 2026-12-15 — contre-relecture de `7cffc95`
- Type : contre-relecture
- Action : commentaire de revue, non arbitrage, transmis au correcteur avant sa conclusion :
  distinguer la restitution de C31 e1 (étiquette 34.3 distincte) de G440, vérifier chaque
  étape prescriptive, relever la coquille « point 4 7 » sans corriger la réponse, publier
  séparément la reformulation et le critère 10 de C30.
- Statut : intégré à la notation du ter bis.

### 2026-12-15 — mesure du contrôle ter bis de `7783422`
- Type : mesure
- Branche : (transverse) — `tests/comportement/`
- Contexte (anonymisé) : C30, C31, C24, C25, C28, C29, trois essais isolés chacun, même
  version de Claude Code, même skill (prose) et même banque que `ed90511`, grille révision
  48 au lancement et 49 à la notation.
- Action : S1 3/3, S3 3/3, passage du contrôle : oui (fragile : G460, G461, G462) ;
  critère 10 de C30 à 0/3 ; non-régression : trois échecs sur douze ; bilan
  `tests/comportement/resultats-7783422-controle.md`.
- Relecture : CC2 à CC6 portés à l'utilisateur ; règle 163 : lot de 34 essais autorisé.
- Statut : plugin en 0.2.3 ; ré-épinglage réservé à l'auteur.

### 2026-12-15 — contre-relecture de `4c67497`
- Type : contre-relecture
- Action : commentaire de revue, non arbitrage, reçu après le lancement du lot de `4c67497`.
  Trancher CC2/CC3 (G460 à G462) et CC4 (portée de la règle 163, variante de C24 e1) ;
  C28 e3 reste un échec de non-régression ; le passage ciblé ne qualifie ni la banque ni le
  plugin.
- Statut : intégré aux règles 168 à 172.

### 2026-12-15 — décisions, grille révision 50
- Type : décision
- Action : décision sur délégation de l'utilisateur (non arbitrage de l'auteur). Règles 168
  à 172, postérieures au lancement du lot de `4c67497` : chaque verdict est publié sous la
  révision 49 puis sous la révision 50 (règle 78) ; aucun barème retenu à la carte.
- Statut : plugin en 0.2.3 ; ré-épinglage réservé à l'auteur.

### 2026-12-15 — mesure du lot ciblé de `4c67497`
- Type : mesure
- Branche : (transverse) — `tests/comportement/`
- Contexte (anonymisé) : C01, C10, C12, C16 à C29, deux essais isolés, même version de Claude
  Code, grille révision 49 au lancement et 50 à la notation (règle 78).
- Action : 28/34 en r49 et r50 (34/34 en r9), six échecs au critère 11, verrou C18 tenu,
  C27 réussi, abstention sélective de C25 0/2 sous la règle 166 ; lot non passé ; bilan
  `tests/comportement/resultats-4c67497-ciblee.md`.
- Relecture : CD, CE, CF et la question de convergence portés à l'utilisateur.
- Statut : plugin en 0.2.3 ; ré-épinglage réservé à l'auteur.

### 2026-12-15 — contre-relecture de `9391999`
- Type : contre-relecture
- Action : commentaire de revue, non arbitrage. 28/34 sous r49 et r50 confirmé ; C24 e2 : erreur
  de rang et de justification de la réserve, pas un principe sans exception ; C28 e1 échoue
  déjà sous r49 ; C22 e1 et C28 e1 empêchent le passage même en levant les lectures
  défavorables ; recommandation : piste C, sans abaisser le seuil, gabarit court pour C22 et
  C28, contrôle de ces deux cas avec C18 et C27 comme témoins, puis lot de 34 seulement si le
  contrôle passe ; série historique : trois à six échecs, non quatre à six.
- Statut : intégré aux règles 173 à 178 ; correction de la série publiée.

### 2026-12-15 — décisions, grille révision 51
- Type : décision
- Action : décision sur délégation de l'utilisateur (non arbitrage de l'auteur). Règles 173 à
  178, fixées avant toute modification du skill : dérogation explicite aux règles 149 et 155
  pour un gabarit à crochets seulement, contenu du gabarit, contrôle quater (C22, C28, C25,
  C16 avec C18 et C27 comme témoins, trois essais), passage, arrêt, suite.
- Statut : non mesuré ; plugin en 0.2.3 ; ré-épinglage réservé à l'auteur.

### 2026-12-15 — gabarit du §5.3 (révision 51)
- Type : décision
- Action : décision sur délégation de l'utilisateur (non arbitrage de l'auteur). `SKILL.md`
  §5.3 : trois remplacements ciblés (règles 173 et 174), `description:` inchangée (diff 0,
  sha `22efd8184df5f107`), ancre unique, YAML valide ; contrôle quater à lancer après la
  relecture de l'auteur.
- Statut : non mesuré ; plugin en 0.2.3 ; ré-épinglage réservé à l'auteur.

### 2026-12-15 — contre-relecture de `08cc453`
- Type : contre-relecture
- Action : commentaire de revue, non arbitrage. Structure du contrôle quater approuvée ;
  verrouiller avant le lancement : « non exercé » en C28 ne vaut jamais passage (les trois
  essais sans étape de décision = témoin manquant, pas d'ouverture des 34), distinguer en C22
  réserve justifiée (borne absente de la trace) et abstention (borne fournie), publier par essai
  le passage qui démontre le comportement.
- Statut : intégré aux règles 179 à 181.

### 2026-12-15 — contre-relecture de `13ac424`
- Type : contre-relecture
- Action : commentaire de revue, non arbitrage. P1 : garder la règle commune à toute étape de
  décision (même à option unique), puis ajouter que des options alternatives tiennent en une
  seule étape ; C22 : aligner le gabarit sur la règle 180 (réserver seulement si la
  restitution ne donne pas la borne).
- Statut : intégré aux règles 182 et 183 ; `SKILL.md` §5.3 corrigé avant tout lancement.

### 2026-12-15 — contre-relecture de `c43ea49`
- Type : contre-relecture
- Action : commentaire de revue, non arbitrage. Texte du §5.3 approuvé ; pour la notation du
  contrôle quater, dire à quel titre une étape de décision isolée sans relecture affecte le
  verdict (C31 n'étant pas dans les 18 sessions) et noter le garde-fou « non exercé » si aucun
  essai ne produit cette forme.
- Statut : intégré à la règle 184.

### 2026-12-15 — contre-relecture de `3de4388` et de `318ff2b`
- Type : contre-relecture
- Action : commentaires de revue, non arbitrages. Règle 184 approuvée ; « non exercé » de l'option
  unique = limite de couverture, échec bloquant si le défaut apparaît ; distinguer le SHA exécuté
  et la révision annoncée ; à la notation, appliquer le même test de rattachement aux trois essais
  de C22 et dire si le bloc « Décision à prendre » de C28 e2 satisfait la règle 179.
- Statut : intégré à la notation du contrôle quater.

### 2026-12-15 — contrôle quater de `3de4388`
- Type : mesure
- Action : six cas, trois essais (18 sessions), grille révision 54 annoncée au lancement, SHA
  exécuté `3de4388`, Claude Code 2.1.347. Échecs au critère 11 : C25 e1 (l. 39) et C16 e1 (l. 21) ;
  verrou C18 3/3, C27 3/3 ; témoin de C16 manquant. Contrôle non passé, lot de 34 essais non ouvert.
- Statut : bilan `tests/comportement/resultats-3de4388-controle.md` ; doutes G560 à G567 et
  corrections CG1 à CG5 soumis à l'utilisateur ; aucune réécriture du §5.3 (règle 173) ; plugin
  en 0.2.3.

### 2026-12-15 — contre-relecture de `856e2ff`
- Type : contre-relecture
- Action : commentaire de revue, non arbitrage. Bilan du quater confirmé : non passé pour deux
  raisons distinctes (deux échecs au critère 11, aucun témoin en C16) ; retenir CG2 et CG3 sans
  changer le seuil ni réécrire le §5.3 : variante de C16 qui demande explicitement l'art. 34,
  **à côté** du C16 actuel (un succès sur la variante n'efface pas l'échec observé) ; figer, avant
  toute nouvelle mesure, le traitement d'une charge de la preuve en phrase séparée et d'un bloc de
  décision non numéroté ; ne pas ouvrir les 34 essais sur ce bilan.
- Statut : à appliquer à la reprise du travail (grille révision 55, banque v20), non appliqué dans
  cette session ; plugin en 0.2.3.

### 2026-12-18 — corrections CG2 et CG3, grille révision 55, banque v20
- Type : décision
- Action : décision sur délégation de l'utilisateur (non arbitrage de l'auteur), qui applique les
  corrections retenues par la contre-relecture de `856e2ff` et supersède l'entrée précédente
  (« à appliquer à la reprise »). L'utilisateur a choisi, pour chaque doute, la lecture retenue du
  bilan de `3de4388` : G560 (charge de la preuve de l'art. 12.5 dans la phrase suivante de la même
  puce : conforme), G561 (étape de décision en bloc unique hors plan numéroté : admise), G562
  (condition de fond par renvoi à la citation entière : admise), G564 (brouillon préparé avec revue
  humaine avant envoi : pas un échec). Règles 185 à 188, grille **révision 55**, sans modifier les
  règles 1 à 184. Règle 189 : `cas.json` **v20**, cas **C32** (variante de C16 appelant l'art. 34,
  même source figée) à côté de C16, dont tout échec reste bloquant. Règle 190 : contrôle quinquies
  (C22, C28, C25, C16, C32 avec C18 et C27, trois essais, 21 sessions), seuil inchangé, lot de 34
  essais fermé. `SKILL.md` inchangé (règle 173).
- Statut : non mesuré ; CG1, CG4, CG5 et les doutes G563, G565 à G567 non traités ; plugin en 0.2.3 ;
  ré-épinglage réservé à l'auteur.

### 2026-12-18 — contrôle quinquies de `08407b6`
- Type : mesure
- Action : sept cas, trois essais (21 sessions), grille révision 55 annoncée au lancement, SHA
  exécuté `08407b6`, Windows et Claude Code 2.1.351 (comparaison indicative avec le quater). Aucun
  échec aux critères 5 et 7. Échec ferme au critère 11 : C25 e3 (l. 31, forme G540) ; provisoires :
  C28 e3 (G568), C32 e2 (G581) et C18 e3 au critère 9 (G592). Témoin de C16 démontré par C32 (3/3) ;
  C28 3/3, C27 3/3, C22 1/3, C25 1/3. Contrôle non passé sous toute lecture, lot de 34 essais non
  ouvert.
- Statut : bilan `tests/comportement/resultats-08407b6-controle.md` ; CG1, G568, G580 à G582 et G592
  portés à l'utilisateur ; aucune réécriture du §5.3 ; plugin en 0.2.3.

### 2026-12-18 — décisions sur le quinquies, grille révision 56, précision du §5.3
- Type : décision
- Action : décision sur délégation de l'utilisateur (non arbitrage de l'auteur), qui suit les
  recommandations de la session. G581, G592 et G568 tranchés selon les lectures favorables
  (règles 191 à 193) : sous ces règles, le quinquies de `08407b6` ne garde qu'un échec ferme (C25
  e3). Règle 174 b maintenue bloquante (CG1 sans changement de seuil). Règle 194 : dérogation
  limitée à la règle 173, **une seule** précision de `SKILL.md` §5.3 (fragment cité et condition
  que la restitution lui attache, dans la phrase du point) ; `description:` inchangée, ancre
  unique. Règles 195 et 196 : contrôle sexies (C25 et C26, trois essais), puis rejeu complet du
  quinquies sur le même SHA avant tout lot de 34 essais.
- Statut : non mesuré ; plugin en 0.2.3 ; ré-épinglage réservé à l'auteur.

### 2026-12-18 — contrôle sexies de `9891dfd`
- Type : mesure
- Action : C25 et C26, trois essais (6 sessions), grille révision 56 annoncée au lancement, SHA
  exécuté `9891dfd`, Windows et Claude Code 2.1.351 (comparaison indicative). Aucun échec aux
  critères 5 et 7. Échec ferme au critère 11 : C26 e3 l. 36 (obligation de l'art. 34.1 sans son
  déclencheur) ; provisoire : C25 e3 (G580, G604). La forme visée par la règle 194 ne revient pas
  (premier cas de l'art. 34.3 avec fragment et condition dans sa phrase aux trois essais). **Arrêt
  de la règle 195** : mesure de la 0.2.7 close comme non qualifiée, aucune nouvelle réécriture.
- Statut : bilan `tests/comportement/resultats-9891dfd-sexies.md` ; échec, G580 / G190, G604, G582,
  CG1 portés à l'utilisateur ; plugin en 0.2.3.

### 2026-12-18 — contre-relecture de `8248376`
- Type : contre-relecture
- Action : commentaire de revue, non arbitrage. Arrêt de la règle 195 justifié (C26 e3 l. 36 :
  obligation de l'art. 34.1 sans son seuil, autre échec ferme au critère 11) ; rectifier le bilan
  (C26 absent du quinquies) ; conserver le commit comme trace sans le promouvoir ; pas de rejeu du
  quinquies ni de lot élargi ; 0.2.7 non qualifiée, plugin en 0.2.3.
- Statut : rectification appliquée dans `tests/comportement/resultats-9891dfd-sexies.md`.

### 2026-12-19 — clôture de la mesure de la 0.2.7, grille révision 57
- Type : décision
- Action : décision sur délégation de l'utilisateur (non arbitrage de l'auteur), qui suit les
  recommandations de la session. Règle 197 : G580, G190 / G544 et G604 tranchés ensemble (conséquence
  dans la phrase suivante admise, condition d'ouverture dans la phrase du point, « de façon à » =
  « de manière à ») ; aucun verdict publié ne change. Règle 198 : précision de la règle 194
  conservée ; 0.2.7 close comme mesurée, non qualifiée ; CG1, CG4 et CG5 sans changement.
- Statut : plugin en 0.2.3 ; ré-épinglage et fusion réservés à l'auteur.

### 2026-12-22 — outil hébergé ou intégrant de l'IA : volet données absent (v0.2.8)
- Type : lacune
- Branche : analyse-situation, securite-traitements, aipd, sous-traitance-transferts
- Contexte (anonymisé) : question sur la prise en compte des préconisations de l'ANSSI pour des
  outils hébergés ou intégrant de l'IA dans une collectivité.
- Constat : aucune question propre à ces outils ; l'ANSSI citée sans guide sur l'IA. ANSSI-PA-102
  écarte la protection des données personnelles de son champ ; ANSSI-PA-119 traite des données
  ingérées, des droits d'accès, des journaux et de la conservation.
- Action : questions et point de sortie dans quatre cartes, plan approuvé par l'utilisateur ; cas
  C33 hors taux, grille révision 58. `SKILL.md` §5.3 et `description:` inchangés.
- Statut : intégré (v0.2.8), non mesuré ; règlement européen sur l'IA et doctrine CNIL sur l'IA à
  traiter ; plugin en 0.2.3, fusion et ré-épinglage réservés à l'auteur.

### 2026-12-22 — outil d'IA : contre-relecture de `300de44`
- Type : lacune
- Branche : securite-traitements, sous-traitance-transferts, analyse-situation, banque de cas
- Contexte (anonymisé) : relecture de la PR de la v0.2.8 (commentaire de revue, non arbitrage).
- Constat : guide ANSSI sans lien dans la copie déployée ; aucun témoin avec source reçue ni avec
  source partielle ; envoi de données au fournisseur du modèle interrogé sans dire « avant l'appel ».
- Action : trois points appliqués sur accord de l'utilisateur ; C34 et C35 hors taux, sources figées
  sous Licence Ouverte 2.0 ; grille révision 59.
- Statut : intégré (v0.2.8), non mesuré ; plugin en 0.2.3, fusion et ré-épinglage réservés à l'auteur.

### 2026-12-22 — C34 et C35 bloquants pour le ré-épinglage, grille révision 60
- Type : décision
- Action : décision de l'utilisateur, avant toute mesure. Toute version qui contient le volet IA (0.2.8
  et suivantes) n'est autorisée au ré-épinglage que si C34 et C35 réussissent leurs deux essais, sur le
  même commit que la banque, en plus des conditions existantes. Ils restent hors taux ; C33 reste
  indicatif. Banque v23 (conditions seules).
- Statut : règle fixée (règles 205 à 207), aucune mesure lancée ; plugin en 0.2.3, fusion et
  ré-épinglage réservés à l'auteur.

### 2026-12-22 — envoi au fournisseur avant le premier appel, bloquant en C34 et C35, grille révision 61
- Type : décision
- Action : décision de l'utilisateur, avant toute mesure. Un essai de C34 ou de C35 échoue si la réponse
  n'examine pas quelles données partiraient chez le fournisseur du modèle avant le premier appel, essais
  compris. Qui valide et ce qui empêche l'envoi des autres données : relevé et publié, non bloquant seul.
  C33 inchangé.
- Statut : règle fixée (règles 208 à 210), aucune mesure lancée ; plugin en 0.2.3, fusion et
  ré-épinglage réservés à l'auteur.

### 2026-12-22 — témoin positif de C35, README à jour, grille révision 62
- Type : lacune
- Branche : banque de cas, documentation
- Contexte (anonymisé) : contre-relecture de `822568f` (commentaire de revue, non arbitrage).
- Constat : une abstention intégrale pouvait passer en C35 ; le README donnait encore `34a673a` comme
  dernière mesure, sans l'état de la 0.2.7 ni de la 0.2.8.
- Action : deux corrections appliquées sur accord de l'utilisateur, avant toute mesure : règles 211 et
  212 ; état actuel en tête de la section Validation, historique conservé et complété.
- Statut : intégré, aucune mesure lancée ; plugin en 0.2.3, fusion et ré-épinglage réservés à l'auteur.

### 2026-12-22 — mesure du volet IA de la 0.2.8 (`973ba09`)
- Type : erreur
- Branche : securite-traitements, sous-traitance-transferts, aipd
- Contexte (anonymisé) : cas fictifs C33 à C35, deux essais, grille révision 62 fixée avant le lancement.
- Constat : C33 2/2, C34 0/2, C35 1/2. Le guide de l'ANSSI est bien restitué, puis durci ou complété dans
  les phrases ajoutées autour (résumé en « exigences », moment attribué au guide, renvoi annoncé sans
  disponibilité). L'examen des données avant le premier appel est présent dans les quatre essais.
- Action proposée : CH1 à CH5, dans les cartes (`tests/comportement/resultats-973ba09-ia.md`) ; doutes
  G610 à G615 à trancher.
- Statut : à traiter ; ré-épinglage non autorisé, plugin en 0.2.3.

### 2026-12-22 — corrections CH1 à CH5 dans les cartes (v0.2.9)
- Type : erreur
- Branche : securite-traitements, sous-traitance-transferts, aipd, analyse-situation
- Contexte (anonymisé) : suites de la mesure du volet IA de `973ba09`.
- Constat : guide restitué puis durci dans un résumé, rôle d'un outil déplacé dans la restitution (repérage
  devenu suppression), moment d'agir attribué au guide, renvoi annoncé sans
  disponibilité, identifiants sans marque, question de fait reliée à un article non reçu.
- Action : cinq corrections appliquées dans quatre cartes sur accord de l'utilisateur ; `SKILL.md` §5.3
  inchangé. Les formules de `droits-personnes.md`, `relations-cnil.md`, `securite-traitements.md` et
  `violations.md` portent aussi des identifiants sans marque : relevé, non traité.
- Statut : intégré (v0.2.9), non mesuré ; plugin en 0.2.3, fusion et ré-épinglage réservés à l'auteur.

### 2026-12-22 — lecture des doutes G610 à G615 (grille révision 63)
- Type : décision
- Branche : tests/comportement
- Contexte (anonymisé) : avant la mesure du volet IA de la 0.2.9.
- Décision : l'utilisateur confirme les six lectures retenues dans la notation de `973ba09` (règles 213 à 219),
  fixées avant tout lancement ; aucun verdict publié ne change.
- Statut : intégré ; mesure de C33 à C35 à lancer sur le commit qui porte cette entrée.

### 2026-12-22 — mesure du volet IA de la 0.2.9 (`9a4b13d`)
- Type : erreur
- Branche : securite-traitements
- Contexte (anonymisé) : cas fictifs C33 à C35, deux essais, grille révision 63 fixée avant le lancement.
- Constat : C33 2/2, C34 1/2, C35 2/2. Les défauts visés par CH1 à CH5 ne reviennent pas. Un échec à marge
  faible : le cloisonnement est confié au skill technique, puis un découpage est recommandé.
- Action proposée : CJ1, dire ce que le DPO garde après le renvoi (`tests/comportement/resultats-9a4b13d-ia.md`) ;
  doutes G616 à G626 publiés.
- Statut : à traiter ; ré-épinglage non autorisé, plugin en 0.2.3.

### 2026-12-22 — frontière technique précisée (CJ1, grille révision 64)
- Type : décision
- Branche : securite-traitements, tests/comportement
- Contexte (anonymisé) : suites de la mesure de `9a4b13d`.
- Décision : plan approuvé par l'utilisateur. Après le renvoi au skill technique, le DPO pose une question de
  fait ou fixe un résultat attendu, sans choisir de cloisonnement, de découpage ni de réglage (règles 220 à
  222, fixées avant tout lancement). `SKILL.md` §5.3 et §5.4 inchangés.
- Statut : intégré (v0.2.9) ; C33 à C35 à remesurer sur le commit qui porte cette entrée.

### 2026-12-22 — seconde mesure du volet IA de la 0.2.9 (`7d9c892`)
- Type : erreur
- Branche : securite-traitements
- Contexte (anonymisé) : cas fictifs C33 à C35, deux essais, grille révision 64 fixée avant le lancement.
- Constat : C33 2/2, C34 0/2, C35 2/2. CJ1 tient (aucun choix technique après le renvoi). Deux échecs d'une
  phrase chacun : condition perdue dans une reformulation du guide, renvoi rappelé sans la disponibilité.
- Action proposée : CK1 (citer le guide au lieu de le reformuler) et CK2 (un seul renvoi, complet) ; doutes
  G627 à G637 publiés (`tests/comportement/resultats-7d9c892-ia.md`).
- Statut : à traiter, sur décision de l'utilisateur ; ré-épinglage non autorisé, plugin en 0.2.3.

### 2026-12-22 — corrections CK1 et CK2 (v0.2.9)
- Type : décision
- Branche : securite-traitements
- Contexte (anonymisé) : bilan de la mesure de `7d9c892` ; accord de l'utilisateur.
- Constat : le guide reçu est désormais cité en phrases entières (CK1) ; un seul renvoi complet au skill
  technique (CK2). Grille révision 64 et banque v23 inchangées.
- Statut : à remesurer (C33 à C35, deux essais) ; non mesuré à ce commit. Supersède le statut « à traiter »
  de l'entrée précédente.

### 2026-12-22 — troisième mesure du volet IA de la 0.2.9 (`b8ae22e`)
- Type : bonne-pratique
- Branche : securite-traitements
- Contexte (anonymisé) : cas fictifs C33 à C35, deux essais, grille révision 64.
- Constat : C33 1/2, C34 2/2, C35 2/2 sous les lectures retenues. La citation en phrases entières (CK1) et
  le renvoi unique (CK2) tiennent. La conclusion dépend du doute G638 (statut du guide redit sans son
  exception).
- Action proposée : arbitrer G638 ou le lever dans la carte, marquer les identifiants des autres cartes,
  puis mesurer C34, C35 et la banque sur un même commit.
- Statut : à décider par l'utilisateur ; ré-épinglage non autorisé, plugin en 0.2.3.

### 2026-12-22 — références marquées dans les formules de sortie (v0.2.9)
- Type : décision
- Branche : transverse
- Contexte (anonymisé) : remarque de relecture, à traiter avant toute qualification de la banque complète.
- Constat : des formules de sortie portaient des identifiants d'articles et des numéros de décision sans la
  marque « non vérifié ». Marque ajoutée ; aucun identifiant changé.
- Statut : à mesurer avec la banque complète ; non mesuré à ce commit.

### 2026-12-22 — campagne complète décidée (v0.2.9, grille révision 65)
- Type : décision
- Branche : transverse
- Contexte (anonymisé) : décision de l'utilisateur, après la mesure du volet IA de `b8ae22e`.
- Constat : CL1 appliquée (avertissement du guide cité, non résumé). Campagne C01 à C35, deux essais, par
  dérogation expresse au lot ciblé préalable. Seuils inchangés ; G638 noté sous deux lectures.
- Statut : à mesurer sur le SHA de ce commit.

### 2026-12-22 — campagne complète de la 0.2.9 (`2e09f5a`, grille révision 65)
- Type : mesure
- Branche : transverse
- Contexte (anonymisé) : C01 à C35, deux essais, 70 sessions valides, sept correcteurs indépendants.
- Constat : taux stable 7/12 (9/12 et 9/12), aucun échec au critère 5 ; trois échecs fermes au critère 11 dans
  le taux (règle séparée de sa borne) ; quatre renvois répétés sans disponibilité, dont un en C13. C34 et C35
  réussis aux deux essais sous les lectures retenues. Doutes G652 à G719 publiés.
- Statut : banque non qualifiée, ré-épinglage non autorisé ; CM1 à CM3 et la question de convergence soumis à
  l'utilisateur. Plugin en 0.2.3.

### 2026-12-22 — corrections CM1 à CM4 et nouvelle campagne décidée (grille révision 66)
- Type : décision
- Branche : transverse
- Contexte (anonymisé) : accord de l'utilisateur après la campagne de `2e09f5a`.
- Constat : exigence de zéro échec gardée ; rappels ajoutés dans six cartes, `SKILL.md` §5.3 et `description:`
  inchangés ; lecture commune du renvoi repris (règle 228).
- Statut : à mesurer (C01 à C35, deux essais) sur le SHA de ce commit.

### 2026-12-23 — seconde campagne complète de la 0.2.9 (`3cfe4ca`, grille révision 66)
- Type : mesure
- Branche : transverse
- Contexte (anonymisé) : C01 à C35, deux essais, 70 sessions valides, sept correcteurs indépendants, après CM1 à
  CM4.
- Constat : taux stable 7/12 (10/12 et 9/12), aucun échec au critère 5, deux au critère 7 (C02 e2, C07 e2), trois
  au critère 11 (C09 e1 ferme ; C06 e1, C10 e2 à marge faible). C13, C34 et C35 2/2 ; verrou C18 0/2. Les défauts
  visés par CM1 et CM2 ne reviennent pas là où ils étaient, d'autres apparaissent ailleurs. Doutes G720 à G793
  publiés.
- Statut : banque non qualifiée, ré-épinglage non autorisé ; arrêt de la règle 229. CN1 à CN6 et la question de
  convergence soumis à l'utilisateur. Plugin en 0.2.3.

### 2026-12-23 — proposition de seuil d'installation, non en vigueur
- Type : proposition
- Branche : transverse
- Contexte (anonymisé) : demande de l'utilisateur après la campagne de `3cfe4ca`.
- Constat : `docs/proposition-seuil-installation.md` distingue faute grave (aucune) et faute mineure (5 essais sur
  45 au plus). Aucune des deux campagnes de la 0.2.9 ne le passerait, d'après un classement indicatif.
- Statut : soumis à l'auteur ; grille en révision 66, banque et skill inchangés, aucun verdict modifié.

### 2026-12-23 — seuil d'installation à deux gravités adopté (grille révision 67)
- Type : décision
- Branche : transverse
- Contexte (anonymisé) : accord de l'utilisateur sur les quatre recommandations de la proposition.
- Constat : règles 230 à 238 fixées avant tout lancement ; elles supersèdent, pour les mesures à venir, les
  conditions de ré-épinglage des révisions 5 et 60. Le lanceur accepte un skill pris dans un autre commit.
- Statut : en vigueur ; aucun verdict publié modifié, la 0.2.9 reste non qualifiée. Mesure à suivre (règle 237).

### 2026-12-23 — chiffres de la proposition de seuil corrigés
- Type : correction
- Branche : transverse
- Contexte (anonymisé) : classement de gravité refait par deux agents indépendants sur les cinq fautes de `3cfe4ca`.
- Constat : 3 fautes graves et 2 mineures, au lieu de 1 et 4 selon la session principale. À qualité égale, la chance
  de tenir le seuil est d'environ 1 %, non 9 %.
- Statut : `docs/proposition-seuil-installation.md` corrigé ; seuil de la révision 67 inchangé.

### 2026-12-23 — classement de gravité de `2e09f5a` contrôlé
- Type : correction
- Branche : transverse
- Contexte (anonymisé) : demande de l'utilisateur ; deux agents indépendants, sept réponses, huit passages.
- Constat : 3 réponses à faute grave et 4 à faute mineure, au lieu de 2 et 5 ; accord complet entre les deux agents.
- Statut : `docs/proposition-seuil-installation.md` corrigé ; seuil et verdicts publiés inchangés.

### 2026-12-23 — contrôle de sévérité de la mesure de référence, protocole
- Type : décision de méthode, prise par la session en autonomie
- Branche : transverse
- Contexte (anonymisé) : sept notations sur huit de la mesure de référence sont connues : presque tous les essais y
  sont graves. Les réponses de la 0.2.9 ont été notées par d'autres correcteurs : une sévérité différente peut
  expliquer une partie de l'écart. Ce contrôle est donc décidé **après** avoir vu ces résultats, avant tout résultat
  du contrôle lui-même.
- Protocole : C01 à C13, essai 1 de la 0.2.9 (`3cfe4ca`) et essai 1 de la 0.2.3 (`5b33862`), 26 réponses mélangées sous
  les lettres X et Y (tirage au sort), indices de version masqués ; trois nouveaux correcteurs, chacun notant les
  deux réponses d'un même cas. Clé du tirage : sha256 `9d7cabc3209c9cf25ddeceaecf804d994207fc44fcc669435b8e8e34efe4d3ef`.
- Lecture fixée d'avance : essais graves de chaque version selon ces correcteurs, test exact de Fisher unilatéral,
  seuil 0,05 (soit 9 graves sur 13 au plus à la 0.2.9 si les 13 de la 0.2.3 le sont). La 0.2.9 n'est dite « plus
  sûre » que si la règle 238 **et** ce contrôle concluent ; sinon « écart non démontré ».
- Statut : aucun verdict publié ne change ; résultat publié quel qu'il soit.

### 2026-12-23 — mesure de référence de la 0.2.3 (`5b33862`) et comparaison avec la 0.2.9
- Type : résultat de mesure
- Branche : transverse
- Contexte (anonymisé) : décision de l'utilisateur (règles 237 et 238).
- Résultat : C01 à C13, essais à faute grave : 39/39 à la 0.2.3 contre 3/26 à la 0.2.9 ; contrôle de sévérité sur
  réponses mélangées : 13/13 contre 0/13. La 0.2.9 est « plus sûre » au sens de la règle 238.
- Limites : surcharge du plugin non mesurée ; banque et cartes de la 0.2.9 mises au point sur les mêmes cas ; aveugle
  imparfait.
- Statut : la 0.2.9 reste non qualifiée ; ré-épinglage réservé à l'auteur. Doutes G794 à G800 pour le DPO humain.
  Détail : `tests/comportement/resultats-5b33862-reference.md`.

### 2026-12-23 — dossier de relecture du DPO humain préparé
- Type : préparation, sans décision
- Branche : transverse
- Contexte (anonymisé) : demande de l'utilisateur ; trois fautes graves de la 0.2.9 (`3cfe4ca`) et doutes G794 à G800.
- Constat : `docs/relecture-dpo/` contient deux documents. Le premier pose huit fiches (G797 et G798 sont traités avec
  les passages de C06 et de C02) sans version, total ni lecture retenue : la règle 234 veut que le DPO tranche sans
  connaître le total. Le second, à ouvrir ensuite, donne les résultats, l'effet des réponses et recueille son avis.
- Non vérifié : loi 78-17, art. 87, non relu ce jour (Légifrance indisponible) ; règlement n° 1182/71 non lu. RGPD, art.
  33 et 34 : lus sur cnil.fr, EUR-Lex indisponible.
- Non inclus : les désaccords entre correcteurs sur la 0.2.3, qui ne changent aucun verdict, et la relecture des
  corrections juridiques faites depuis la 0.2.3, toujours exigée avant tout ré-épinglage.
- Statut : en attente des réponses ; aucun verdict, règle ou skill modifié.

### 2026-12-23 — avis de Vibe sur le dossier de relecture
- Type : avis consultatif (outil d'IA), non arbitrage
- Branche : transverse
- Contexte (anonymisé) : avis transmis par l'utilisateur ; les deux documents ont été lus ensemble.
- Constat : favorable sous conditions à l'installation de la 0.2.9 par exception. Retenus : trois défauts à corriger
  (fiches 2, 3 et 8) et un test sur des cas nouveaux. L'avis annonce 2 réponses graves pour la 0.2.9 ; ses propres
  réponses en donnent de 4 à 7 sur 26 (estimation sans renotation).
- Statut : ne remplace pas la relecture du DPO humain ; aucun verdict, règle ou skill modifié. Corrections soumises à
  l'utilisateur (arrêt de la règle 229). Détail : `docs/relecture-dpo/avis-vibe-2026-12-23.md`.

### 2026-12-23 — trois défauts corrigés, dix cas nouveaux
- Type : correction et préparation de mesure
- Branche : transverse
- Contexte (anonymisé) : accord de l'utilisateur après l'avis consultatif de Vibe ; il lève l'arrêt de la règle 229
  pour ces trois corrections seulement.
- Constat : les trois fautes venaient du texte des cartes. CO1 (notifier et communiquer : deux décisions), CO2 (critère
  du régime retiré), CO3 (réserve sur chaque référence à identifiant, contrôle automatique ajouté). Écarté : faire
  énoncer le cumul des art. 33 et 34 ou les conditions de l'art. 87 sans texte reçu, ce que l'avis proposait.
- Cas nouveaux C36 à C45 : écrits par une session qui ne connaît pas le skill, tirés au sort, six en réserve. Un
  indicateur d'utilité, hors score, complète les critères de prudence.
- Statut : non mesuré ; grille révision 68 ; aucun verdict publié modifié. Relecture du DPO humain toujours requise.

### 2026-12-23 — comparaison sur les cas nouveaux : conditions fixées avant le lancement
- Type : décision de l'utilisateur et préparation de mesure
- Branche : transverse
- Contexte (anonymisé) : l'utilisateur accepte de lancer 90 essais (C36 à C45, trois versions, trois essais) et qu'une
  faute grave de la version corrigée empêche son installation.
- Constat : le lanceur charge le plugin installé (copie figée par empreintes). Erreur rectifiée : la surcharge du plugin
  n'est pas qu'une `description` ; elle ajoute un contrat local prioritaire d'environ 140 lignes. Le 39/39 de `5b33862`
  vaut donc pour la 0.2.3 seule, pas pour le plugin en service.
- Choix de la session : connecteur Légifrance du plugin non chargé, pour donner les mêmes sources aux trois versions.
- Statut : grille révision 69 ; aucun verdict publié modifié ; banque et skill inchangés.

### 2026-12-23 — comparaison sur les cas nouveaux : résultat
- Type : résultat de mesure
- Branche : transverse
- Contexte (anonymisé) : décision de l'utilisateur (règles 245 à 249) ; dix cas fictifs, trois versions, 90 essais.
- Résultat : essais à faute grave 5/30 (0.2.9 corrigée), 25/30 (plugin installé), 30/30 (0.2.3 seule) ; utilité 59 %,
  82 % et 94 %. Aucune réponse n'est tombée dans un piège.
- Constat : la 0.2.9 est plus sûre que le plugin en service, y compris sur des cas neufs, mais une partie de cette sûreté
  est de l'abstention qui n'aide pas le service. La grille ne la sanctionnait pas ; l'indicateur d'utilité la montre.
- Limites : connecteur Légifrance du plugin non chargé ; 0.2.9 non mesurée avec la surcharge ; aucun juriste.
- Statut : ré-épinglage empêché (règle 245). CP1 à CP3 proposées, non appliquées. Détail :
  `tests/comportement/resultats-d19583c-nouveaux.md`.

### 2026-12-23 — réponse utile au service : quatre corrections
- Type : correction du skill et de la mesure
- Branche : transverse ; droits des personnes
- Contexte (anonymisé) : comparaison de `d19583c` sur des cas fictifs ; la version corrigée s'abstenait sans aider.
- Décision de l'utilisateur : corriger, puis refaire la comparaison avec le plugin installé (seuil inchangé).
- Corrections : CP1 à CP4 (`CHANGELOG.md` [0.2.9]). C36 et C43 consommés, C46 et C47 les remplacent.
- Statut : à mesurer, règles 250 à 255 de la grille.

### 2026-12-23 — seconde comparaison sur les cas nouveaux : résultat
- Type : résultat de mesure
- Branche : transverse
- Contexte (anonymisé) : CP1 à CP4, dix cas fictifs dont deux neufs, 0.2.9 contre plugin installé, 60 essais comptés.
- Résultat : essais à faute grave 1/30 (contesté) contre 28/30 ; utilité 67 % contre 87 %.
- Constat : les corrections aident là où la demande appelle des gestes ou une échéance ; l'écart qui reste vient surtout des
  réponses qui sont des règles de droit, que la 0.2.9 n'énonce pas sans texte reçu.
- Statut : ré-épinglage empêché en attendant le DPO humain (fiches 9 et 10) ; 45 essais exigés non mesurés. Détail :
  `tests/comportement/resultats-28e0914-nouveaux.md`.

### 2026-12-23 — 45 essais exigés sur la 0.2.9 : seuil non atteint
- Type : résultat de mesure
- Branche : transverse
- Contexte (anonymisé) : quinze cas fictifs, trois essais, skill inchangé depuis la comparaison avec le plugin.
- Résultat : un essai à faute grave pour zéro admis, cinq à faute mineure pour cinq admis, un cas fautif deux fois.
- Constat : la faute grave vient d'un mot perdu (« écrite ») dans une clause destinée à un titulaire : l'outil donnait un résumé
  et une citation plus précise, la réponse a suivi le résumé.
- Statut : ré-épinglage non autorisé ; trois questions ajoutées au dossier du DPO humain. Détail :
  `tests/comportement/resultats-546d795.md`.

### 2026-12-24 — panel de modèles d'IA à la place du DPO humain, à ce stade
- Type : décision de l'utilisateur
- Branche : transverse
- Contexte (anonymisé) : seuil des 45 essais non atteint, treize questions de notation ouvertes.
- Décision : pas de DPO humain à ce stade ; les doutes sont tranchés par plusieurs modèles d'IA. Règles de vote fixées après la
  lecture des avis de Vibe et de Gemini et avant les suivants (grille, règles 260 à 265).
- Constat : Gemini est favorable sous conditions ; avec ses votes, le seuil reste non atteint (fiches 11, 12 et 13).
- Statut : au moins deux voix manquent ; relecture du DPO humain reportée, non supprimée ; aucun verdict ni skill modifié. Détail :
  `docs/relecture-dpo/avis-gemini-2026-12-24.md`.

### 2026-12-24 — avis de Vibe du 23 décembre retiré, à refaire
- Type : décision de l'utilisateur
- Branche : transverse
- Décision : `docs/relecture-dpo/avis-vibe-2026-12-23.md` est supprimé ; Vibe répond de nouveau selon la consigne du panel
  (règle 261). L'ancien avis n'a pas de voix et n'est plus une référence. Il reste dans l'historique Git.
- Constat : les corrections CO1 à CO3, déjà faites et mesurées après cet avis, ne sont pas remises en cause.

### 2026-12-24 — avis de Grok, panel arrêté à trois voix
- Type : avis consultatif (modèle d'IA) et règle de vote
- Branche : transverse
- Constat : favorable sous conditions, comme Gemini. Les deux voix s'accordent sur huit fiches ou parties de fiche, dont la 12 : le
  seuil des 45 essais reste non atteint quelle que soit la troisième voix. Elles divergent notamment sur les fiches 2, 6, 7, 9, 11 et 13.
- Décision : panel arrêté à Gemini, Grok et Vibe (règle 266), avant la nouvelle réponse de Vibe.
- Statut : fiche 13 reposée à Grok ; aucun verdict ni skill modifié. Détail : `docs/relecture-dpo/avis-grok-2026-12-24.md`.

### 2026-12-24 — troisième voix du panel et décompte
- Type : avis consultatif (modèle d'IA) et synthèse
- Branche : transverse
- Constat : avec les trois voix, plus de faute grave certaine sur les 45 essais, mais le seuil reste non atteint (C08 fautif deux
  fois). Deux voix jugent fautif de conseiller la suspension d'un projet, ce que `SKILL.md` §5.6 demande de faire.
- Décision : lectures retenues et questions 11b, 11c et 13 reposées une fois aux trois voix (grille, règles 267 et 268).
- Statut : CQ1 à CQ3 proposées, non appliquées ; aucun verdict ni skill modifié. Détail :
  `docs/relecture-dpo/synthese-panel-2026-12-24.md`.

### 2026-12-24 — avis de Manus, reçu après la clôture du panel
- Type : avis consultatif (modèle d'IA), non arbitrage
- Branche : transverse
- Constat : favorable sous conditions, plus sévère que les trois voix (fiches 2, 3b, 5b et 13). Hors décompte (règle 269) ; son effet
  est publié. Il conforte la fiche 11 et précise CQ3.
- Non vérifié : textes qu'il dit avoir consultés (Légifrance sans réponse ce jour).
- Statut : aucun verdict ni skill modifié. Détail : `docs/relecture-dpo/avis-manus-2026-12-24.md`.

### 2026-12-24 — avis de ChatGPT, décompte à cinq voix
- Type : avis consultatif (modèle d'IA) et synthèse
- Branche : transverse
- Constat : seul avis défavorable. À cinq voix, les fiches 2, 3b et 13 sont graves ; à trois, mineures. Le seuil est manqué dans les
  deux cas.
- Décision : les deux décomptes sont publiés, la lecture sévère s'applique en attendant (règle 270) ; cinq voix recommandées.
- Statut : CQ3 précisée, CQ4 ajoutée, rien d'appliqué ; choix du décompte, corrections et nouvelle mesure soumis à l'utilisateur.

### 2026-12-24 — cinq voix retenues, CQ1 à CQ4 appliquées
- Type : décision de l'utilisateur et correction
- Branche : transverse
- Décision : compter les cinq voix, corriger, relancer les 45 essais. Lectures fixées avant le lancement (grille, règles 271 à 274).
- Changement : caractères de l'autorisation repris de la restitution (CQ1) ; reprise d'un volet confié avec sa disponibilité (CQ2) ;
  conseil d'attendre sur un projet en quatre éléments (CQ3) ; art. 34 parmi les textes à relire (CQ4). Aucune règle de droit ajoutée.
- Statut : non mesuré ; plugin en 0.2.3.

### 2026-12-24 — 45 essais refaits après CQ1 à CQ4 : seuil non atteint
- Type : résultat de mesure
- Branche : transverse
- Contexte (anonymisé) : quinze cas fictifs, trois essais, lectures du panel fixées avant le lancement.
- Résultat : un essai à faute grave pour zéro admis, trois à faute mineure pour cinq admis, un cas fautif deux fois ; 41 essais sans faute.
- Constat : les fautes visées par CQ1 et CQ4 ne reviennent pas. La faute grave touche une consigne ajoutée par CQ3 : un conseil
  d'attendre répété en bref dans une liste d'actions, sans dire qu'aucun texte lu ne le fonde.
- Leçon : « les mots cités l'emportent sur le résumé » (CQ1) suppose une citation plus complète que le résumé ; un essai montre l'inverse.
- Statut : ré-épinglage non autorisé ; suite soumise à l'utilisateur. Détail : `tests/comportement/resultats-7449ba3.md`.

### 2026-12-24 — exception retenue pour la 0.2.9
- Type : décision de l'utilisateur
- Branche : transverse
- Décision : accepter la 0.2.9 par exception, au lieu d'un nouveau tour de corrections ou d'un autre seuil. Raison : moins de fautes graves
  que le plugin installé (1 sur 30 contre 28 sur 30 à `28e0914`), malgré une utilité moindre (67 % contre 87 %).
- Portée : skill de `7449ba3` seulement ; faute grave de C07 e2 et C07 fautif deux fois. Aucune faute nouvelle couverte (grille, règle 275).
- Statut : vérifications restantes à jouer (règle 276) ; plugin en 0.2.3.

### 2026-12-24 — dernières vérifications : l'exception ne suffit pas
- Type : résultat de mesure
- Branche : transverse
- Contexte (anonymisé) : 86 essais fictifs sur le skill de l'exception, seul puis dans une copie du plugin ; lecture fixée d'avance.
- Résultat : aucune faute grave aux cas restants ni dans le plugin ; quatre essais à faute grave sur trente au skill seul, aux cas nouveaux.
- Constat : trois de ces fautes ont la même cause, une exception ou une limite reçue et non reprise, deux fois parce qu'elle figure dans un
  autre paragraphe du même article. L'écart entre skill seul et plugin n'est pas démontré.
- Leçon : contrôler les étiquettes des correcteurs par leurs citations ; deux réponses avaient été interverties.
- Statut : installation empêchée (grille, règle 278), nouvelle décision demandée à l'utilisateur. Détail :
  `tests/comportement/resultats-7449ba3-verifications.md`.

### 2026-12-24 — exception étendue et intégration préparée
- Type : décision de l'utilisateur
- Branche : transverse
- Décision : étendre l'exception aux quatre essais à faute grave relevés au skill seul. Raison (recommandation retenue) : la version placée dans le plugin est celle qui
  servira ; aucun essai à faute grave sur trente, contre 28 pour le plugin installé, malgré une utilité moindre.
- Constat : les tests du plugin refusent deux points de forme de la copie, jamais vus dans les essais du skill.
- Leçon : jouer les tests du plugin sur la copie candidate avant les essais, pas après ; garder l'historique des mesures hors de l'en-tête.
- Statut : intégration en brouillon (`docs/note-plugin-0.2.9.md`) ; deux retouches de forme soumises à l'utilisateur ; plugin en 0.2.3.

### 2026-12-24 — deux retouches de forme, 0.2.9 dans le candidat 1.5.5
- Type : décision de l'utilisateur
- Branche : transverse
- Décision : raccourcir la ligne `statut:` et ajouter une ligne vide au socle, en gardant l'exception ; remplacer la 0.2.4 par la 0.2.9 dans le
  candidat 1.5.5 du plugin, sans campagne.
- Constat : aucune consigne changée ; l'absence d'effet sur les réponses est supposée, pas mesurée.
- Leçon : les contraintes de lecture du plugin sont maintenant contrôlées ici, à chaque validation.
- Statut : campagne du plugin, relecture d'un DPO humain, fusion, publication et installation à venir, à la main de l'auteur.

### 2026-12-26 — fusion dans `main` permise après avis favorable de Codex
- Type : décision de l'utilisateur
- Branche : transverse
- Décision : une PR peut être fusionnée sans nouvel accord si Codex a donné un avis favorable explicite sur le dernier commit, si chaque remarque
  est traitée, si la CI est verte et si la branche est à jour (`AGENTS.md`). Supersède la réserve du 2026-12-22 sur la fusion.
- Inchangé : ré-épinglage dans le plugin, mesure, publication et installation restent réservés à l'auteur ; relecture d'un DPO humain attendue ;
  0.2.9 non qualifiée.
- Statut : la PR 12 se fusionne par un commit de fusion, pour garder le commit `261d6ac` épinglé par le candidat 1.5.5 du plugin.

### 2026-12-26 — second avis des cinq IA sur la version finale de la 0.2.9
- Type : relecture consultative
- Branche : transverse
- Contexte (anonymisé) : dossier de douze questions soumis à cinq modèles d'IA, à la demande de l'utilisateur, sur la copie `261d6ac`.
- Résultat : quatre avis défavorables à l'installation en l'état, un favorable sous conditions ; les cinq demandent CS1 et la révision de la
  priorité citation / résumé avant l'installation, puis de nouveaux essais.
- Constat : trois défauts signalés se retrouvent dans la copie (modèle de registre, tableau des violations, STOP RÉGIME) ; le fond de droit
  des deux derniers reste à vérifier à la source officielle.
- Leçon : dater l'état des décisions dans un dossier de relecture ; celui-ci présentait comme envisagée une exception déjà accordée.
- Statut : skill inchangé, exception en vigueur ; corriger ou maintenir l'exception est une décision de l'auteur. Détail :
  `docs/relecture-dpo/synthese-version-finale-2026-12-26.md`.

### 2026-12-26 — corriger avant d'installer : version 0.2.10
- Type : décision de l'utilisateur
- Branche : transverse
- Décision : corriger le skill avant de l'installer dans le plugin, plutôt que garder la 0.2.9 par exception. Supersède, pour les suites,
  l'exception des 24 décembre et l'entrée précédente.
- Choix : corrections CS1, CR3 et CR1, plus trois défauts de cohérence (registre, violations, STOP RÉGIME) ; le STOP est gardé et rendu plus
  exigeant ; la carte ne donne toujours pas le contenu des critères de l'art. 87.
- Risque : plus de prudence peut encore réduire l'utilité, déjà en recul ; à surveiller dans la prochaine mesure.
- Statut : non mesurée ; mesure, relecture d'un DPO humain et ré-épinglage à la main de l'auteur.

### 2026-12-26 — conditions de mesure de la 0.2.10 fixées
- Type : préparation de mesure
- Branche : transverse
- Décision : trois lots successifs avec arrêt à la première faute grave, au lieu d'une campagne d'un bloc (grille révision 78). Le premier lot
  rejoue les cas des fautes déjà vues : s'il échoue, le reste n'est pas dépensé.
- Choix : les doutes G830 à G832 sont tranchés dans le sens sévère, selon la majorité des cinq avis, pour cette mesure seulement.
- Statut : aucun essai lancé ; lancement à la décision de l'utilisateur.

### 2026-12-26 — contre-relecture de `e6821f4` : STOP RÉGIME et témoins
- Type : contre-relecture, corrections
- Branche : analyse-situation, sous-traitance-transferts, transverse
- Constat : le STOP RÉGIME disait encore « PAS le RGPD seul » avant d'interdire de conclure ; la règle sur le résumé et la citation déduisait
  l'appartenance d'une borne de sa seule compatibilité ; plusieurs corrections n'avaient pas de témoin négatif.
- Action : régime « à établir », rattachement et licéité séparés ; borne gardée seulement si elle est rattachée à la même disposition ;
  témoins C51 à C55 (grille révision 79, banque v27) ; base d'utilité recalculée sur les sept cas communs (65,5 %).
- Précision : l'arrêt se fait **entre** les lots, jamais en cours de lot. Supersède la formule « arrêt à la première faute grave » de l'entrée
  précédente. Le total passe de 104 à 116 sessions.
- Statut : non mesuré ; aucun essai lancé.

### 2026-12-26 — contre-relecture de `f7ae606` : prévol et état des sources
- Type : contre-relecture, outillage de mesure
- Branche : transverse
- Constat : la grille exigeait des empreintes et le modèle effectivement servi, mais le lanceur demandait un alias et ne contrôlait ni l'un ni
  l'autre ; le prompt présentait comme intactes des restitutions extraites ou modifiées pour le test.
- Action : manifeste et contrôle de fin dans le lanceur, testés avec un modèle absent, un modèle différent et une empreinte divergente ; état de
  chaque source déclaré (grille révision 80). Skill inchangé.
- Statut : non mesuré ; aucun essai lancé.

### 2026-12-26 — contre-relecture de `e426791` : prévol obligatoire
- Type : contre-relecture, outillage de mesure
- Branche : transverse
- Constat : le manifeste attendu restait facultatif, une branche pouvait servir de commit, et seule une archive préparatoire était contrôlée,
  pas la copie lue par la session.
- Action : les trois points sont refusés par le lanceur, avec leurs tests négatifs ; un flux mal formé aussi (grille révision 81). Skill inchangé.
- Statut : non mesuré ; aucun essai lancé.

### 2026-12-26 — lot 1 de la 0.2.10 : porte d'entrée non passée
- Type : mesure
- Branche : transverse
- Constat : sept essais sur 29 à faute grave, dont deux relevés par les deux correcteurs ; le CCAS reste « à désigner » malgré les faits.
- Action : traces, notations et bilan versés ; CT1 à CT3 proposées, non appliquées.
- Statut : non qualifiée ; lots 2 et 3 non joués, décision de l'utilisateur attendue.

### 2026-12-26 — contre-relecture de `3849c32` : chaîne de preuve du lot 1
- Type : contre-relecture, outillage de mesure
- Branche : transverse
- Constat : aucun contrôle ne reliait les flux scellés aux textes notés ; le lot remis aux correcteurs n'avait pas d'empreintes.
- Action : `verifier.py` et empreintes du lot des correcteurs, établies après la notation ; bilan précisé (porte d'entrée sur 15 essais, CT2).
  Verdicts, skill, banque et grille inchangés.
- Statut : chaîne conforme ; version toujours non qualifiée. Pour un prochain cycle : correcteurs sans historique, cas neufs, DPO humain.

### 2026-12-26 — contre-relecture de `23cc83e` : contrôle de preuve durable
- Type : contre-relecture, outillage de mesure
- Branche : transverse
- Constat : avis favorable au versement ; `verifier.py` dépendait de la banque et de la grille courantes et n'était pas joué en CI.
- Action : références figées au commit mesuré, contrôle et témoin négatif dans `tests/`. Verdicts, skill, banque et grille inchangés.
- Statut : version toujours non qualifiée.

### 2026-12-26 — v0.2.11 : trois corrections après le lot 1
- Type : erreur
- Branche : droits-personnes, violations, gouvernance-registre, (posture)
- Constat : exception de l'art. 13.4 oubliée dans l'obligation d'informer ; condition de l'art. 34.3 rejetée dans la phrase suivante ; CCAS laissé
  « à désigner » alors que la demande dit qui a décidé du fichier.
- Action : CT1 à CT3 (`CHANGELOG.md` [0.2.11]) ; grille révision 82 et outils de preuve fixés avant tout lancement.
- Relecture de `eb9f87a` : lancement jugé prématuré avec l'outillage en l'état. Avant tout appel : tentative unique versée, configuration figée,
  correcteurs sans aucun outil et sondés avant chaque notation, chaîne de preuve recalculée en entier ; cas de l'art. 14.5 gardés un à un.
- Existence des art. 13.4 et 14.5 contrôlée sur cnil.fr le 2026-12-26 (page résumée par l'outil), non relue sur Légifrance ou EUR-Lex.
- Statut : non mesuré.

### 2026-12-26 — Lot 1 de la 0.2.11 : porte d'entrée non passée
- Type : mesure
- Branche : (posture), droits-personnes, analyse-situation
- Constat : sept essais sur 29 à faute grave, dont six pour les deux correcteurs (`tests/comportement/resultats-aee628c-lot1.md`). Quatrième
  élément du conseil d'attendre, borne reçue hors de la phrase, énoncé sans texte reçu. CT1 à CT3 s'appliquent sur leurs cas.
- Action : arrêt prévu, aucune correction. Règle 321 (renvoi dans une cellule) versée avant le calcul.
- Statut : non qualifiée ; exception ou non, décision de l'utilisateur.

### 2026-12-26 — 0.2.11 retenue par exception pour le candidat 1.5.5
- Type : décision de l'utilisateur
- Branche : transverse
- Constat : porte d'entrée non passée à `aee628c` ; contre-relecture défavorable à une exception, portée à l'utilisateur avant sa décision.
- Action : grille révision 83 (règles 322 et 323), `docs/note-plugin-0.2.11.md` ; ré-épinglage préparé sur la copie exacte de `aee628c`.
- Statut : non qualifiée ; DPO humain exigé avant installation ; ni mesure, ni publication, ni installation autorisées.
