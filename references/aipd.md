# Branche — AIPD (analyse d'impact relative à la protection des données)

## 1. Périmètre / Exclusions

Cette branche couvre l'**opportunité** d'une AIPD (obligatoire, recommandée
ou dispensée), sa **réalisation** selon la méthode CNIL (PIA), et la
**consultation préalable** de la CNIL (art. 36 RGPD — à confirmer en version
consolidée).

**Exclusions** — renvoyer par pointeur, ne pas traiter ici :
- mesures de **sécurité** de fond (art. 32) → `securite-traitements.md` ;
  l'AIPD les évalue, elle ne les définit pas ;
- contenu et tenue du **registre** → `gouvernance-registre.md` ;
- encadrement du sous-traitant qui participe à l'AIPD →
  `sous-traitance-transferts.md` ;
- qualification initiale (régime, responsable de traitement) → routeur
  `analyse-situation.md`.

## 2. Questions couvertes

- « Faut-il une AIPD pour ce projet (vidéoprotection, téléservice,
  logiciel social, dispositif scolaire...) ? »
- « Comment mener l'AIPD ? Avec quel outil, quelle méthode ? »
- « Le prestataire fournit une AIPD : suffit-elle ? »
- « Le risque résiduel reste élevé : que faire ? »
- « Le traitement a évolué : faut-il refaire l'AIPD ? Quel rôle pour le
  DPO ? »

## 3. Arbre de traitement

1. **Question** : opportunité, réalisation, ou consultation préalable ?
2. **Variables à lever** (§4) : régime, responsable de traitement, critères
   de risque, état d'avancement du projet.
3. **Décision opportunité** : listes CNIL (obligatoire / dispensée)
   → sinon critères CEPD (règle des 2 critères) → sinon appréciation
   « risque élevé probable » (art. 35 — à confirmer).
4. **Vérification** : listes et critères jamais tranchés de mémoire (§7).
5. **Livrable** : trame AIPD, avis DPO, ou note d'opportunité (§10).

## 4. Variables à lever

- **Régime** : RGPD ou Police-Justice ? Régime d'analyse d'impact et de consultation préalable en Police-Justice — loi 78-17, art. 90 (LEGIARTI000037817631). Ne pas dérouler l'AIPD RGPD sans ce contrôle (STOP RÉGIME, `SKILL.md` §5.2.b).
  > Sortie sans texte reçu : « Point à vérifier — régime d'analyse d'impact et de consultation préalable en Police-Justice — loi 78-17, art. 90 (LEGIARTI000037817631) ».
  > **Carte interne — ne pas restituer sans texte reçu** : **Régime** : RGPD ou Police-Justice ? Le régime Police-Justice (titre
  > III de la loi 78-17) a son propre régime d'analyse d'impact et de
  > consultation préalable, fixé par l'art. 90 de la loi 78-17
  > (LEGIARTI000037817631, relevé le 2026-12-10 — à relire en session avant
  > usage ; détail §5.5) : ne pas dérouler l'AIPD RGPD sans ce contrôle
  > (STOP RÉGIME, `SKILL.md` §5.2.b).
- **Responsable de traitement** : commune, EPCI, CCAS ? Responsabilité de la réalisation de l'AIPD — RGPD, art. 35.1 et art. 35.2.
  > Sortie sans texte reçu : « Point à vérifier — responsabilité de la réalisation de l'AIPD — RGPD, art. 35.1 et art. 35.2 ».
  > **Carte interne — ne pas restituer sans texte reçu** : **Responsable de traitement** : commune, EPCI, CCAS ? L'AIPD est **sa**
  > responsabilité, pas celle du DPO ni du sous-traitant.
- **État du projet** : pas encore déployé (situation nominale) ou déjà en
  production (AIPD de régularisation, à signaler comme telle) ?
- **Critères de risque** présents : données sensibles, mineurs ou personnes
  vulnérables, grande échelle, surveillance, croisement, décision
  automatisée, usage innovant (§5.2).
