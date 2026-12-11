# Branche — Sécurité des traitements

## 1. Périmètre / Exclusions

**Couvre** : les exigences de conformité en matière de sécurité des
traitements (art. 32 RGPD — à confirmer en version consolidée) : sécurité
proportionnée au risque pour les personnes, mesures organisationnelles et
techniques attendues côté conformité, habilitations, traçabilité, sécurité
dès la conception et par défaut, prévention des violations.

**Exclut** : la **mise en œuvre technique** (architecture, PSSI, choix
d'outils, paramétrage) → **BASCULE vers le skill `dsi-fpt`** (disponibilité à indiquer ; si absent : limite signalée, fond non traité) — cette branche fixe les
**exigences** de conformité, pas les solutions techniques ; la gestion d'une
violation avérée → `violations.md` ; les clauses de sécurité contractuelles
et la chaîne de sous-traitance → `sous-traitance-transferts.md` ; le fond
des référentiels ANSSI → doctrine d'appui seulement
(`socle-sources-verification.md` §1).

## 2. Questions couvertes

- Quelles mesures exiger pour ce traitement, ce logiciel, ce téléservice ?
- Le niveau de sécurité actuel est-il proportionné au risque ?
- Comment organiser habilitations et revues d'accès ? Départ d'un agent ?
- Quelle traçabilité pour les accès aux données sensibles ?
- Qui fait quoi entre DPO, RSSI et DSI ?
- Que regarde la CNIL en contrôle ? Comment intégrer la sécurité dès la
  conception d'un projet ?

## 3. Arbre de traitement

1. **Question** : quel traitement, quelles données, quel risque pour les
   **personnes** ?
2. **Variables à lever** (§4) : sensibilité, échelle, vulnérabilité,
   existant sécurité, acteurs (DSI, RSSI, prestataires).
3. **Décision** : évaluer le risque pour les personnes → confronter aux
   mesures socles (doctrine CNIL datée) → identifier les écarts → formuler
   les **exigences** (pas les solutions) → répartir les rôles (§5.5) ;
   mise en œuvre technique → **BASCULE vers `dsi-fpt`** (disponibilité à indiquer ; si absent : limite signalée, fond non traité).
4. **Vérification** : matrice §2.2 du `SKILL.md` — art. 32 RGPD (à
   confirmer en version consolidée), référentiels
   CNIL/ANSSI, obligations sectorielles : socle-sources.
5. **Livrable** : avis DPO (§10) ; projet nouveau à risque → `aipd.md`.

## 4. Variables à lever

- **Régime applicable** : RGPD ou Police-Justice (STOP RÉGIME, `SKILL.md` §5.2.b). Exigences de journalisation et de sécurité du titre III de la loi 78-17 — art. 101 (LEGIARTI000037817668) et art. 99 (LEGIARTI000037817663).
  > Sortie sans texte reçu : « Point à vérifier — exigences de journalisation et de sécurité du titre III de la loi 78-17 — loi 78-17, art. 101 (LEGIARTI000037817668) et art. 99 (LEGIARTI000037817663) ».
  > **Carte interne — ne pas restituer sans texte reçu** : **Régime applicable** : RGPD ou Police-Justice (STOP RÉGIME, `SKILL.md`
  > §5.2.b) — les exigences de journalisation diffèrent notamment. Titre III
  > de la loi 78-17 : journal de chaque traitement automatisé (collecte,
  > modification, consultation, communication, y compris transferts,
  > interconnexion, effacement) — art. 101 (LEGIARTI000037817668) ; mesures
  > de sécurité — art. 99 (LEGIARTI000037817663) ; relevés sur Légifrance le
  > 2026-12-10, à relire en session avant usage.
- **Responsable de traitement** et opérateur technique (DSI interne, EPCI
  mutualisé, prestataire → `sous-traitance-transferts.md`).
- **Données** : catégories, données sensibles, NIR, données pénales ?
- **Personnes** : mineurs, bénéficiaires de l'action sociale, agents ?
- **Échelle et supports** : SI, postes nomades, **papier**, messagerie.
- **Existant** : mots de passe, comptes, sauvegardes, journalisation,
  sensibilisation — état réel, pas déclaré.
- **Obligations sectorielles** : téléservice (RGS — à vérifier), santé,
  social ?

## 5. Règles métier

### 5.1 Proportionnalité au risque pour les personnes

- **Critère d'évaluation du niveau de sécurité** — RGPD, art. 32.1.
  > Sortie sans texte reçu : « Point à vérifier — critère d'évaluation du niveau de sécurité (risque pour les personnes) — RGPD, art. 32.1 ».
  > **Carte interne — ne pas restituer sans texte reçu** : Évalue la sécurité au regard du **risque pour les droits et libertés des
  > personnes concernées**, pas seulement du risque pour le SI ou la
  > collectivité. Un fichier modeste en volume mais sensible (action sociale,
  > santé scolaire) exige un niveau élevé.
- **Grille d'évaluation du risque et pratique de contrôle de la CNIL** — RGPD, art. 32.1 ; doctrine CNIL (guide sécurité), version à dater.
  > Sortie sans texte reçu : « Point à vérifier — grille vraisemblance × gravité et pratique de contrôle de la CNIL — RGPD, art. 32.1 ; doctrine CNIL (guide sécurité), version à dater ».
  > **Carte interne — ne pas restituer sans texte reçu** : Croise vraisemblance et gravité des impacts (accès illégitime,
  > modification, disparition des données) : c'est la grille qui fonde
  > l'exigence, et celle que la CNIL applique.
- **Contenu des exigences de sécurité du traitement** — RGPD, art. 32.1 a à d.
  > Sortie sans texte reçu : « Point à vérifier — contenu des exigences de sécurité du traitement — RGPD, art. 32.1 a à d ».
  > **Carte interne — ne pas restituer sans texte reçu** : **Texte** (art. 32.1 RGPD, lu sur cnil.fr le 2026-12-10 — à relire en
  > session avant usage) : compte tenu de l'état des connaissances, des
  > coûts de mise en œuvre, de la nature, de la portée, du contexte et des
  > finalités du traitement ainsi que des risques pour les droits et libertés
  > des personnes, le responsable et le sous-traitant mettent en œuvre les
  > mesures techniques et organisationnelles appropriées pour garantir un
  > **niveau de sécurité adapté au risque**, y compris entre autres, selon
  > les besoins :
  > - a) la pseudonymisation et le chiffrement ;
  > - b) des moyens garantissant la confidentialité, l'intégrité, la
  > disponibilité et la résilience constantes des systèmes et services ;
  > - c) des moyens permettant de **rétablir la disponibilité des données et
  > l'accès à celles-ci** dans des délais appropriés en cas d'incident
  > physique ou technique ;
  > - d) une procédure de test, d'analyse et d'évaluation régulière de
  > l'efficacité des mesures.
