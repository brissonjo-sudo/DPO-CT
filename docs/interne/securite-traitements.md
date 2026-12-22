# Carte interne — `securite-traitements.md`

> **Hors de la copie déployée du skill.** Ce fichier garde, élément par
> élément, le contenu des règles que la carte présente seulement par leur
> thème et leur formule de sortie. Il sert à la **relecture humaine** de la
> carte. Son contenu n'est pas vérifié ; il n'est pas chargé en session et
> ne fonde aucune sortie (`SKILL.md` §5.3, règle de sortie).


### 4. Variables à lever

- Élément : - **Régime applicable** : RGPD ou Police-Justice (STOP RÉGIME, `SKILL.md` §5.2.b). Exigences de journalisation et de sécurité du titre III de la loi 78-17 — …
  > **Carte interne — ne pas restituer sans texte reçu** : **Régime applicable** : RGPD ou Police-Justice (STOP RÉGIME, `SKILL.md`
  > §5.2.b) — les exigences de journalisation diffèrent notamment. Titre III
  > de la loi 78-17 : journal de chaque traitement automatisé (collecte,
  > modification, consultation, communication, y compris transferts,
  > interconnexion, effacement) — art. 101 (LEGIARTI000037817668) ; mesures
  > de sécurité — art. 99 (LEGIARTI000037817663) ; relevés sur Légifrance le
  > 2026-12-10, à relire en session avant usage.

#### 5.1 Proportionnalité au risque pour les personnes

- Élément : - **Critère d'évaluation du niveau de sécurité** — RGPD, art. 32.1.
  > **Carte interne — ne pas restituer sans texte reçu** : Évalue la sécurité au regard du **risque pour les droits et libertés des
  > personnes concernées**, pas seulement du risque pour le SI ou la
  > collectivité. Un fichier modeste en volume mais sensible (action sociale,
  > santé scolaire) exige un niveau élevé.

- Élément : - **Grille d'évaluation du risque et pratique de contrôle de la CNIL** — RGPD, art. 32.1 ; doctrine CNIL (guide sécurité), version à dater.
  > **Carte interne — ne pas restituer sans texte reçu** : Croise vraisemblance et gravité des impacts (accès illégitime,
  > modification, disparition des données) : c'est la grille qui fonde
  > l'exigence, et celle que la CNIL applique.

- Élément : - **Contenu des exigences de sécurité du traitement** — RGPD, art. 32.1 a à d.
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

- Élément : - **Nature de l'obligation de sécurité** — RGPD, art. 32.1 ; qualification doctrinale → **BASCULE vers `recherche-juridique`** (disponibilité à indiquer ; si…
  > **Carte interne — ne pas restituer sans texte reçu** : La formule « obligation de moyens renforcée et documentée » est une
  > **qualification doctrinale, non textuelle** : la présenter comme telle,
  > sans la rattacher à l'art. 32 comme si le texte la contenait. Dans tous
  > les cas, l'arbitrage se justifie par écrit (accountability).

#### 5.2 Référentiels d'appui

- Élément : - **Guide sécurité CNIL** — version à dater et à confirmer sur cnil.fr.
  > **Carte interne — ne pas restituer sans texte reçu** : **Guide sécurité CNIL** : référence pivot des attentes de conformité —
  > **dater la version** citée, vérifier s'il en existe une plus récente.
  > Édition 2024 selon une source indirecte, fichier daté 2026-05 : à
  > confirmer sur cnil.fr.

- Élément : - **Référentiels ANSSI** (hygiène informatique, guides sectoriels) — valeur pour fonder une affirmation normative.
  > **Carte interne — ne pas restituer sans texte reçu** : **Référentiels ANSSI** (hygiène informatique, guides sectoriels) : appui
  > technique, jamais suffisant seul pour fonder une affirmation normative.