- **Traitement figurant sur une liste CNIL** (obligatoire ou dispensée) ?
- **Sous-traitant** impliqué et éléments qu'il doit fournir (assistance
  art. 28 — à confirmer) ; AIPD existante à réviser ou première analyse ?

## 5. Règles métier

### 5.1 Logique de l'obligation (art. 35 RGPD — à confirmer)

- **Condition de l'obligation d'AIPD et moment de sa réalisation** — RGPD, art. 35.1.
  > Sortie sans texte reçu : « Point à vérifier — condition de l'obligation d'AIPD et moment de sa réalisation — RGPD, art. 35.1 ».
  > **Carte interne — ne pas restituer sans texte reçu** : Une AIPD s'impose quand un type de traitement est **susceptible
  > d'engendrer un risque élevé** pour les droits et libertés des personnes
  > physiques ; elle est faite **avant** le traitement (art. 35.1 RGPD, texte
  > lu sur cnil.fr le 2026-12-10 — à relire en session avant usage). Une
  > seule analyse peut couvrir des opérations similaires à risques élevés
  > similaires.
- **Cas où l'AIPD est requise en particulier** — RGPD, art. 35.3.
  > Sortie sans texte reçu : « Point à vérifier — cas où l'AIPD est requise en particulier — RGPD, art. 35.3 ».
  > **Carte interne — ne pas restituer sans texte reçu** : L'art. 35.3 RGPD cite des cas où l'AIPD est « en particulier » requise
  > (même lecture, même réserve) : décisions fondées sur une évaluation
  > automatisée systématique et approfondie ; traitement à grande échelle de
  > données de l'art. 9.1 ou de l'art. 10 ; surveillance systématique à
  > grande échelle d'une zone accessible au public.
- **Ordre d'analyse entre les listes CNIL et les critères G29/CEPD** — délibérations CNIL n° 2018-327 et n° 2019-118 (cnil.fr, versions datées).
    > Sortie sans texte reçu : « Point à vérifier — contenu, nombre de types et ordre d'application des listes CNIL (AIPD requise / non requise) — délibérations CNIL n° 2018-327 et n° 2019-118, à consulter sur cnil.fr, version datée ».
    > **Carte interne — ne pas restituer sans texte reçu** : Ordre d'analyse : **liste CNIL « AIPD obligatoire »** (dispense de
    > raisonner) → **liste CNIL « AIPD non requise »** (dispense inverse) →
    > **critères G29/CEPD** hors listes. Les deux listes se vérifient en ligne
    > à chaque usage, versions **datées**. Repères affichés sur cnil.fr le
    > 2026-12-10 (à relire en session avant usage) :
    > - délibération CNIL n° 2018-327 du 11 octobre 2018 : liste des types
    > d'opérations pour lesquelles une AIPD est requise (14 types ; liste
    > non exhaustive) ;
    > - délibération CNIL n° 2019-118 du 12 septembre 2019 : liste des types
    > d'opérations pour lesquelles une AIPD n'est pas requise. ⚠️ Écart de
    > décompte non résolu : 11 entrées comptées dans le PDF lu, 12
    > annoncées ailleurs. **À recompter** sur le PDF ou sur Légifrance
    > avant toute conclusion fondée sur le nombre de types.
    > - Aucune modification ultérieure n'a été constatée sur les pages lues ;
    > cela ne la démontre pas : vérifier.
- **Recommandation de la CNIL en cas de doute** — doctrine CNIL, à consulter sur cnil.fr.
  > Sortie sans texte reçu : « Point à vérifier — portée de la recommandation de la CNIL en cas de doute — doctrine CNIL, à consulter sur cnil.fr ».
  > **Carte interne — ne pas restituer sans texte reçu** : Dans le doute, la CNIL recommande de mener l'AIPD : bonne pratique à
  > distinguer de l'obligation.

### 5.2 Les 9 critères G29/CEPD — règle des 2 critères