- **Nature de l'obligation de sécurité** — RGPD, art. 32.1 ; qualification doctrinale → **BASCULE vers `recherche-juridique`** (disponibilité à indiquer ; si absent : limite signalée, fond non traité).
  > Sortie sans texte reçu : « Point à vérifier — nature de l'obligation de sécurité (qualification) — qualification doctrinale, à rechercher en session ; RGPD, art. 32.1 ».
  > **Carte interne — ne pas restituer sans texte reçu** : La formule « obligation de moyens renforcée et documentée » est une
  > **qualification doctrinale, non textuelle** : la présenter comme telle,
  > sans la rattacher à l'art. 32 comme si le texte la contenait. Dans tous
  > les cas, l'arbitrage se justifie par écrit (accountability).

### 5.2 Référentiels d'appui

- **Guide sécurité CNIL** — version à dater et à confirmer sur cnil.fr.
  > Sortie sans texte reçu : « Point à vérifier — valeur et version du guide sécurité de la CNIL — guide sécurité CNIL, à dater et confirmer sur cnil.fr ».
  > **Carte interne — ne pas restituer sans texte reçu** : **Guide sécurité CNIL** : référence pivot des attentes de conformité —
  > **dater la version** citée, vérifier s'il en existe une plus récente.
  > Édition 2024 selon une source indirecte, fichier daté 2026-05 : à
  > confirmer sur cnil.fr.
- **Référentiels ANSSI** (hygiène informatique, guides sectoriels) — valeur pour fonder une affirmation normative.
  > Sortie sans texte reçu : « Point à vérifier — valeur des référentiels ANSSI pour fonder une affirmation normative — doctrine d'appui (`socle-sources-verification.md` §1) ».
  > **Carte interne — ne pas restituer sans texte reçu** : **Référentiels ANSSI** (hygiène informatique, guides sectoriels) : appui
  > technique, jamais suffisant seul pour fonder une affirmation normative.