- Élément : - **Guide ANSSI sur l'IA générative reliée à un corpus documentaire** (ANSSI-PA-119) — données ingérées, droits d'accès, journaux, conservation ; …
  > **Carte interne — ne pas restituer sans texte reçu** : ANSSI-PA-119,
  > version 1.0 du 13 octobre 2026, lu le 2026-12-22 (PDF, site de l'ANSSI) —
  > à relire en session avant usage. Le guide se dit sans caractère normatif,
  > sauf disposition réglementaire contraire, et ses recommandations se
  > choisissent d'après l'analyse de risque. Utiles au DPO :
  > - R4 : corpus limité à la mission ; minimisation et limitation des
  > finalités pour les données personnelles ;
  > - R8 : documents récupérés conformes aux droits effectifs de
  > l'utilisateur ;
  > - R11 et R12 : hébergement de chaque composant ; données admises vers un
  > modèle en SaaS, localisation, conservation, réutilisation, effacement ;
  > - R19 : journaux potentiellement sensibles, accès et durée maîtrisés ;
  > - R22 à R24 : minimisation avant ingestion, anonymisation ou
  > pseudonymisation, durée de conservation, rectification et effacement.
  >
  > ANSSI-PA-102 (IA générative, 29 avril 2024) écarte la protection des
  > données personnelles de son champ : ne pas l'invoquer sur ce volet.

- Élément : - **Obligations sectorielles (RGS)** — applicabilité aux téléservices ; exigences propres aux téléservices → `secteur-collectivites.md`.
  > **Carte interne — ne pas restituer sans texte reçu** : **Obligations sectorielles** : téléservices soumis au **RGS** (champ et
  > version à vérifier) ; exigences propres aux téléservices →
  > `secteur-collectivites.md`.

#### 5.3 Mesures socles attendues en contrôle

- Élément : - **Papier**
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

#### 5.4 Habilitations et traçabilité

- Élément : - Applique le **besoin d'en connaître** et la **revue périodique** des habilitations — RGPD, art. 32.1 ; guide sécurité CNIL, version à dater.
  > **Carte interne — ne pas restituer sans texte reçu** : Applique le **besoin d'en connaître** : nul n'accède à des données parce
  > que sa fonction est élevée, mais parce que sa mission l'exige — y compris
  > la hiérarchie et les élus.
  > - Impose une **revue périodique** des habilitations ; documente-la.

- Élément : - **Départs et mobilités d'agents** — circuit RH (fond statutaire → **BASCULE vers `drh-fpt`** (disponibilité à indiquer ; si absent : limite signalée, fond …
  > **Carte interne — ne pas restituer sans texte reçu** : **Départs et mobilités d'agents** : désactivation des comptes sans
  > délai ; intègre ce point au circuit RH (fond statutaire → `drh-fpt`).

- Élément : - **Traçabilité des accès aux données sensibles** (social, santé, pénal) — durées de conservation des journaux.
  > **Carte interne — ne pas restituer sans texte reçu** : **Traçabilité des accès aux données sensibles** (social, santé, pénal) :
  > journalisation exploitable et contrôlée, pas seulement activée. Durées de
  > conservation des journaux : recommandation CNIL en vigueur, à dater.

#### 5.5 Rôles du DPO et mise en œuvre technique

- Élément : - **Répartition des rôles entre DPO, RSSI et mise en œuvre technique** — RGPD, art. 39 et art. 38.6 ; garde-fou `SKILL.md` §5.2.a ; mise en œuvre technique →…
  > **Carte interne — ne pas restituer sans texte reçu** : Le DPO **conseille et contrôle** le niveau de sécurité ; le RSSI et la
  > DSI **choisissent et déploient** les solutions. Coopération obligatoire,
  > rôles distincts : jamais d'avis DPO prescrivant un outil.

- Élément : - **Dialogue entre le DPO et la mise en œuvre technique** — RGPD, art. 39 et art. 38.6 ; → **BASCULE vers `dsi-fpt`** (disponibilité à indiquer ; si absent :…
  > **Carte interne — ne pas restituer sans texte reçu** : Formalise le dialogue : le DPO transmet les exigences et le niveau de
  > risque pour les personnes ; la DSI répond par des mesures ; le DPO évalue
  > la couverture du risque, pas la qualité technique intrinsèque.

#### 5.6 Sécurité dès la conception et par défaut

- Élément : - **Protection dès la conception et par défaut** — RGPD, art. 25 — à confirmer en version consolidée.
  > **Carte interne — ne pas restituer sans texte reçu** : Intègre les exigences de protection **dès la conception** du projet et
  > **par défaut** (art. 25 RGPD — à confirmer en version consolidée) :
  > minimisation native, paramétrages les plus protecteurs par défaut,
  > sécurité pensée avant le choix de l'outil.

### 6. Procédures et délais

- Élément : - **Incident de sécurité** : atteinte possible à des données personnelles → basculer immédiatement vers `violations.md` (délai de notification — RGPD, art. 3…
  > **Carte interne — ne pas restituer sans texte reçu** : **Incident de sécurité** : atteinte possible à des données personnelles
  > → basculer immédiatement vers `violations.md` (délais propres, dont le
  > plafond de 72 h « si possible » de l'art. 33.1 RGPD, lu sur cnil.fr le
  > 2026-12-10 — à relire en session avant usage ; calcul et point de départ
  > traités dans `violations.md`).

### 8. Pièges & confusions fréquentes

- Élément : - **Rapport entre conformité RGPD et sécurité informatique** — RGPD, art. 32.
  > **Carte interne — ne pas restituer sans texte reçu** : Confondre **conformité RGPD et sécurité informatique** : la sécurité est
  > nécessaire mais pas suffisante — un SI sûr peut porter un traitement illicite.

- Élément : - **Rôle du DPO face au choix des outils et à la PSSI** — RGPD, art. 38.6.
  > **Carte interne — ne pas restituer sans texte reçu** : **DPO transformé en RSSI de fait** : rédiger la PSSI ou choisir les
  > outils place le DPO en conflit d'intérêts (art. 38.6 RGPD, texte lu sur
  > cnil.fr le 2026-12-10 ; le texte ne définit pas le conflit, le critère
  > « déterminer finalités et moyens » est doctrinal — voir
  > `gouvernance-registre.md` §5.2).

- Élément : - **Comptes partagés en mairie (compte commun d'accueil, session ouverte)** — RGPD, art. 32.1 ; guide sécurité CNIL, version à dater.
  > **Carte interne — ne pas restituer sans texte reçu** : **Mot de passe partagé « pour aller vite »** en mairie (compte commun
  > d'accueil, session ouverte) : rend toute traçabilité impossible.

- Élément : - **Accès de la hiérarchie et besoin d'en connaître** — RGPD, art. 32.1 ; guide sécurité CNIL, version à dater.
  > **Carte interne — ne pas restituer sans texte reçu** : Accès de la hiérarchie « **parce que chef** » sans besoin d'en connaître :
  > le grade n'est pas une habilitation.

- Élément : - **Fichiers papier en mairie** — RGPD, champ d'application matériel.
  > **Carte interne — ne pas restituer sans texte reçu** : **Oublier le papier** : armoires ouvertes, parapheurs en circulation,
  > dossiers sociaux en libre accès.

- Élément : - **Valeur normative des mesures socles CNIL** — guide sécurité CNIL, version à dater ; RGPD, art. 32.1.
  > **Carte interne — ne pas restituer sans texte reçu** : Présenter les mesures socles CNIL comme des **obligations réglementaires
  > figées** : doctrine datée, à distinguer de l'exigence de proportionnalité.

- Élément : - **Certification d'un prestataire** — RGPD, art. 28 et art. 32 ; pointeur → `sous-traitance-transferts.md`.
  > **Carte interne — ne pas restituer sans texte reçu** : Croire la sécurité réglée parce qu'un prestataire est « certifié » : la
  > conformité du responsable reste entière (→ `sous-traitance-transferts.md`).

### 11. Double échelle [risque / confiance]

- Élément : - **Niveau de risque critique** — questions à poser : données sensibles ou personnes vulnérables sans mesure socle ? Niveau et conduite à fixer d'après le te…
  > **Carte interne — ne pas restituer sans texte reçu** : **Risque critique** : données sensibles ou personnes vulnérables sans
  > mesure socle (accès non tracés aux dossiers sociaux, poste nomade non
  > chiffré) → citation obligatoire, abstention si doute.

- Élément : - **Niveau de risque élevé** — questions à poser : téléservice, comptes partagés sur un SI métier, sauvegarde testée ? Niveau à fixer d'après le texte lu en …
  > **Carte interne — ne pas restituer sans texte reçu** : **Risque élevé** : téléservice sans authentification robuste, comptes
  > partagés sur un SI métier, absence de sauvegarde testée.

- Élément : - **Niveau de risque moyen** — questions à poser : écart ponctuel, traitement peu sensible, revue d'habilitations ?
  > **Carte interne — ne pas restituer sans texte reçu** : **Risque moyen** : écart ponctuel sur un traitement peu sensible, revue
  > d'habilitations en retard.

### 12. Checklist de branche

- Élément : 1. Base d'évaluation du risque (texte lu en session) ?
  > **Carte interne — ne pas restituer sans texte reçu** : Risque évalué pour les **personnes**, pas seulement pour le SI ?

- Élément : 4. Statut des mesures socles et version du guide CNIL (datée ou « à vérifier ») ?
  > **Carte interne — ne pas restituer sans texte reçu** : Mesures socles présentées comme **doctrine datée**, version du guide CNIL
  > précisée ou marquée « à vérifier » ?

- Élément : 8. Frontière avec la mise en œuvre technique : **BASCULE vers `dsi-fpt`** (disponibilité à indiquer ; si absent : limite signalée, fond non traité) (§5.4 du …
  > **Carte interne — ne pas restituer sans texte reçu** : Frontière DPO / DSI respectée : exigences formulées, aucune solution
  > technique prescrite (§5.4 du `SKILL.md`) ?

- Élément : 10. Forme de la conclusion de l'avis (garde-fou §5.2.a) ?
  > **Carte interne — ne pas restituer sans texte reçu** : Avis conclu par une **recommandation** au responsable de traitement