Lignes directrices sur l'AIPD du G29, endossées par le CEPD (**version et
date du texte d'origine à vérifier avant usage** : WP248 rév.01, version
du 4 octobre 2017 selon une source indirecte, non lue). Les 9 critères
sont repris de la page CNIL « Ce qu'il faut savoir sur l'analyse d'impact »
(lue le 2026-12-10 — à relire en session avant usage) :

**Neuf critères d'évaluation du risque** — page CNIL « Ce qu'il faut savoir sur l'analyse d'impact » ; lignes directrices G29/CEPD (WP248), version à confirmer.
> Sortie sans texte reçu : « Point à vérifier — libellé des neuf critères d'évaluation du risque — page CNIL « Ce qu'il faut savoir sur l'analyse d'impact » ; lignes directrices G29/CEPD (WP248), version à confirmer ».
> **Carte interne — ne pas restituer sans texte reçu** : 1. évaluation / scoring (y compris le profilage) ;
> 2. décision automatique avec effet légal ou similaire ;
> 3. surveillance systématique ;
> 4. collecte de données sensibles ou de données à caractère hautement
> personnel ;
> 5. collecte de données personnelles à large échelle ;
> 6. croisement de données ;
> 7. personnes vulnérables (patients, personnes âgées, enfants, etc.) ;
> 8. usage innovant (utilisation d'une nouvelle technologie) ;
> 9. exclusion du bénéfice d'un droit ou d'un contrat.

**Règle des 2 critères et appréciation du risque élevé** — page CNIL « Ce qu'il faut savoir sur l'analyse d'impact ».
> Sortie sans texte reçu : « Point à vérifier — règle des deux critères et appréciation du risque élevé — page CNIL « Ce qu'il faut savoir sur l'analyse d'impact » ; lignes directrices G29/CEPD (WP248) ».
> **Carte interne — ne pas restituer sans texte reçu** : **Règle des 2 critères** (même page CNIL) : au moins deux critères
> remplis, ou un critère mais un risque élevé apprécié par le responsable de
> traitement → AIPD requise. L'appréciation se motive, dans un sens comme
> dans l'autre. Les libellés du texte du G29 lui-même restent à confirmer.

### 5.3 Cas types en collectivité

- **Vidéoprotection étendue** — volet autorisation → **BASCULE vers `dpm-fpt`** (disponibilité à indiquer ; si absent : limite signalée, fond non traité).
- **Téléservices avec comptes ou profils** d'usagers.
- **Action sociale** (CCAS).
- **Dispositifs scolaires et périscolaires** (ENT, portails familles, biométrie de cantine — régime spécifique à vérifier).
- **Géolocalisation** (véhicules, agents, applications) ; volet RH → **BASCULE vers `drh-fpt`** (disponibilité à indiquer ; si absent : limite signalée, fond non traité).
  > Sortie sans texte reçu : « Point à vérifier — niveau de risque et critères atteints par les cas types de collectivité — listes CNIL en vigueur (délibérations n° 2018-327 et n° 2019-118) et critères G29/CEPD ».
  > **Carte interne — ne pas restituer sans texte reçu** : - **Vidéoprotection étendue** (surveillance systématique de la voie
  > publique, souvent grande échelle) — volet autorisation → `dpm-fpt`.
  > - **Téléservices avec comptes ou profils** d'usagers (évaluation +
  > grande échelle possibles).
  > - **Action sociale** (CCAS : données sensibles + personnes vulnérables —
  > souvent 2 critères d'emblée).
  > - **Dispositifs scolaires et périscolaires** (mineurs + échelle ; ENT,
  > portails familles, biométrie de cantine — régime spécifique à vérifier).
  > - **Géolocalisation** (véhicules, agents, applications) : surveillance
  > systématique probable ; volet RH → frontière `drh-fpt`.

Confronter chaque cas aux listes CNIL en vigueur avant de conclure.

### 5.4 Réalisation — méthode CNIL (PIA)

- **Contenu minimal de l'analyse** — RGPD, art. 35.7.
  > Sortie sans texte reçu : « Point à vérifier — contenu minimal de l'AIPD — RGPD, art. 35.7 ».
  > **Carte interne — ne pas restituer sans texte reçu** : **Contenu minimal de l'analyse** (art. 35.7 RGPD, texte lu sur cnil.fr le
  > 2026-12-10 — à relire en session avant usage) :
  > - a) description systématique des opérations envisagées et de leurs
  > finalités, y compris, le cas échéant, l'intérêt légitime poursuivi ;
  > - b) évaluation de la nécessité et de la proportionnalité des opérations
  > au regard des finalités ;
  > - c) évaluation des risques pour les droits et libertés des personnes
  > concernées ;
  > - d) mesures envisagées face aux risques, y compris les garanties,
  > mesures et mécanismes de sécurité, pour assurer la protection des
  > données et apporter la preuve du respect du règlement.