- **Obligations sectorielles (RGS)** — applicabilité aux téléservices ; exigences propres aux téléservices → `secteur-collectivites.md`.
  > Sortie sans texte reçu : « Point à vérifier — applicabilité du RGS aux téléservices — RGS, champ et version à vérifier ».
  > **Carte interne — ne pas restituer sans texte reçu** : **Obligations sectorielles** : téléservices soumis au **RGS** (champ et
  > version à vérifier) ; exigences propres aux téléservices →
  > `secteur-collectivites.md`.

### 5.3 Mesures socles attendues en contrôle

Mesures socles attendues en contrôle — guide sécurité CNIL (version à préciser) :

- **Authentification**
- **Habilitations par profil**
- **Journalisation** des accès et des opérations
- **Chiffrement des postes nomades** et supports mobiles
- **Sauvegardes**
- **Sensibilisation** des agents et élus
- **Papier**
  > Sortie sans texte reçu : « Point à vérifier — mesures socles attendues en contrôle (nature et contenu) — guide sécurité CNIL, version à dater ».
  >
  > Sortie sans texte reçu : « Point à vérifier — application du RGPD aux fichiers papier structurés — RGPD, champ d'application matériel — article à lire en session ».
  > **Carte interne — ne pas restituer sans texte reçu** : Présente ces mesures comme la **doctrine CNIL datée** (guide sécurité,
  > version à préciser), pas comme une liste réglementaire figée :
  >
  > - **Authentification** : comptes individuels, mots de passe robustes
  > (valeurs chiffrées : recommandation CNIL en vigueur, jamais de mémoire),
  > authentification renforcée pour les accès sensibles ou distants.
  > - **Habilitations par profil** : droits alignés sur les missions, pas sur le
  > statut hiérarchique.
  > - **Journalisation** des accès et des opérations, proportionnée.
  > - **Chiffrement des postes nomades** et supports mobiles.
  > - **Sauvegardes** testées, dont une déconnectée.
  > - **Sensibilisation** régulière des agents et élus, documentée.
  > - Ajoute le **papier** : armoires fermant à clé, circuits de parapheurs,
  > destruction sécurisée — le RGPD couvre les fichiers papier structurés.

### 5.4 Habilitations et traçabilité

- Applique le **besoin d'en connaître** et la **revue périodique** des habilitations — RGPD, art. 32.1 ; guide sécurité CNIL, version à dater.
  > Sortie sans texte reçu : « Point à vérifier — besoin d'en connaître et revue périodique des habilitations — RGPD, art. 32.1 ; guide sécurité CNIL, version à dater ».
  > **Carte interne — ne pas restituer sans texte reçu** : Applique le **besoin d'en connaître** : nul n'accède à des données parce
  > que sa fonction est élevée, mais parce que sa mission l'exige — y compris
  > la hiérarchie et les élus.
  > - Impose une **revue périodique** des habilitations ; documente-la.
- **Départs et mobilités d'agents** — circuit RH (fond statutaire → **BASCULE vers `drh-fpt`** (disponibilité à indiquer ; si absent : limite signalée, fond non traité)).
  > Sortie sans texte reçu : « Point à vérifier — traitement des comptes lors des départs et mobilités d'agents — guide sécurité CNIL, version à dater ».
  > **Carte interne — ne pas restituer sans texte reçu** : **Départs et mobilités d'agents** : désactivation des comptes sans
  > délai ; intègre ce point au circuit RH (fond statutaire → `drh-fpt`).
- **Traçabilité des accès aux données sensibles** (social, santé, pénal) — durées de conservation des journaux.
  > Sortie sans texte reçu : « Point à vérifier — traçabilité des accès aux données sensibles et durées de conservation des journaux — guide sécurité CNIL et recommandation CNIL sur la journalisation, à dater ».
  > **Carte interne — ne pas restituer sans texte reçu** : **Traçabilité des accès aux données sensibles** (social, santé, pénal) :
  > journalisation exploitable et contrôlée, pas seulement activée. Durées de
  > conservation des journaux : recommandation CNIL en vigueur, à dater.

### 5.5 Rôles du DPO et mise en œuvre technique