- **Quatre parties de l'AIPD (méthode CNIL) et rattachement du contenu de l'art. 35.7** — page cnil.fr à consulter.
  > Sortie sans texte reçu : « Point à vérifier — quatre parties de l'AIPD et rattachement du contenu de l'art. 35.7 — méthode CNIL (PIA), page cnil.fr à consulter ; RGPD, art. 35.7 ».
  > **Carte interne — ne pas restituer sans texte reçu** : **Quatre parties** (méthode CNIL) : contexte (description du
  > traitement) ; principes fondamentaux (finalité, minimisation, durées,
  > information, droits — conformité de fond) ; risques (sécurité : accès
  > illégitime, modification non désirée, disparition — vraisemblance ×
  > gravité) ; validation (décision du responsable de traitement). Le
  > contenu de l'art. 35.7 se range dans ces parties ; vérifier que a) à d)
  > y figurent.
- **Outil PIA de la CNIL** — guide et outil PIA de la CNIL, version à dater.
  > Sortie sans texte reçu : « Point à vérifier — statut de l'outil PIA de la CNIL (recommandé ou non) — guide et outil PIA de la CNIL, version à dater ».
  > **Carte interne — ne pas restituer sans texte reçu** : **Outil PIA de la CNIL** : logiciel libre recommandé, non obligatoire.
  > Version à dater si citée.
- **Moment de réalisation de l'AIPD ; AIPD de régularisation** — RGPD, art. 35.1.
  > Sortie sans texte reçu : « Point à vérifier — moment de réalisation de l'AIPD et AIPD de régularisation — RGPD, art. 35.1 ».
  > **Carte interne — ne pas restituer sans texte reçu** : L'AIPD se mène **AVANT la mise en œuvre** du traitement. Projet déjà
  > déployé : AIPD de régularisation, l'écart se signale au responsable de
  > traitement.
- **Rôle du DPO dans l'AIPD** — RGPD, art. 35.2 et art. 39 ; garde-fou `SKILL.md` §5.2.a.
  > Sortie sans texte reçu : « Point à vérifier — rôle du DPO dans l'AIPD (conseil, rédaction, validation) et formalisation de son avis — RGPD, art. 35.2 et art. 39 ; doctrine CNIL ».
  > **Carte interne — ne pas restituer sans texte reçu** : **Conseil du DPO** : le responsable de traitement demande conseil au
  > DPO, si un DPO est désigné (art. 35.2 RGPD, texte lu sur cnil.fr le
  > 2026-12-10 — à relire en session avant usage). Le texte ne parle pas
  > d'« avis écrit » : la formalisation de l'avis dans l'AIPD est une bonne
  > pratique de traçabilité. Le DPO conseille ; il ne rédige pas l'AIPD à la
  > place du responsable de traitement et ne la « valide » pas (garde-fou
  > `SKILL.md` §5.2.a).
- Mesures de sécurité évaluées ici, définies ailleurs →
  `securite-traitements.md`.
- **Révision de l'AIPD** — RGPD, art. 35 — à confirmer en version consolidée.
  > Sortie sans texte reçu : « Point à vérifier — obligation de révision de l'AIPD en cas d'évolution du traitement — RGPD, art. 35 — à confirmer en version consolidée ».
  > **Carte interne — ne pas restituer sans texte reçu** : **Révision** : à chaque évolution substantielle du traitement (finalité,
  > périmètre, technologie, sous-traitant) et à échéance régulière (bonne
  > pratique : revue périodique, à intégrer au plan d'action →
  > `gouvernance-registre.md`).

### 5.5 Consultation préalable de la CNIL (art. 36 RGPD — à confirmer)

- **Déclencheur RGPD de la consultation préalable** — RGPD, art. 36.1.
  > Sortie sans texte reçu : « Point à vérifier — déclencheur de la consultation préalable de la CNIL — RGPD, art. 36.1 ».
  > **Carte interne — ne pas restituer sans texte reçu** : **Déclencheur RGPD** : l'AIPD indique que le traitement présenterait un
  > risque élevé si le responsable de traitement ne prenait pas de mesures
  > pour l'atténuer (art. 36.1 RGPD, texte lu sur cnil.fr le 2026-12-10 — à
  > relire en session avant usage). « Risque résiduel élevé » en est une
  > paraphrase fidèle.
- **Délais de la consultation préalable** — RGPD, art. 36.2.
  > Sortie sans texte reçu : « Point à vérifier — délais de réponse de la CNIL à la consultation préalable — RGPD, art. 36.2 ».
  > **Carte interne — ne pas restituer sans texte reçu** : **Délais** (art. 36.2, même lecture et même réserve) : avis écrit de la
  > CNIL dans un délai maximum de huit semaines à compter de la réception de
  > la demande, prolongeable de six semaines selon la complexité ; le
  > responsable est informé de la prolongation et de ses motifs dans le
  > mois ; délais suspendus jusqu'à obtention des informations demandées.
- **Dossier de consultation préalable** — RGPD, art. 36.3.
  > Sortie sans texte reçu : « Point à vérifier — contenu du dossier de consultation préalable — RGPD, art. 36.3 ».
  > **Carte interne — ne pas restituer sans texte reçu** : **Dossier** (art. 36.3, même lecture et même réserve) : responsabilités
  > respectives (responsable, responsables conjoints, sous-traitants) ;
  > finalités et moyens ; mesures et garanties prévues ; coordonnées du DPO
  > le cas échéant ; l'AIPD ; toute autre information demandée par la CNIL.
- **Effet de la consultation préalable sur la mise en œuvre du traitement** — RGPD, art. 36.
  > Sortie sans texte reçu : « Point à vérifier — effet de la consultation préalable sur la mise en œuvre du traitement — RGPD, art. 36 ».
  > **Carte interne — ne pas restituer sans texte reçu** : La consultation précède la mise en œuvre ; le traitement attend.
- **Régime Police-Justice** : analyse d'impact et consultation préalable — loi 78-17, art. 90 (LEGIARTI000037817631), art. 33 et art. 34. Sécurité et journalisation du titre III : `securite-traitements.md`.
  > Sortie sans texte reçu : « Point à vérifier — consultation préalable et analyse d'impact en Police-Justice (déclencheurs, délais, destinataire) — loi 78-17, art. 90 (LEGIARTI000037817631), art. 33 et art. 34 ».
  > **Carte interne — ne pas restituer sans texte reçu** : **Régime Police-Justice** : analyse d'impact et consultation préalable
  > relèvent de l'art. 90 de la loi 78-17 (LEGIARTI000037817631, relevé le
  > 2026-12-10 — à relire en session avant usage). Traitement pour le compte
  > de l'État : l'analyse est adressée à la CNIL avec la demande d'avis de
  > l'art. 33 de la loi. Autres cas (une commune, par exemple) :
  > consultation préalable de la CNIL 1° si l'analyse indique un risque
  > élevé en l'absence de mesures d'atténuation, 2° si le type de traitement
  > présente des risques élevés (nouveaux mécanismes, technologies ou
  > procédures) ; délais de l'art. 34 de la loi. Ce déclencheur diffère de
  > l'art. 36 RGPD : ne pas transposer la logique RGPD. Sécurité et
  > journalisation du titre III : `securite-traitements.md`.