- **Répartition des rôles entre DPO, RSSI et mise en œuvre technique** — RGPD, art. 39 et art. 38.6 ; garde-fou `SKILL.md` §5.2.a ; mise en œuvre technique → **BASCULE vers `dsi-fpt`** (disponibilité à indiquer ; si absent : limite signalée, fond non traité).
  > Sortie sans texte reçu : « Point à vérifier — répartition des rôles entre DPO, RSSI et mise en œuvre technique — RGPD, art. 39 et art. 38.6 ; garde-fou `SKILL.md` §5.2.a ».
  > **Carte interne — ne pas restituer sans texte reçu** : Le DPO **conseille et contrôle** le niveau de sécurité ; le RSSI et la
  > DSI **choisissent et déploient** les solutions. Coopération obligatoire,
  > rôles distincts : jamais d'avis DPO prescrivant un outil.
- **Dialogue entre le DPO et la mise en œuvre technique** — RGPD, art. 39 et art. 38.6 ; → **BASCULE vers `dsi-fpt`** (disponibilité à indiquer ; si absent : limite signalée, fond non traité).
  > Sortie sans texte reçu : « Point à vérifier — répartition des rôles entre DPO, RSSI et mise en œuvre technique — RGPD, art. 39 et art. 38.6 ; garde-fou `SKILL.md` §5.2.a ».
  > **Carte interne — ne pas restituer sans texte reçu** : Formalise le dialogue : le DPO transmet les exigences et le niveau de
  > risque pour les personnes ; la DSI répond par des mesures ; le DPO évalue
  > la couverture du risque, pas la qualité technique intrinsèque.
- Mise en œuvre technique, architecture, PSSI → **BASCULE vers `dsi-fpt`**
  (disponibilité à indiquer ; si absent : limite signalée, fond non traité),
  annoncée avant tout volet technique, jamais regroupée en fin de réponse
  (`SKILL.md` §5.4). Dans une AIPD, `dsi-fpt` **fournit les mesures
  techniques** ; le DPO **conduit** l'AIPD et évalue la couverture du risque.
  Si `dsi-fpt` n'est pas installé : signaler la limite, ne pas prescrire de
  solution technique.

### 5.6 Sécurité dès la conception et par défaut

- **Protection dès la conception et par défaut** — RGPD, art. 25 — à confirmer en version consolidée.
  > Sortie sans texte reçu : « Point à vérifier — contenu de l'exigence de protection dès la conception et par défaut — RGPD, art. 25 — à confirmer en version consolidée ».
  > **Carte interne — ne pas restituer sans texte reçu** : Intègre les exigences de protection **dès la conception** du projet et
  > **par défaut** (art. 25 RGPD — à confirmer en version consolidée) :
  > minimisation native, paramétrages les plus protecteurs par défaut,
  > sécurité pensée avant le choix de l'outil.
- Fais intervenir le DPO **en amont** des projets (cahier des charges, DCE
  → `sous-traitance-transferts.md` §5.3), pas à la mise en service.
- Projet à risque élevé probable → vérifier l'obligation d'AIPD → `aipd.md`.

## 6. Procédures et délais

- **Projet nouveau** : exigences de sécurité au cahier des charges → avis
  DPO avant décision → contrôle avant mise en service.
- **Cycle de vie** : revue périodique des habilitations, tests de
  restauration des sauvegardes, campagnes de sensibilisation — planifier et
  tracer ces échéances (la preuve compte autant que la mesure).
- **Incident de sécurité** : atteinte possible à des données personnelles → basculer immédiatement vers `violations.md` (délai de notification — RGPD, art. 33.1 ; calcul et point de départ traités dans `violations.md`).
  > Sortie sans texte reçu : « Point à vérifier — délai de notification d'une violation et son plafond — RGPD, art. 33.1 ; calcul et point de départ : `violations.md` ».
  > **Carte interne — ne pas restituer sans texte reçu** : **Incident de sécurité** : atteinte possible à des données personnelles
  > → basculer immédiatement vers `violations.md` (délais propres, dont le
  > plafond de 72 h « si possible » de l'art. 33.1 RGPD, lu sur cnil.fr le
  > 2026-12-10 — à relire en session avant usage ; calcul et point de départ
  > traités dans `violations.md`).
- Aucune valeur chiffrée (mot de passe, journaux) citée de mémoire.

## 7. Déclencheurs de vérification

Socle-sources obligatoire (matrice §2.2 du `SKILL.md`) pour : contenu et
portée des art. 25 et 32 RGPD (à confirmer en version consolidée) ; version en vigueur du guide sécurité CNIL et
de toute recommandation chiffrée (mots de passe, journalisation) ;
applicabilité du RGS à un téléservice ; exigences propres au régime
Police-Justice ; obligation d'AIPD (→ `aipd.md`) ; toute sanction CNIL
invoquée comme précédent (→ `relations-cnil.md`).

## 8. Pièges & confusions fréquentes

- **Rapport entre conformité RGPD et sécurité informatique** — RGPD, art. 32.
  > Sortie sans texte reçu : « Point à vérifier — rapport entre conformité RGPD et sécurité informatique — RGPD, art. 32 ».
  > **Carte interne — ne pas restituer sans texte reçu** : Confondre **conformité RGPD et sécurité informatique** : la sécurité est
  > nécessaire mais pas suffisante — un SI sûr peut porter un traitement illicite.
- **Rôle du DPO face au choix des outils et à la PSSI** — RGPD, art. 38.6.
  > Sortie sans texte reçu : « Point à vérifier — conflit d'intérêts du DPO qui choisit les outils ou rédige la PSSI — RGPD, art. 38.6 ; `gouvernance-registre.md` §5.2 ».
  > **Carte interne — ne pas restituer sans texte reçu** : **DPO transformé en RSSI de fait** : rédiger la PSSI ou choisir les
  > outils place le DPO en conflit d'intérêts (art. 38.6 RGPD, texte lu sur
  > cnil.fr le 2026-12-10 ; le texte ne définit pas le conflit, le critère
  > « déterminer finalités et moyens » est doctrinal — voir
  > `gouvernance-registre.md` §5.2).