- **Alternatives à la consultation préalable** — RGPD, art. 36.1.
  > Sortie sans texte reçu : « Point à vérifier — déclencheur de la consultation préalable de la CNIL — RGPD, art. 36.1 ».
  > **Carte interne — ne pas restituer sans texte reçu** : Alternative à instruire d'abord : renforcer les mesures pour ramener le
  > risque résiduel à un niveau acceptable.

## 6. Procédures et délais

1. **Opportunité** : dérouler §5.1-§5.3 ; tracer la conclusion même
   négative (accountability → `gouvernance-registre.md`).
2. **Cadrage** : responsable de traitement désigné, équipe (métier, DSI,
   sous-traitant), calendrier **avant mise en œuvre**.
3. **Réalisation** : quatre parties (§5.4) ; éléments du sous-traitant
   exigés au titre de l'assistance art. 28 —
   → `sous-traitance-transferts.md`.
4. **Avis du DPO** : écrit, joint à l'AIPD.
5. **Validation** : décision du responsable de traitement (accepter les
   risques résiduels, renforcer, renoncer).
6. **Si risque résiduel élevé** : consultation préalable CNIL (§5.5).
   (Sortie sans texte reçu : « Point à vérifier — déclencheur de la
   consultation préalable de la CNIL — RGPD, art. 36.1 ».)
7. **Vie du traitement** : révision sur évolution ; lien registre
   (→ `gouvernance-registre.md`) et sécurité (→ `securite-traitements.md`).

Les délais de la consultation préalable (§5.5) se citent avec leur réserve
« à relire en session avant usage » ; aucun autre délai chiffré ne se cite
de mémoire.

## 7. Déclencheurs de vérification

Appliquer le socle-sources (`socle-sources-verification.md`) avant de
conclure sur :

- **caractère obligatoire** d'une AIPD (matrice §2.2 : ligne dédiée —
  vérification systématique des listes CNIL, versions datées) ;
- libellé et portée des **critères CEPD** (version des lignes directrices) ;
- **régime Police-Justice** et son analyse d'impact spécifique (loi 78-17,
  jamais de mémoire) ;
- procédure et délais de la **consultation préalable** (art. 36 RGPD ;
  art. 90 de la loi 78-17 en Police-Justice) ;
- régimes sectoriels particuliers (biométrie scolaire, vidéoprotection —
  textes à vérifier) ;
- toute base légale ou durée reprise dans l'AIPD (matrice §2.2).

## 8. Pièges & confusions fréquentes

- **Moment de réalisation de l'AIPD par rapport au déploiement** — RGPD, art. 35.
  > Sortie sans texte reçu : « Point à vérifier — AIPD réalisée après le déploiement — RGPD, art. 35.1 ».
  > **Carte interne — ne pas restituer sans texte reçu** : **AIPD faite après le déploiement** — Régulariser, le dire, et corriger le circuit projet pour la suite. Contraire à la logique de l'art. 35.
- **AIPD et fiche de registre** — RGPD, art. 35.7 ; pointeur → `gouvernance-registre.md`.
  > Sortie sans texte reçu : « Point à vérifier — contenu minimal de l'AIPD par rapport à la fiche de registre — RGPD, art. 35.7 ».
  > **Carte interne — ne pas restituer sans texte reçu** : **AIPD confondue avec la fiche de registre** : la fiche décrit, l'AIPD
  > évalue les risques → `gouvernance-registre.md`.
- **« On a toujours fait comme ça »** — traitements antérieurs à 2018 et obligation d'AIPD — RGPD, art. 35.1.
  > Sortie sans texte reçu : « Point à vérifier — application de l'obligation d'AIPD aux traitements antérieurs à 2018 — RGPD, art. 35.1 ».
  > **Carte interne — ne pas restituer sans texte reçu** : **« On a toujours fait comme ça »** : l'ancienneté d'un traitement ne
  > dispense de rien ; les traitements antérieurs à 2018 restent soumis à
  > l'obligation si le risque est élevé.