- **Comptes partagés en mairie (compte commun d'accueil, session ouverte)** — RGPD, art. 32.1 ; guide sécurité CNIL, version à dater.
  > Sortie sans texte reçu : « Point à vérifier — comptes partagés et traçabilité — RGPD, art. 32.1 ; guide sécurité CNIL, version à dater ».
  > **Carte interne — ne pas restituer sans texte reçu** : **Mot de passe partagé « pour aller vite »** en mairie (compte commun
  > d'accueil, session ouverte) : rend toute traçabilité impossible.
- **Accès de la hiérarchie et besoin d'en connaître** — RGPD, art. 32.1 ; guide sécurité CNIL, version à dater.
  > Sortie sans texte reçu : « Point à vérifier — accès de la hiérarchie sans besoin d'en connaître — RGPD, art. 32.1 ; guide sécurité CNIL, version à dater ».
  > **Carte interne — ne pas restituer sans texte reçu** : Accès de la hiérarchie « **parce que chef** » sans besoin d'en connaître :
  > le grade n'est pas une habilitation.
- **Fichiers papier en mairie** — RGPD, champ d'application matériel.
  > Sortie sans texte reçu : « Point à vérifier — application du RGPD aux fichiers papier structurés — RGPD, champ d'application matériel — article à lire en session ».
  > **Carte interne — ne pas restituer sans texte reçu** : **Oublier le papier** : armoires ouvertes, parapheurs en circulation,
  > dossiers sociaux en libre accès.
- **Valeur normative des mesures socles CNIL** — guide sécurité CNIL, version à dater ; RGPD, art. 32.1.
  > Sortie sans texte reçu : « Point à vérifier — valeur normative des mesures socles de la CNIL — guide sécurité CNIL, version à dater ; RGPD, art. 32.1 ».
  > **Carte interne — ne pas restituer sans texte reçu** : Présenter les mesures socles CNIL comme des **obligations réglementaires
  > figées** : doctrine datée, à distinguer de l'exigence de proportionnalité.
- **Certification d'un prestataire** — RGPD, art. 28 et art. 32 ; pointeur → `sous-traitance-transferts.md`.
  > Sortie sans texte reçu : « Point à vérifier — effet de la certification d'un prestataire sur la responsabilité du responsable de traitement — RGPD, art. 28 et art. 32 ».
  > **Carte interne — ne pas restituer sans texte reçu** : Croire la sécurité réglée parce qu'un prestataire est « certifié » : la
  > conformité du responsable reste entière (→ `sous-traitance-transferts.md`).

## 9. Données / références à vérifier

- Art. 25 et 32 RGPD — « à confirmer en version consolidée ». L'art. 32.1
  a été lu sur cnil.fr le 2026-12-10 : provenance de la review, non
  vérification de session — à relire avant usage. L'art. 25 n'a pas été
  lu.
- Dispositions correspondantes de la **loi 78-17** (dont Police-Justice,
  journalisation : art. 99 et 101, §4) — relevées le 2026-12-10, à relire
  en session ; aucune autre de mémoire, vérification en session
  obligatoire.
- **Guide sécurité CNIL** — version à dater à chaque citation.
- **Recommandations CNIL chiffrées** (mots de passe, journaux) — valeur et
  version à vérifier.
- **RGS** et textes d'application aux téléservices — champ et vigueur à vérifier.
- **Référentiels ANSSI** mobilisés — version à dater, valeur non normative.
- Toute **sanction CNIL** citée en illustration — à rechercher en session.

## 10. Livrables

- **Avis DPO** (exigences de sécurité, écarts, recommandations) →
  `assets/avis-dpo-modele.md`.
- Éléments obligatoires : rappel du risque pour les **personnes**, écarts
  constatés vs mesures socles (doctrine datée), exigences hiérarchisées,
  répartition DPO / DSI, niveau de risque, recommandation au responsable de
  traitement — jamais de prescription d'outil (garde-fou §5.2.a du
  `SKILL.md`).
- Besoin d'AIPD ou de fiche de registre → `aipd.md` / `gouvernance-registre.md`.

## 11. Double échelle [risque / confiance]

- **Niveau de risque critique** — questions à poser : données sensibles ou personnes vulnérables sans mesure socle ? Niveau et conduite à fixer d'après le texte lu en session.
  > **Carte interne — ne pas restituer sans texte reçu** : **Risque critique** : données sensibles ou personnes vulnérables sans
  > mesure socle (accès non tracés aux dossiers sociaux, poste nomade non
  > chiffré) → citation obligatoire, abstention si doute.
- **Niveau de risque élevé** — questions à poser : téléservice, comptes partagés sur un SI métier, sauvegarde testée ? Niveau à fixer d'après le texte lu en session.
  > **Carte interne — ne pas restituer sans texte reçu** : **Risque élevé** : téléservice sans authentification robuste, comptes
  > partagés sur un SI métier, absence de sauvegarde testée.
- **Niveau de risque moyen** — questions à poser : écart ponctuel, traitement peu sensible, revue d'habilitations ?
  > **Carte interne — ne pas restituer sans texte reçu** : **Risque moyen** : écart ponctuel sur un traitement peu sensible, revue
  > d'habilitations en retard.
- **Confiance** : « stable » sur la proportionnalité ; « à vérifier » sur
  toute valeur chiffrée ou version de référentiel ; « jurisprudentiel » sur
  l'appréciation du « niveau adapté » en sanction.

## 12. Checklist de branche

1. Base d'évaluation du risque (texte lu en session) ?
   > **Carte interne — ne pas restituer sans texte reçu** : Risque évalué pour les **personnes**, pas seulement pour le SI ?
2. STOP RÉGIME appliqué si finalité pénale possible (`SKILL.md` §5.2.b) ?
3. Responsable de traitement et opérateur technique identifiés ?
4. Statut des mesures socles et version du guide CNIL (datée ou « à vérifier ») ?
   > **Carte interne — ne pas restituer sans texte reçu** : Mesures socles présentées comme **doctrine datée**, version du guide CNIL
   > précisée ou marquée « à vérifier » ?
5. Aucune valeur chiffrée citée de mémoire ?
6. Habilitations : besoin d'en connaître, revue, départs traités ?
7. Le **papier** a-t-il été couvert ?
8. Frontière avec la mise en œuvre technique : **BASCULE vers `dsi-fpt`** (disponibilité à indiquer ; si absent : limite signalée, fond non traité) (§5.4 du `SKILL.md`) ?
   > **Carte interne — ne pas restituer sans texte reçu** : Frontière DPO / DSI respectée : exigences formulées, aucune solution
   > technique prescrite (§5.4 du `SKILL.md`) ?
9. Violation possible → `violations.md` ? AIPD requise → `aipd.md` ?
10. Forme de la conclusion de l'avis (garde-fou §5.2.a) ?
   > **Carte interne — ne pas restituer sans texte reçu** : Avis conclu par une **recommandation** au responsable de traitement
    > (garde-fou §5.2.a) ?