- **AIPD générique du sous-traitant** — valeur d'un document éditeur au regard de l'AIPD du responsable de traitement.
  > Sortie sans texte reçu : « Point à vérifier — valeur d'une AIPD fournie par le sous-traitant — RGPD, art. 35.1 ; doctrine CNIL ».
  > **Carte interne — ne pas restituer sans texte reçu** : **AIPD générique du sous-traitant** : un document éditeur non
  > contextualisé ne vaut pas AIPD du responsable de traitement. Il sert
  > d'intrant ; l'analyse se refait sur le traitement réel de la
  > collectivité.
- **Régime Police-Justice et trame RGPD** — loi 78-17, art. 90 (LEGIARTI000037817631), §5.5.
  > Sortie sans texte reçu : « Point à vérifier — analyse d'impact et consultation préalable en Police-Justice — loi 78-17, art. 90 (LEGIARTI000037817631) ».
  > **Carte interne — ne pas restituer sans texte reçu** : **Oublier le régime Police-Justice** : analyse d'impact et consultation
  > préalable propres au titre III (art. 90 de la loi 78-17, §5.5) — ne pas
  > plaquer la trame ni le déclencheur RGPD.
- **DPO rédacteur-valideur** — répartition des rôles dans l'AIPD (§5.2.a).
  > Sortie sans texte reçu : « Point à vérifier — répartition des rôles entre DPO et responsable de traitement dans l'AIPD — RGPD, art. 35.2 et art. 38.6 ».
  > **Carte interne — ne pas restituer sans texte reçu** : **DPO rédacteur-valideur** : cumul à écarter ; le DPO conseille et rend
  > un avis, le responsable de traitement porte et valide (§5.2.a).
- **Absence d'AIPD et traçabilité de la conclusion** — RGPD, art. 35.1.
  > Sortie sans texte reçu : « Point à vérifier — condition de l'obligation d'AIPD et moment de sa réalisation — RGPD, art. 35.1 ».
  > **Carte interne — ne pas restituer sans texte reçu** : **« Pas d'AIPD » sans trace écrite** : l'absence d'AIPD se motive et se
  > documente.

## 9. Données / références à vérifier

Ne jamais citer de mémoire sans réserve :

- Art. 35 et 36 RGPD — structure stable, citer avec « à confirmer en
  version consolidée » sauf vérification en session. Les art. 35.1, 35.2,
  35.3, 35.7, 36.1, 36.2 et 36.3 ont été lus sur cnil.fr le 2026-12-10 :
  provenance de la review, non vérification de session — à relire avant
  usage.
- Loi 78-17 (analyse d'impact Police-Justice, titre III) : art. 90
  (LEGIARTI000037817631) relevé le 2026-12-10 sur Légifrance, version du
  texte au 2026-10-01 — à relire en session avant usage. **Aucun autre
  article de mémoire.**
- **Listes CNIL** : délibérations n° 2018-327 (11/10/2018) et n° 2019-118
  (12/09/2019) telles qu'affichées sur cnil.fr le 2026-12-10, version
  **datée**, à relire en session. Écart de décompte de la liste « non
  requise » (11 contre 12) : à recompter.
- **Neuf critères et règle des deux critères** : source CNIL lue le
  2026-12-10 (page « Ce qu'il faut savoir sur l'analyse d'impact ») ;
  **lignes directrices G29/CEPD** (WP248) : version et date à confirmer
  avant de citer le texte d'origine.
- Outil PIA et guides CNIL : version à dater.

## 10. Livrables

- **Trame AIPD** (méthode CNIL, quatre parties) → `assets/aipd-modele.md`.
  Éléments obligatoires : description, nécessité et proportionnalité,
  risques, mesures (art. 35.7 a) à d), §5.4), puis **conseil du DPO**
  (art. 35.2) et décision du responsable de traitement, qui ne sont pas des
  éléments de l'art. 35.7.
- **Avis DPO** (opportunité ou avis formalisé dans l'AIPD) →
  `assets/avis-dpo-modele.md`. Comporte toujours : rappel du rôle
  consultatif, analyse, niveau de risque, recommandation au responsable de
  traitement.
- **Note d'opportunité** (AIPD requise ou non) : pas de générateur dédié ;
  motiver par listes CNIL datées + critères CEPD + conclusion tracée. Cas
  incomplet → brouillon `[INCOMPLET]`, champs manquants listés
  (`SKILL.md` §6).

## 11. Double échelle [risque / confiance]

- **Pédagogie de la méthode, outil PIA** — niveaux de risque et de confiance à fixer d'après le texte lu en session.
  > **Carte interne — ne pas restituer sans texte reçu** : **Pédagogie de la méthode, outil PIA** : risque faible, confiance
  > stable → réponse directe.
- **Opportunité d'une AIPD** — niveaux de risque et de confiance à fixer d'après les listes CNIL lues et datées en session.
  > **Carte interne — ne pas restituer sans texte reçu** : **Opportunité d'une AIPD** : risque moyen à élevé (une AIPD manquante
  > expose à sanction), confiance « à vérifier » → listes CNIL vérifiées et
  > datées avant conclusion.
- **AIPD sur données sensibles, mineurs, action sociale, surveillance** — niveaux de risque et de confiance à fixer d'après le texte lu en session.
  > **Carte interne — ne pas restituer sans texte reçu** : **AIPD sur données sensibles, mineurs, action sociale, surveillance** :
  > risque élevé → citation de source, réserve « à confirmer ».
- **Consultation préalable, frontière Police-Justice** — niveaux de risque et de confiance à fixer d'après le texte lu en session ; croiser `relations-cnil.md` ; → **BASCULE vers `recherche-juridique`** (disponibilité à indiquer ; si absent : limite signalée, fond non traité).
  > **Carte interne — ne pas restituer sans texte reçu** : **Consultation préalable, frontière Police-Justice** : risque critique →
  > double vérification ; abstention si le doute persiste ; croiser
  > `relations-cnil.md` et `recherche-juridique`.


## 12. Checklist de branche

1. Régime identifié — analyse d'impact Police-Justice envisagée si finalité
   pénale (STOP RÉGIME) ?
2. Responsable de traitement et porteur de l'AIPD (texte lu en session) ?
   > **Carte interne — ne pas restituer sans texte reçu** : Responsable de traitement désigné — l'AIPD portée par lui, pas par le
   > DPO ni le sous-traitant ?
3. Listes CNIL consultées et **datées** avant conclusion d'opportunité ?
4. Critères CEPD comptés, version des lignes directrices datée ?
5. Conclusion d'opportunité **tracée**, y compris négative ?
6. Moment de réalisation de l'AIPD par rapport à la mise en œuvre (texte lu en session) ?
   > **Carte interne — ne pas restituer sans texte reçu** : AIPD menée (ou replanifiée) **avant** mise en œuvre — régularisation
   > signalée sinon ?
7. Rôle du DPO et forme de son avis (garde-fou §5.2.a) ?
   > **Carte interne — ne pas restituer sans texte reçu** : Avis du DPO formalisé, distinct de la validation (garde-fou §5.2.a) ?
8. Risque résiduel et consultation préalable : texte applicable lu en session (art. 36 RGPD ; art. 90 de la loi 78-17 en Police-Justice) ?
   > **Carte interne — ne pas restituer sans texte reçu** : Risque résiduel élevé → consultation préalable envisagée (art. 36
   > RGPD, ou art. 90 de la loi 78-17 en Police-Justice), modalités à
   > vérifier ?
9. Personnes vulnérables ou données sensibles : niveau de risque (échelle §5.1) ?
   > **Carte interne — ne pas restituer sans texte reçu** : Personnes vulnérables ou données sensibles → niveau de risque relevé
   > (échelle §5.1) ?
10. Renvois registre / sécurité / sous-traitance faits par pointeur ;
    références avec réserve « à confirmer en version consolidée » ou
    « à relire en session avant usage » ; délibérations CNIL citées avec
    leur date et leur provenance (cnil.fr, 2026-12-10) ?
