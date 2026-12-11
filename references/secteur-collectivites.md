# Branche — Traitements sectoriels des collectivités

> **Table des matières** — fichier long (environ 450 lignes) : lire le §1 (périmètre)
> puis aller **directement** à la sous-famille concernée en §5 plutôt que de
> tout relire. Les §6 à 12 (procédures, pièges, livrables, checklist)
> s'appliquent transversalement à toutes les familles.
>
> §1 Périmètre/exclusions · §2 Questions couvertes · §3 Arbre de traitement ·
> §4 Variables à lever · **§5 Règles métier par famille** : 5.1 état civil ·
> 5.2 élections · 5.3 scolaire/périscolaire · 5.4 action sociale (CCAS) ·
> 5.5 urbanisme/GRU · 5.6 vidéoprotection · 5.7 RH · 5.8 cimetières ·
> 5.9 téléservices/communication · 5.10 open data · 5.11 archives ·
> §6 Procédures et délais · §7 Déclencheurs de vérification · §8 Pièges ·
> §9 Données à vérifier · §10 Livrables · §11 [risque/confiance] ·
> §12 Checklist.

## 1. Périmètre / Exclusions

**Couvre** : la conformité des familles de traitements communaux — état
civil, élections, scolaire, action sociale, urbanisme et GRU,
vidéoprotection (volet données), RH (volet conformité), funéraire,
téléservices et communication, open data, archives. Branche « terrain » :
elle applique les branches transverses aux métiers de la collectivité.

**Exclut** : le fond des obligations transverses (registre →
`gouvernance-registre.md` ; AIPD → `aipd.md` ; droits et information →
`droits-personnes.md` ; sous-traitance → `sous-traitance-transferts.md` ;
sécurité → `securite-traitements.md`) ; le volet autorisation et doctrine
d'emploi de la vidéoprotection → **BASCULE vers `dpm-fpt`** ; le fond
statutaire RH → **BASCULE vers `drh-fpt`** ; le fond budgétaire et comptable
(régies, facturation, paiements, subventions, fiscalité locale, incidence
financière d'un traitement) → **BASCULE vers `dirfi-fpt`** ; la mise en œuvre
technique (outils, terminaux, paramétrage) → **BASCULE vers `dsi-fpt`**
(disponibilité à indiquer pour chacun ; si absent : limite signalée, fond non
traité) ; la qualification du régime → `analyse-situation.md`.

**Renvoi à un skill voisin** : annoncer la BASCULE avant la phrase qui
confie le volet ; si le skill n'est pas installé, le dire (« non installé —
limite signalée, fond non traité ») et ne pas traiter son fond.

---

## 2. Questions couvertes

- « Ce traitement communal est-il conforme ? Que régulariser ? »
- « Qui est responsable de traitement (commune, CCAS, État) ? »
- « Peut-on publier / transmettre / réutiliser ces données d'administrés ? »
- « Faut-il une AIPD ? Quelle durée de conservation ? »
- « Le maire / un élu peut-il utiliser ce fichier pour communiquer ? »

---

## 3. Arbre de traitement

`question → variables à lever → décision → vérification → livrable`

1. Passer par le routeur (`analyse-situation.md`) : données personnelles ?
   finalité ? **régime** ? **responsable de traitement** ?
2. Identifier la **famille sectorielle** (§5) et lire sa sous-section.
3. Repérer le **texte sectoriel** qui impose ou encadre le traitement : il
   peut fixer base légale, durées, destinataires, publicité.
4. Dérouler les points de conformité (base légale, registre, information,
   durées, destinataires, sécurité, AIPD) ; vérifier les points de la
   matrice §2.2 du `SKILL.md` (déclencheurs §7).
5. Conclure par le livrable adapté (§10) — recommandation, jamais décision
   (garde-fou §5.2.a du `SKILL.md`).

---

## 4. Variables à lever

- **Responsable de traitement réel** : statut du CCAS, responsabilité de traitement de la commune, du CCAS et de l'État — CASF ; RGPD, art. 4 point 7 et art. 26.
  > Sortie sans texte reçu : « Point à vérifier — statut du CCAS (personne
  > morale distincte ou non), responsabilité de traitement de la commune, du
  > CCAS et de l'État — CASF ; RGPD, art. 4 point 7 et art. 26 ».
  > **Carte interne — ne pas restituer sans texte reçu** : commune, EPCI, CCAS (personne morale
  > distincte), État (maire agissant en son nom), responsabilité conjointe —
  > point décisif, source de la moitié des erreurs sectorielles.
- **Régime** : RGPD ou Police-Justice → `analyse-situation.md` §2.
- **Texte sectoriel applicable** et ce qu'il fixe (durée, publicité,
  destinataires, caractère obligatoire).
- **Personnes concernées** : mineurs, bénéficiaires de l'action sociale,
  personnes âgées incidence sur le niveau de risque et l'AIPD — listes CNIL (→ `aipd.md`).
  > Sortie sans texte reçu : « Point à vérifier — incidence de la catégorie de personnes concernées sur l'AIPD — listes CNIL (→ `aipd.md`) ».
  > **Carte interne — ne pas restituer sans texte reçu** : → risque relevé, AIPD probable.
- **Catégories de données** : sensibles, infractions, NIR.
- **Sous-traitants** : éditeur métier, portail familles, prestataire de
  paiement, hébergeur — et localisation.
- **Diffusion envisagée** : publication, transmission, open data →
  occultation ou anonymisation préalable ?

---

## 5. Règles métier — par famille de traitements

### 5.1 État civil et affaires générales

- **Rôle du maire en état civil et répartition des responsabilités État / commune** — code civil ; IGREC.
- **Textes propres aux registres d'état civil et articulation avec le RGPD** — code civil ; IGREC ; socle §1.
  > Sortie sans texte reçu : « Point à vérifier — rôle du maire (État ou
  > commune) en état civil et articulation des textes propres aux registres
  > avec le RGPD — code civil, IGREC ; socle §1 ».
  > **Carte interne — ne pas restituer sans texte reçu** (puce « Rôle du maire en état civil et répartition des responsabilités État / commune ») : Le maire agit comme **officier d'état civil au nom de l'État** :
  > répartition des responsabilités État / commune à **vérifier au cas par
  > cas** — ne pas inscrire d'office la commune comme responsable unique.
  > **Carte interne — ne pas restituer sans texte reçu** (puce « Textes propres aux registres d'état civil et articulation avec le RGPD ») : Registres d'état civil : **textes propres** — code civil et IGREC
  > (durées, publicité, délivrance), à vérifier en version en vigueur. Le
  > RGPD ne les écrase pas (*lex specialis*, socle §1).
- **COMEDEC et recensement citoyen** : convention et rôle de la commune ; base légale et transmission au ministère — textes à lire en session.
  > Sortie sans texte reçu : « Point à vérifier — convention et rôle de la
  > commune pour COMEDEC ; base légale et transmission au ministère pour le
  > recensement citoyen — textes à lire en session ».
  > **Carte interne — ne pas restituer sans texte reçu** : **COMEDEC** : dispositif national encadré — vérifier la convention et le
  > rôle de la commune. **Recensement citoyen** : traitement imposé, base
  > légale et transmission au ministère à situer dans les textes (à vérifier).
- **Délais de communicabilité des registres d'état civil** — code du patrimoine, art. L. 213-2.
  > Sortie sans texte reçu : « Point à vérifier — délais de communicabilité
  > des registres d'état civil — code du patrimoine, art. L. 213-2 ».
  > **Carte interne — ne pas restituer sans texte reçu** : **Communicabilité des registres** : registres de naissance et de mariage
  > communicables de plein droit 75 ans à compter de leur clôture, ou 25 ans
  > après le décès de l'intéressé si ce délai est plus bref ; 100 ans pour
  > les documents se rapportant à un mineur (code du patrimoine, art.
  > L. 213-2, I, 4° e et 5°, LEGIARTI000043887707, relevé le 2026-12-10 — à
  > relire en session avant usage).
- **Délivrance d'actes à des tiers, généalogistes (§5.8), sécurité des registres, accès aux actes et droit d'accès RGPD** (→ `droits-personnes.md`) — textes à lire en session.
  > Sortie sans texte reçu : « Point à vérifier — conditions de délivrance
  > d'actes à des tiers, sécurité des registres, articulation de l'accès aux
  > actes et du droit d'accès RGPD — textes à lire en session ».
  > **Carte interne — ne pas restituer sans texte reçu** : Vigilances : délivrance d'actes à des tiers (conditions strictes, à
  > vérifier), généalogistes (§5.8), sécurité des registres. Accès aux
  > actes ≠ droit d'accès RGPD → `droits-personnes.md`.

### 5.2 Élections

- **Listes électorales** : rôles de l'INSEE et de la commune, délai de transmission des informations — code électoral, art. L. 16.
  Qualifier les rôles **INSEE / commune** traitement par traitement.
  > Sortie sans texte reçu : « Point à vérifier — rôles INSEE et commune dans
  > la tenue des listes électorales, délai de transmission des informations —
  > code électoral, art. L. 16 ».
  > **Carte interne — ne pas restituer sans texte reçu** : le répertoire électoral unique (REU) est tenu
  > par l'INSEE aux seules fins de gestion du processus électoral ; le maire
  > transmet les informations et les changements d'adresse sous 7 jours ;
  > l'INSEE procède directement aux inscriptions et radiations judiciaires
  > et aux radiations pour décès (code électoral, art. L. 16,
  > LEGIARTI000032964795, relevé le 2026-12-10 — à relire en session avant
  > usage).
- **Communication des listes électorales** — bénéficiaires, conditions et masquage — code électoral, art. L. 37 ; code civil, art. 515-11.
  > Sortie sans texte reçu : « Point à vérifier — bénéficiaires, conditions et
  > masquage de la communication des listes électorales — code électoral, art.
  > L. 37 ; code civil, art. 515-11 ».
  > **Carte interne — ne pas restituer sans texte reçu** : **Communication des listes** (code électoral, art. L. 37,
  > LEGIARTI000049715085, relevé le 2026-12-10 — à relire en session avant
  > usage) : tout électeur, tout candidat et tout parti ou groupement
  > politique peut en obtenir communication, selon les modalités du texte
  > (liste de la commune en mairie ; listes du département en préfecture),
  > **sous engagement de ne pas en faire un usage commercial**.
  > - **Masquage** : l'adresse d'une personne bénéficiaire d'une ordonnance
  >   de protection (code civil, art. 515-11, 6° ou 6° bis, selon le lot de
  >   vérification) est masquée. Vérifier ce masquage avant toute délivrance.
  > - La « finalité électorale » n'est **pas une condition écrite** de
  >   l'art. L. 37 : ne pas la présenter comme telle sans source.
  > - Ce régime spécial prime le raisonnement générique.
- **Usage des fichiers de la collectivité à des fins de propagande électorale** — doctrine CNIL élections (version datée).
  > Sortie sans texte reçu : « Point à vérifier — usage de fichiers de la
  > collectivité à des fins de propagande électorale — doctrine CNIL élections
  > (version datée) ».
  > **Carte interne — ne pas restituer sans texte reçu** : **Frontière stricte fichiers collectivité / usage politique** : les
  > fichiers de la collectivité (administrés, GRU, invités) ne servent
  > **jamais** la propagande d'un candidat ou d'un élu — **détournement de
  > finalité**. Doctrine CNIL élections : à citer **avec sa date de version**.
- **Période préélectorale, demandes de listes, prospection par les candidats** — doctrine CNIL élections (version datée).
  > Sortie sans texte reçu : « Point à vérifier — période préélectorale,
  > demandes de listes et prospection par les candidats — doctrine CNIL
  > élections (version datée) ».
  > **Carte interne — ne pas restituer sans texte reçu** : Vigilances : période préélectorale (tracer les demandes de listes) ; la
  > prospection par les candidats relève de leur propre conformité.

### 5.3 Scolaire, périscolaire, petite enfance

- **Mineurs et personnes vulnérables : niveau de risque et AIPD** — listes CNIL en vigueur (→ `aipd.md`).
  > Sortie sans texte reçu : « Point à vérifier — caractère obligatoire d'une
  > AIPD pour un traitement concernant des mineurs — listes CNIL en vigueur (→
  > `aipd.md`) ».
  > **Carte interne — ne pas restituer sans texte reçu** : **Mineurs = personnes vulnérables** : risque relevé d'office ; **AIPD
  > fréquente** — vérifier les listes CNIL → `aipd.md`.
- **Inscriptions, transports, cantine, portails familles et paiement en ligne** (→ `sous-traitance-transferts.md`) — RGPD, art. 9.
  > Sortie sans texte reçu : « Point à vérifier — catégorie des données de
  > cantine, sous-traitance des portails familles et du paiement en ligne —
  > RGPD, art. 9 (→ `sous-traitance-transferts.md`) ».
  > **Carte interne — ne pas restituer sans texte reçu** : Points de conformité : inscriptions, transports, cantine (régimes
  > alimentaires = données révélatrices possibles de convictions ou de
  > santé), **portails familles** et **paiement en ligne**
  > (→ `sous-traitance-transferts.md`).
- **PAI et données de santé** : catégorie de données et conditions de traitement — RGPD, art. 9.
  > Sortie sans texte reçu : « Point à vérifier — catégorie de données d'un
  > PAI et conditions de traitement — RGPD, art. 9 ».
  > **Carte interne — ne pas restituer sans texte reçu** : données sensibles (art. 9 RGPD — à
  > confirmer en version consolidée) ; accès limité au personnel habilité,
  > pas de diffusion large des protocoles.
- **Photos des enfants** : autorisation parentale et cumul avec la protection des données — droit à l'image ; RGPD (§5.9, piège §8).
  > Sortie sans texte reçu : « Point à vérifier — autorisation parentale pour
  > les photos d'enfants et cumul avec la protection des données — droit à
  > l'image ; RGPD (§5.9, piège §8) ».
  > **Carte interne — ne pas restituer sans texte reçu** : autorisation parentale distincte par usage ;
  > cumul droit à l'image + données personnelles (§5.9, piège §8).
- **Base élèves / ONDE** : répartition des responsabilités entre Éducation nationale et commune — code de l'éducation.
  > Sortie sans texte reçu : « Point à vérifier — répartition des
  > responsabilités entre Éducation nationale et commune pour ONDE et base
  > élèves — code de l'éducation ».
  > **Carte interne — ne pas restituer sans texte reçu** : traitement de l'Éducation nationale — la commune
  > reste responsable de ses fichiers et de ses transmissions (à vérifier).
- Renvois : information des familles → `droits-personnes.md` ; durées →
  référentiels CNIL datés + archives §5.11.

### 5.4 Action sociale (CCAS / CIAS)

- **Statut du CCAS et responsabilité de traitement** — CASF.
  > Sortie sans texte reçu : « Point à vérifier — statut du CCAS et
  > responsabilité de traitement qui en découle — CASF ».
  > **Carte interne — ne pas restituer sans texte reçu** : **Le CCAS est une personne morale distincte** : responsable de traitement
  > à part entière (registre, mentions propres) ; ne pas le fondre dans la
  > commune.
- **Catégorie des données d'action sociale et AIPD** — RGPD, art. 9 ; listes CNIL (→ `aipd.md`).
  > Sortie sans texte reçu : « Point à vérifier — catégorie des données
  > d'action sociale au regard de l'art. 9 et caractère obligatoire de l'AIPD
  > — RGPD, art. 9 ; listes CNIL (→ `aipd.md`) ».
  > **Carte interne — ne pas restituer sans texte reçu** : **Données sensibles par nature** (santé, précarité, vie familiale) :
  > risque élevé par défaut ; AIPD à examiner systématiquement → `aipd.md`.
- **Registre des personnes âgées et handicapées (« canicule »)** : base légale, finalités, destinataires, opposition et radiation — CASF, art. L. 121-6-1, R. 121-5 et R. 121-8.
  > Sortie sans texte reçu : « Point à vérifier — base légale, finalités,
  > destinataires, conditions d'opposition et radiation du registre des
  > personnes âgées et handicapées — CASF, art. L. 121-6-1, R. 121-5 et R.
  > 121-8 ».
  > **Carte interne — ne pas restituer sans texte reçu** : base
  > légale propre dans le **CASF**, non dans le CGCT (art. L. 121-6-1,
  > LEGIARTI000049391523, relevé le 2026-12-10 — à relire en session avant
  > usage) :
  > - recueil par le maire à la demande de la personne ou d'un tiers, sauf
  >   opposition ; transmission des données APA et PCH par le département et
  >   des données CARSAT, sauf opposition ;
  > - finalités : contact périodique en plan d'alerte et d'urgence, lutte
  >   contre l'isolement et repérage de la perte d'autonomie, information sur
  >   les droits ;
  > - destinataires limitativement énumérés (services sanitaires, CCAS/CIAS,
  >   établissements et services sociaux et médico-sociaux visés) ; consultation
  >   réservée aux agents chargés du recueil et du plan ;
  > - **préfet** : communication **à sa demande**, pour la seule finalité du
  >   plan d'alerte, données limitées ; demandes écrites des autres
  >   destinataires (art. R. 121-8, LEGIARTI000054390484, modifié le
  >   05/07/2026) ; radiation en cas de déménagement ou d'accueil en
  >   établissement (art. R. 121-5, LEGIARTI000054390460, modifié le
  >   05/07/2026) — relevés le 2026-12-10, à relire en session avant usage.
  > Information et droit d'opposition à organiser.
- **Référentiel CNIL** : un référentiel relatif au suivi social et
  médico-social des personnes âgées, en situation de handicap ou en
  difficulté existe (titre seul vu, non lu, non daté) : à lire et dater.
- **Aides, paiements, régies** : le volet financier et comptable → **BASCULE
  vers `dirfi-fpt`** (disponibilité à indiquer ; si absent : limite signalée,
  fond non traité) ; ne traiter ici que la conformité des données.
- **Domiciliation** : procédure de domiciliation et régime de l'aide sociale légale ou facultative — CASF.
  > Sortie sans texte reçu : « Point à vérifier — procédure de domiciliation, textes, destinataires et durées de l'aide sociale légale ou facultative — CASF ».
  > **Carte interne — ne pas restituer sans texte reçu** : procédure CASF (à vérifier) ; population très
  > vulnérable, confidentialité renforcée. **Aide sociale légale /
  > facultative** : distinguer — textes, destinataires et durées diffèrent.
- **Secret professionnel des travailleurs sociaux** : cumul avec le RGPD, règles de partage d'informations — CASF.
  > Sortie sans texte reçu : « Point à vérifier — cumul du secret
  > professionnel des travailleurs sociaux et du RGPD, règles de partage
  > d'informations — CASF ».
  > **Carte interne — ne pas restituer sans texte reçu** : s'ajoute au RGPD ; le
  > partage d'informations obéit à ses propres règles (CASF — à vérifier).
  > Les deux cadres se cumulent.
- Renvois : demandes de tiers → `droits-personnes.md` ; logiciels métier
  → `sous-traitance-transferts.md`.

### 5.5 Urbanisme, logement, GRU

- **Autorisations d'urbanisme** : obligations de dématérialisation (SVE, ADS) — CRPA ; textes de dématérialisation.
  Qualifier les rôles (commune, centre instructeur, plateformes).
  > Sortie sans texte reçu : « Point à vérifier — obligations de dématérialisation des autorisations d'urbanisme (SVE, ADS) — CRPA ; textes de dématérialisation ».
  > **Carte interne — ne pas restituer sans texte reçu** : téléservice SVE et dématérialisation ADS —
  > obligations issues du CRPA et des textes de dématérialisation, à
  > vérifier.
- **Publicité vs données des pétitionnaires** : publicité des dossiers d'urbanisme et occultation des données personnelles — CRPA ; doctrine CNIL/CADA (version datée).
  > Sortie sans texte reçu : « Point à vérifier — publicité des dossiers
  > d'urbanisme et occultation des données personnelles avant mise en ligne —
  > CRPA ; doctrine CNIL/CADA (version datée) ».
  > **Carte interne — ne pas restituer sans texte reçu** : documents publics dans les
  > conditions des textes, mais la mise en ligne impose l'**occultation des
  > données personnelles** non nécessaires (coordonnées, signatures) —
  > doctrine CNIL/CADA à dater. Ne jamais publier un dossier brut.
- **Signalements des administrés** : information de l'auteur et de la personne visée, durées, qualification du régime d'une finalité répressive — RGPD, art. 14 ; `analyse-situation.md` §2.
  > Sortie sans texte reçu : « Point à vérifier — information de l'auteur et
  > de la personne visée par un signalement ; qualification du régime d'une
  > finalité répressive — RGPD, art. 14 ; `analyse-situation.md` §2 ».
  > **Carte interne — ne pas restituer sans texte reçu** : données sur l'auteur ET la personne
  > visée ; information des deux à examiner (art. 14 — à confirmer) ; durées
  > courtes ; finalité répressive → STOP RÉGIME (`analyse-situation.md` §2).
- **GRU et courriers** : champs libres et commentaires ; **durées de conservation** — référentiels CNIL (version datée) ; formulaires et hébergement → §5.9.
  > Sortie sans texte reçu : « Point à vérifier — durées de conservation des demandes et courriers en GRU — référentiels CNIL (version datée) ».
  > **Carte interne — ne pas restituer sans texte reçu** (puce « champs libres ») : minimiser les champs libres (proscrire les commentaires subjectifs) ;
  > **Carte interne — ne pas restituer sans texte reçu** (puce « durées de conservation ») : durées liées à la demande, référentiels CNIL
  > datés ;

### 5.6 Vidéoprotection et sécurité

- **Renvoi principal** : autorisation préfectorale (CSI), doctrine d'emploi,
  déport aux forces de l'État → **BASCULE vers `dpm-fpt`** (disponibilité à
  indiquer ; si absent : limite signalée, fond non traité). Ne pas dérouler ici.
- Volet données traité ici : **registre** (→ `gouvernance-registre.md`) ;
  **information du public** — CSI, art. R. 253-6 ; doctrine CNIL (version datée) ;
  **durées de conservation** — CSI ;
  **droits des personnes filmées** — CSI, art. R. 253-6 (→ `droits-personnes.md` §5.10) ;
  **AIPD** — listes CNIL (→ `aipd.md`).
  > Sortie sans texte reçu : « Point à vérifier — information du public,
  > exercice des droits des personnes filmées et AIPD en vidéoprotection —
  > CSI, art. R. 253-6 ; doctrine CNIL (version datée) ; listes CNIL (→
  > `aipd.md`) ».
  > Sortie sans texte reçu : « Point à vérifier — autorité et acte qui fixent la durée de conservation en vidéoprotection — CSI ».
  > **Carte interne — ne pas restituer sans texte reçu** (puce « information du public ») : **information du public** (CSI, art. R. 253-6 I : affiches ou panonceaux
  > avec pictogramme de caméra, mentionnant au moins le responsable, les
  > finalités et les droits, le reste par tout autre moyen ; doctrine CNIL à
  > dater) ;
  > **Carte interne — ne pas restituer sans texte reçu** (puce « durées de conservation ») : **durées** (fixées par l'autorisation et les textes — aucune
  > valeur de mémoire) ;
  > **Carte interne — ne pas restituer sans texte reçu** (puce « droits des personnes filmées ») : **droits des personnes filmées** (CSI, art.
  > R. 253-6 : exercice direct auprès du responsable pour les traitements
  > des titres II et III de la loi 78-17, auprès de la CNIL pour ceux du
  > titre IV, droit de visionnage, pas d'opposition →
  > `droits-personnes.md` §5.10 ; LEGIARTI000048476439, relevé le
  > 2026-12-10 — à relire en session avant usage) ;
  > **Carte interne — ne pas restituer sans texte reçu** (puce « AIPD ») : **AIPD** (surveillance systématique d'un lieu
  > public = risque élevé, listes CNIL à vérifier → `aipd.md`).
- **Caméras-piétons et vidéoverbalisation** : régime applicable et découpage par finalité — loi 78-17, art. 87 (→ `analyse-situation.md` §2) ; opérationnel → **BASCULE vers `dpm-fpt`** (disponibilité à indiquer ; si absent : limite signalée, fond non traité).
  > Sortie sans texte reçu : « Point à vérifier — régime applicable aux
  > caméras-piétons et à la vidéoverbalisation, découpage par finalité — loi
  > 78-17, art. 87 (→ `analyse-situation.md` §2) ».
  > **Carte interne — ne pas restituer sans texte reçu** : régime **Police-Justice**
  > probable → `analyse-situation.md` §2 ; opérationnel → **dpm-fpt**. Un
  > même parc peut relever de **deux régimes selon la finalité** : découper.

### 5.7 Ressources humaines

- **Renvoi principal** : fond statutaire (carrière, paie, discipline) →
  **BASCULE vers `drh-fpt`** (disponibilité à indiquer ; si absent : limite
  signalée, fond non traité). Ne pas dérouler ce fond ici.
- Conformité RH traitée ici : **SIRH et dossiers agents** (registre,
  durées — référentiels CNIL datés + archives §5.11, habilitations) ;
  **badgeage** — finalités admises et proportionnalité ; **géolocalisation des véhicules** — doctrine CNIL (version datée) ;
  **vidéosurveillance des locaux** — doctrine CNIL (version datée) ; **données syndicales** — catégorie de données, RGPD, art. 9.
  > Sortie sans texte reçu : « Point à vérifier — finalités admises pour
  > badgeage, géolocalisation et surveillance des locaux ; catégorie des
  > données syndicales — doctrine CNIL (version datée) ; RGPD, art. 9 ».
  > **Carte interne — ne pas restituer sans texte reçu** : Conformité RH traitée ici : **SIRH et dossiers agents** (registre,
  > durées — référentiels CNIL datés + archives §5.11, habilitations) ;
  > **badgeage** (finalité, proportionnalité) ; **géolocalisation des
  > véhicules** (finalités admises limitées, désactivation hors service —
  > doctrine CNIL à dater) ; **vidéosurveillance des locaux** (pas de
  > surveillance permanente des postes) ; **données syndicales** = **données
  > sensibles** (art. 9 — à confirmer) — cloisonner, hors dossier de carrière.
- **Information des agents et consultation de l'instance pour un dispositif de contrôle mis en place par l'employeur** — RGPD, art. 13.1 et 14.1 ; CGFP, art. L. 253-5 et R. 253-7.
  Renvois : nécessité de la saisine au cas par cas → **BASCULE vers `drh-fpt`** (disponibilité à indiquer ; si absent : limite signalée, fond non traité) ; accès de l'agent à son dossier → `droits-personnes.md`.
  > Sortie sans texte reçu : « Point à vérifier — information des agents et
  > consultation de l'instance pour un dispositif de contrôle, compétences du
  > CST — RGPD, art. 13.1 et 14.1 ; CGFP, art. L. 253-5 et R. 253-7 ».
  > **Carte interne — ne pas restituer sans texte reçu** : Tout dispositif de contrôle **mis en place par l'employeur** :
  > **information des personnes concernées** (art. 13.1 RGPD si collecte
  > auprès de la personne, art. 14.1 sinon, textes lus sur cnil.fr le
  > 2026-12-10 — à relire en session avant usage ; modalités :
  > `droits-personnes.md` §5.1) et **consultation de l'instance**. Le CST
  > connaît du fonctionnement des services et des dispositifs de régulation
  > de l'utilisation des outils numériques (CGFP, art. L. 253-5 1° et 7°,
  > LEGIARTI000044427240) et est saisi pour avis des projets de décision
  > relatifs au fonctionnement et à l'organisation des services (art.
  > R. 253-7 1°, LEGIARTI000054087794), ainsi qu'à la gestion des dossiers
  > individuels sur support électronique (art. R. 253-7 10°). Textes relevés
  > sur Légifrance le 2026-12-10 (lus aussi par l'auteur du skill le
  > 07/12/2026 : provenance, non vérification) — à relire en session avant
  > usage ; chaque article se vérifie texte par texte. Nécessité de la
  > saisine au cas par cas → **drh-fpt**. **Responsable pressenti** : la
  > collectivité employeur (exécutif), à confirmer selon l'organisation.
  > Accès de l'agent à son dossier → `droits-personnes.md`.
- **Captation par un agent** (enregistrement audio ou vidéo, objet connecté
  porté en service : lunettes, montre, dictaphone) — distinguer le champ du
  RGPD de la responsabilité. **Détermination du responsable de traitement pour une captation, opération par opération** — RGPD, art. 4 point 7 et art. 26.1.
  > Sortie sans texte reçu : « Point à vérifier — détermination du responsable
  > de traitement pour une captation par un agent — RGPD, art. 4 point 7 et
  > art. 26.1 ».
  > **Carte interne — ne pas restituer sans texte reçu** : Identifier qui décide des **finalités et moyens**
  > pour chaque opération (captation, conservation, réutilisation, diffusion) :
  > art. 4.7 et, en cas de décisions conjointes, art. 26 (art. 4 point 7 et
  > art. 26.1 RGPD, textes lus sur cnil.fr le 2026-12-10 — à relire en
  > session avant usage). Ni le port par un agent
  > ni la propriété de l'appareil ne suffisent à qualifier le responsable.
  - **l'agent, à ses propres fins** : exception d'activité personnelle ou domestique pour un agent en service — RGPD, art. 2.2.c ; CJUE, C-212/13 ; déclaration CEPD 1/2026, points 13 et 14.
    > Sortie sans texte reçu : « Point à vérifier — exception d'activité
    > personnelle ou domestique pour un agent en service — RGPD, art. 2.2.c ;
    > CJUE, C-212/13 ; déclaration CEPD 1/2026, points 13 et 14 ».
    > **Carte interne — ne pas restituer sans texte reçu** : l'art. 2.2.c exclut l'activité
    > « strictement personnelle ou domestique » (texte lu sur cnil.fr le
    > 2026-12-10 — à relire en session avant usage). Cette exception **n'est
    > pas acquise** au travail. La [déclaration 1/2026 du CEPD](https://www.edpb.europa.eu/system/files/2026-11/20261013_edpb_012026_statement_smart-glasses_en.pdf)
    > (13/10/2026, points 13–14) écarte l'exception si des lunettes connectées
    > sont utilisées dans une activité professionnelle, officielle ou politique.
    > ⚠️ Provenance : lue par l'auteur du skill le 07/12/2026, non vérifiée en
    > session — à reconfirmer par outil avant toute citation.
    > Le CEPD présente ce texte comme des réflexions préliminaires et demande
    > une appréciation au cas par cas : c'est son interprétation sur les
    > lunettes, pas une décision de justice ni une règle propre à tous les
    > objets. CJUE, 4e ch., 11/12/2014,
    > C-212/13 (directive 95/46 ;
    > points 29, 31 et 33 relevés par extraits sur EUR-Lex par l'auteur du
    > skill le 07/12/2026 — ⚠️ non vérifié en session tant que l'identifiant
    > et les points ne sont pas récupérés par outil) :
    > dérogation d'interprétation stricte, limitée à la sphère
    > « exclusivement » personnelle ou domestique ; une caméra couvrant même
    > partiellement l'espace public n'en relève pas — sa transposition au
    > travail est une inférence. Ne donner à l'agent aucune assurance que son
    > enregistrement échappe au RGPD ;
  - **la collectivité** : responsabilité de la collectivité pour une captation initiée par un agent, base légale et utilisation ultérieure — RGPD, art. 4 point 7, art. 5.1.c et art. 6.
    > Sortie sans texte reçu : « Point à vérifier — responsabilité de la
    > collectivité pour une captation initiée par un agent, base légale et
    > utilisation ultérieure — RGPD, art. 4 point 7, art. 5.1.c et art. 6 ».
    > **Carte interne — ne pas restituer sans texte reçu** : si elle détermine les finalités et moyens d'une
    > captation (ex. réunion enregistrée pour établir le compte rendu), examiner
    > base légale, minimisation, information, durée, accès et registre. Une
    > captation prise de sa propre initiative par un agent ne rend pas la
    > collectivité responsable d'office et ne l'exonère pas d'office non plus.
    > Distinguer une éventuelle utilisation ultérieure par la collectivité
    > (conservation, instruction d'un dossier ou diffusion) : qualifier cette
    > opération et sa base légale avant usage, sans en déduire la licéité de
    > l'enregistrement initial. Si les rôles restent incertains → DPO et
    > `recherche-juridique`.
- **Règle interne** (note encadrant appareils et enregistrements) : effet d'une note de service sur l'existence d'un traitement ; base légale, minimisation et intérêt légitime des autorités publiques ; règles nationales sur les relations de travail — RGPD, art. 4 point 2, art. 5.1.c, 6.1, 6.3 et 88.
  **Aucun conseil de rédaction de la note hors volet données.**
  **BASCULE vers `drh-fpt`** (disponibilité à indiquer) : motivation,
  portée et opposabilité d'une interdiction ou d'une note de service ; si
  absent : limite signalée, fond non traité. Auteur, obligations de
  l'agent, discipline et preuve → **BASCULE vers `drh-fpt`** ; outils
  d'enregistrement approuvés et terminaux → **BASCULE vers `dsi-fpt`** ;
  qualification pénale → **BASCULE vers `recherche-juridique`** (disponibilité
  à indiquer pour chacun ; si absent : limite signalée, fond non traité).
  > Sortie sans texte reçu : « Point à vérifier — effet d'une note de service
  > sur l'existence d'un traitement — RGPD, art. 4 point 2 ».
  > Sortie sans texte reçu : « Point à vérifier — base légale, minimisation et
  > intérêt légitime des autorités publiques pour une note organisant un
  > enregistrement, règles nationales sur les relations de travail — RGPD,
  > art. 5.1.c, 6.1, 6.3 et 88 ».
  > **Carte interne — ne pas restituer sans texte reçu** : inférence du dossier — une note qui interdit ou restreint des appareils ne
  > crée pas en soi de traitement ; une note qui organise l'enregistrement en
  > crée un (volet traité ici).
  > Vérifier finalité, minimisation (art. 5.1.c)
  > et base légale. Pour une mission d'intérêt public, rattacher la nécessité
  > du traitement à une mission fondée en droit (art. 6.1.e et 6.3) ; l'intérêt
  > légitime de l'art. 6.1.f est exclu pour les autorités publiques **dans
  > l'exécution de leurs missions**, pas par le seul statut public (art. 5.1.c,
  > 6.1 et 6.3 RGPD, textes lus sur cnil.fr le 2026-12-10 — à relire en
  > session avant usage). L'art. 88
  > permet des règles nationales plus spécifiques pour les relations de
  > travail (⚠️ art. 88 non vérifié : non lu à la source) ; vérifier leur
  > existence et leur champ. Informer les personnes
  > et vérifier la saisine de l'instance. Éléments « données » de la note :
  > annonce d'un enregistrement autorisé, finalité, durée de conservation,
  > personnes habilitées.
- **Doctrine datée** : contenu et date de la doctrine CNIL sur les lunettes connectées, statut de la fiche CNIL de 2009 sur l'écoute des appels au travail — cnil.fr.
  > Sortie sans texte reçu : « Point à vérifier — contenu et date de la
  > doctrine CNIL sur les lunettes connectées, statut de la fiche CNIL de 2009
  > sur l'écoute des appels au travail — cnil.fr ».
  > **Carte interne — ne pas restituer sans texte reçu** : CNIL, « Les lunettes connectées : la CNIL appelle à
  > la vigilance » (11/05/2026 ; ⚠️ non vérifié en session, à relire) — vise
  > les utilisateurs, rien sur l'employeur.
  > La fiche CNIL de 2009 sur l'écoute des appels au travail est indiquée
  > « obsolète » par la CNIL : ne pas la citer comme doctrine actuelle.
- **Listes nominatives d'agents (affichage, diffusion, organigramme) et candidatures au CST** — R. 211-58 et R. 211-88 ; RGPD, art. 5.1.c.
  Fond électoral → **BASCULE vers `drh-fpt`** (disponibilité à indiquer ; si absent : limite signalée, fond non traité).
  > Sortie sans texte reçu : « Point à vérifier — mentions et affichage des
  > listes de candidatures au CST, minimisation des listes nominatives
  > d'agents — R. 211-58 et R. 211-88 ; RGPD, art. 5.1.c ».
  > **Carte interne — ne pas restituer sans texte reçu** : **Listes nominatives d'agents** (affichage, diffusion, organigramme) :
  > minimisation (art. 5.1.c) : ne diffuser que ce que la finalité exige.
  > **Candidatures au CST** : distinguer la liste régulièrement déposée
  > (mentions prévues à [R. 211-58](https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000050546957), relevé le 2026-12-10 — à relire en session avant usage)
  > des déclarations signées qui accompagnent le dépôt : ne pas afficher ces
  > pièces. [R. 211-88](https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000050547025)
  > (relevé le 2026-12-10 — à relire en session avant usage) impose l'affichage dans la collectivité ou l'établissement auprès duquel
  > le CST est placé, avec la répartition des suffrages en cas de candidature
  > commune. Limiter l'affichage aux mentions nécessaires ; ne pas en déduire
  > une autorisation de mise en ligne ou de rediffusion plus large. CAP, CCP
  > et autres listes : vérifier leurs textes propres.

### 5.8 Cimetières et funéraire

- **Concessions et registres** : texte applicable et durées de conservation — CGCT ; archives (§5.11).
  > Sortie sans texte reçu : « Point à vérifier — texte applicable et durées de conservation des concessions et registres funéraires — CGCT ; archives (§5.11) ».
  > **Carte interne — ne pas restituer sans texte reçu** : encadrés par le CGCT (à vérifier) ; durées
  > longues (concessions + archives §5.11) — pas de minimisation standard.
- **Régime applicable aux données des personnes décédées** — loi 78-17 (directives post-mortem).
  > Sortie sans texte reçu : « Point à vérifier — régime applicable aux
  > données des personnes décédées — loi 78-17 (directives post-mortem) ».
  > **Carte interne — ne pas restituer sans texte reçu** : Le RGPD protège les **vivants** ; les données des défunts relèvent d'un
  > régime particulier (directives post-mortem, loi 78-17 — à vérifier) et
  > révèlent souvent des données sur les vivants (filiation).
- **Généalogistes** : archives publiques communicables et fichiers de gestion ; délai de communicabilité des registres de naissance et de mariage — code du patrimoine, art. L. 213-2.
  > Sortie sans texte reçu : « Point à vérifier — délai de communicabilité des
  > registres de naissance et de mariage — code du patrimoine, art. L. 213-2
  > ».
  > **Carte interne — ne pas restituer sans texte reçu** (puce « Généalogistes ») : distinguer archives publiques communicables et
  > fichiers vivants de gestion ; tracer les communications.
  > **Carte interne — ne pas restituer sans texte reçu** : Délai des registres de naissance et de
  > mariage : 75 ans à compter de leur clôture, sous réserve du délai plus
  > bref de 25 ans après le décès (code du patrimoine, art. L. 213-2, I, 4° e,
  > LEGIARTI000043887707, relevé le 2026-12-10 — à relire en session avant
  > usage ; §5.1).

### 5.9 Téléservices, site web, communication

- **Cookies et traceurs** : conditions du consentement et exemptions — doctrine CNIL (version datée).
  auditer le site réel, pas la promesse de l'éditeur.
  > Sortie sans texte reçu : « Point à vérifier — conditions du consentement
  > et exemptions pour cookies et traceurs — doctrine CNIL (version datée) ».
  > **Carte interne — ne pas restituer sans texte reçu** : consentement préalable sauf exemptions —
  > doctrine CNIL à citer **avec sa date de version** ;
- **Formulaires en ligne** : minimisation et mention d'information — RGPD, art. 13.
  > Sortie sans texte reçu : « Point à vérifier — minimisation et mention d'information d'un formulaire en ligne — RGPD, art. 13 ».
  > **Carte interne — ne pas restituer sans texte reçu** : minimisation, mention d'information (art. 13 —
  > à confirmer) au point de collecte, champs facultatifs signalés.
- **Newsletters** : base légale d'un traitement facultatif de type newsletter — RGPD, art. 6 ; socle §4.
  > Sortie sans texte reçu : « Point à vérifier — base légale d'un traitement
  > facultatif de type newsletter — RGPD, art. 6 ; socle §4 ».
  > **Carte interne — ne pas restituer sans texte reçu** : cas où le **consentement est la bonne base légale**
  > (exception au socle §4) — inscription libre, pas de pré-cochage.
- **Photos et vidéos d'événements** : cumul du droit à l'image et de la protection des données, autorisation — droit à l'image ; RGPD (piège §8).
  mineurs → §5.3.
  > Sortie sans texte reçu : « Point à vérifier — cumul du droit à l'image et
  > de la protection des données pour les photos et vidéos d'événements —
  > droit à l'image ; RGPD (piège §8) ».
  > **Carte interne — ne pas restituer sans texte reçu** : **droit à l'image ET protection des
  > données cumulés** (piège §8) ; autorisation par support ;
- **Réseaux sociaux de la commune** : responsabilité de la commune pour ses pages — jurisprudence CJUE → **BASCULE vers `recherche-juridique`** (disponibilité à indiquer ; si absent : limite signalée, fond non traité).
  > Sortie sans texte reçu : « Point à vérifier — responsabilité de la commune
  > pour ses pages de réseaux sociaux — jurisprudence CJUE, à rechercher en
  > session ».
  > **Carte interne — ne pas restituer sans texte reçu** : la commune répond de ses pages
  > (statistiques d'audience — jurisprudence CJUE via `recherche-juridique`) ;
  > modérer les commentaires nominatifs ; aucun ciblage depuis les fichiers.
- **Bulletin municipal** : conditions de publication nominative — doctrine à dater.
  > Sortie sans texte reçu : « Point à vérifier — conditions de publication
  > nominative dans le bulletin municipal — doctrine à dater ».
  > **Carte interne — ne pas restituer sans texte reçu** : publications nominatives à fonder ; la rubrique
  > état civil suppose l'accord des intéressés — doctrine à vérifier et dater.
- Renvois : hébergeur, éditeur, emailing → `sous-traitance-transferts.md` ;
  sécurité du site → `securite-traitements.md`.

### 5.10 Open data et réutilisation

- **Champ de l'obligation d'ouverture des données** — CRPA, art. L. 312-1-1.
  > Sortie sans texte reçu : « Point à vérifier — champ de l'obligation
  > d'ouverture des données (seuils de population et d'agents) et articulation
  > avec la protection des données — CRPA, art. L. 312-1-1 ».
  > **Carte interne — ne pas restituer sans texte reçu** : **Obligation d'ouverture** : CRPA, art. L. 312-1-1
  > (LEGIARTI000033205512, relevé le 2026-12-10 — à relire en session avant
  > usage) : exclusion des collectivités de moins de 3 500 habitants ; seuil
  > d'agents fixé par décret, à vérifier. L'ouverture ne neutralise **jamais**
  > la protection des données ; les deux corpus s'articulent.
- **Publication en ligne d'un document comportant des données personnelles** — CRPA, art. L. 312-1-2 ; doctrine CNIL/CEPD (version datée).
  > Sortie sans texte reçu : « Point à vérifier — condition de publication en
  > ligne d'un document comportant des données personnelles — CRPA, art. L.
  > 312-1-2 ; doctrine CNIL/CEPD (version datée) ».
  > **Carte interne — ne pas restituer sans texte reçu** : **Règle d'or avant publication** : sauf disposition législative contraire
  > ou accord des personnes, un document comportant des données personnelles
  > n'est publié en ligne qu'après un traitement rendant **impossible
  > l'identification** (CRPA, art. L. 312-1-2, LEGIARTI000033205514, relevé le
  > 2026-12-10 — à relire en session avant usage ; dérogations par décret
  > après avis CNIL, à vérifier). L'obligation est textuelle, pas seulement
  > doctrinale. Anonymisation réelle démontrable : doctrine CNIL/CEPD à
  > dater.
- **Délibérations et actes en ligne** : occultation des données personnelles avant mise en ligne — doctrine CNIL/CADA (version datée).
  > Sortie sans texte reçu : « Point à vérifier — occultation des données
  > personnelles des actes mis en ligne — doctrine CNIL/CADA (version datée)
  > ».
  > **Carte interne — ne pas restituer sans texte reçu** : occulter les données personnelles
  > avant mise en ligne — doctrine CNIL/CADA à dater. La transparence de
  > l'acte n'exige pas l'exposition des personnes.
- **Subventions** : publication des données essentielles — textes propres.
  > Sortie sans texte reçu : « Point à vérifier — régime de publication des données essentielles des subventions, personnes morales et physiques — textes propres applicables ».
  > **Carte interne — ne pas restituer sans texte reçu** : publication des données essentielles encadrée par des
  > textes propres (à vérifier) ; distinguer personnes morales et physiques.
- Vigilance : qualification d'un jeu de données pseudonymisé et risque de réidentification — doctrine CNIL/CEPD (version datée).
  > Sortie sans texte reçu : « Point à vérifier — qualification d'un jeu de données pseudonymisé et risque de réidentification — doctrine CNIL/CEPD (version datée) ».
  > **Carte interne — ne pas restituer sans texte reçu** : un jeu « pseudonymisé » reste personnel ; la réidentification
  > par croisement est le risque central à l'échelle communale.

### 5.11 Archives

- **Renvoi sans duplication** : appliquer le réflexe « archives publiques »
  du socle (`socle-sources-verification.md` §4) — visa préalable à l'élimination des documents des collectivités et sélection des documents — code du patrimoine, art. R. 212-51 et L. 212-2.
  > Sortie sans texte reçu : « Point à vérifier — visa préalable à
  > l'élimination des documents des collectivités et sélection des documents —
  > code du patrimoine, art. R. 212-51 et L. 212-2 ».
  > **Carte interne — ne pas restituer sans texte reçu** : effacement RGPD articulé
  > avec le code du patrimoine. L'élimination des documents des collectivités
  > territoriales est subordonnée au **visa du ministre chargé de la culture
  > ou de son représentant** (code du patrimoine, art. R. 212-51,
  > LEGIARTI000024240442 ; sélection et liste d'élimination par accord avec
  > l'administration des archives, art. L. 212-2, LEGIARTI000019202835 —
  > relevés le 2026-12-10, à relire en session avant usage). En pratique,
  > l'interlocuteur est le service d'archives départementales (désignation à
  > confirmer).
- **Sort final des documents au terme de la durée d'utilité courante et croisement archives** — code du patrimoine (§5.11).
  > Sortie sans texte reçu : « Point à vérifier — sort final des documents au terme de la durée d'utilité courante — code du patrimoine ».
  > **Carte interne — ne pas restituer sans texte reçu** : Une seule consigne ici : **aucune conclusion « supprimer / purger » sans
  > ce croisement**. Sort final au terme de la durée d'utilité courante — code du patrimoine (§5.11).
  > Une durée d'utilité courante débouche sur un sort final
  > (élimination visée ou versement), pas sur une suppression sèche.

---

## 6. Procédures et délais

- **Délais applicables à un traitement sectoriel** — branches transverses (`violations.md`, `droits-personnes.md`).
  > Sortie sans texte reçu : « Point à vérifier — délais applicables à un traitement sectoriel — branches transverses (`violations.md`, `droits-personnes.md`) ».
  > **Carte interne — ne pas restituer sans texte reçu** : Pas de délai propre : 72 h, 1 mois, consultation → branches transverses.
- Séquence **mise en conformité d'un service existant** : cartographier →
  registre → bases légales et durées (textes sectoriels d'abord) →
  information → sous-traitants et sécurité → prioriser par risque (§11).
  Annoncer les hypothèses ; demander ce qui manque.

---

## 7. Déclencheurs de vérification

Appliquer le socle-sources (matrice §2.2 du `SKILL.md`) avant de conclure
sur :

- la **base légale** et toute **durée de conservation** d'un traitement
  sectoriel (texte imposant le traitement, référentiel CNIL daté) ;
- le **régime de publicité ou de communication** d'un document (état civil,
  listes électorales, urbanisme, actes en ligne) ;
- la **répartition des responsabilités** commune / État / CCAS / EPCI ;
- le caractère **obligatoire d'une AIPD** (listes CNIL en vigueur) ;
- toute **doctrine CNIL ou CADA** mobilisée (version à dater) ;
- la **qualification de régime** aux frontières PM (`analyse-situation.md`) ;
- l'**exception domestique** et le responsable d'une captation par un agent
  (§5.7 : doctrine datée, aucune décision lue sur le lieu de travail).

---

## 8. Pièges & confusions fréquentes

- **Partage des obligations entre commune et État pour un traitement imposé par l'État** — RGPD ; `gouvernance-registre.md`.
  > Sortie sans texte reçu : « Point à vérifier — partage des obligations
  > entre commune et État pour un traitement imposé par l'État — RGPD ;
  > `gouvernance-registre.md` ».
  > **Carte interne — ne pas restituer sans texte reçu** : **« Traitement imposé par l'État = commune dispensée »** : faux. La
  > commune conserve des obligations sur son périmètre (registre, sécurité,
  > information). Déterminer qui fait quoi, jamais « personne ».
- **Publication de délibérations ou d'arrêtés nominatifs** (§5.10) : articulation de la publicité des actes et de la protection des personnes — doctrine CNIL/CADA (version datée), §5.10.
  > Sortie sans texte reçu : « Point à vérifier — articulation de la publicité des actes et de la protection des personnes — doctrine CNIL/CADA (version datée) ».
  > **Carte interne — ne pas restituer sans texte reçu** : **Publier des délibérations ou arrêtés nominatifs sans occultation**
  > (§5.10) : transparence de l'acte ≠ exposition des personnes.
- **Fichier de service et communication ou vœux du maire** : usage d'un fichier de service pour la communication, en période électorale — doctrine CNIL élections (version datée), §5.2.
  > Sortie sans texte reçu : « Point à vérifier — usage d'un fichier de service pour la communication, en période électorale — doctrine CNIL élections (version datée) ».
  > **Carte interne — ne pas restituer sans texte reçu** : **Réutiliser un fichier de service pour la communication ou les vœux du
  > maire** : détournement de finalité, aggravé en période électorale (§5.2).
  > Bloquer ; proposer la voie licite (consentement dédié).
- **Droit à l'image et protection des données** : articulation du droit à l'image et du RGPD — droit à l'image ; RGPD.
  > Sortie sans texte reçu : « Point à vérifier — articulation du droit à l'image et du RGPD — droit à l'image ; RGPD ».
  > **Carte interne — ne pas restituer sans texte reçu** : **Confondre droit à l'image et protection des données** : les deux
  > s'appliquent — une autorisation d'image ne vaut pas conformité RGPD, et
  > inversement.
- **Statut du CCAS et commune** (§5.4) : statut du CCAS — CASF (§5.4).
  > Sortie sans texte reçu : « Point à vérifier — statut du CCAS et
  > conséquences sur registre, mentions et réponses aux personnes — CASF ».
  > **Carte interne — ne pas restituer sans texte reçu** : **Fondre le CCAS dans la commune** (§5.4) : registres, mentions et
  > réponses aux personnes erronés en cascade.
- **Base légale d'un service public obligatoire** : base légale d'un service public obligatoire — RGPD, art. 6 ; socle §4.
  > Sortie sans texte reçu : « Point à vérifier — base légale d'un traitement
  > relevant d'un service public obligatoire — RGPD, art. 6 ; socle §4 ».
  > **Carte interne — ne pas restituer sans texte reçu** : **Retenir le consentement pour un service public obligatoire** : requalifier (socle §4) ; pertinent pour le seul facultatif.
- **Conclusion d'effacement et croisement archives** (§5.11) — code du patrimoine (§5.11).
  > Sortie sans texte reçu : « Point à vérifier — conclusion d'effacement et
  > croisement avec les archives — code du patrimoine (§5.11) ».
  > **Carte interne — ne pas restituer sans texte reçu** : **Conclure « supprimer » sans le croisement archives** (§5.11).
- **Régime de la vidéoverbalisation** : régime de la vidéoverbalisation — loi 78-17, art. 87 (→ `analyse-situation.md` §2).
  > Sortie sans texte reçu : « Point à vérifier — régime de la vidéoverbalisation — loi 78-17, art. 87 (→ `analyse-situation.md` §2) ».
  > **Carte interne — ne pas restituer sans texte reçu** : **Analyser la vidéoverbalisation sous le seul RGPD** : erreur de régime →
  > `analyse-situation.md` §2.
- **Responsable d'un enregistrement fait par un agent et qualification d'un enregistrement de réunion** (§5.7) : qualification pénale → **BASCULE vers `recherche-juridique`** (disponibilité à indiquer ; si absent : limite signalée, fond non traité).
  > Sortie sans texte reçu : « Point à vérifier — responsable de traitement
  > d'un enregistrement fait par un agent, qualification d'un enregistrement
  > de réunion — RGPD, art. 4 point 7 et art. 26.1 (§5.7) ».
  > **Carte interne — ne pas restituer sans texte reçu** : **Faire de la collectivité, d'office, le responsable d'un enregistrement
  > fait par un agent** (§5.7), ou écrire qu'un enregistrement de réunion est
  > « illégal » sans la qualification pénale de `recherche-juridique`.

---

## 9. Données / références à vérifier

Ne jamais citer de mémoire ; vérifier en version consolidée ou dater :

- Code civil et IGREC (état civil : tenue, publicité, délivrance).
- Code électoral (REU, communication des listes, conditions) : art. L. 16
  et L. 37 relevés le 2026-12-10 (§5.2), à relire en session.
- Code de l'éducation (transmissions scolaires, ONDE).
- CGCT (cimetières, publicité des actes).
- CASF (registre canicule : art. L. 121-6-1, R. 121-5 et R. 121-8 relevés le
  2026-12-10, §5.4 ; domiciliation, aide sociale, partage d'informations).
- Volet budgétaire ou comptable rencontré → **BASCULE vers `dirfi-fpt`**
  (disponibilité à indiquer ; si absent : limite signalée, fond non traité).
- Code de l'urbanisme + CRPA (SVE, ADS, publicité, open data) ; loi pour
  une République numérique (seuils).
- CSI (vidéoprotection, caméras-piétons) → **BASCULE vers `dpm-fpt`**
  (disponibilité à indiquer ; si absent : limite signalée, fond non traité).
- Code du patrimoine (communicabilité : art. L. 213-2 ; élimination :
  art. R. 212-51 et L. 212-2) : relevés le 2026-12-10, à relire en session.
- Référentiels et durées CNIL sectoriels (collectivités, GRU, RH, vidéo) ;
  doctrine élections, cookies et traceurs, publication des documents
  administratifs (CNIL/CADA) ; listes AIPD — **toujours dater la version**.
- [RGPD consolidé](https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504),
  art. 2.2.c, 4.7, 5.1.c, 6, 13, 14, 26 et 88 : lus par l'auteur du skill le
  07/12/2026 (provenance, non vérification en session). Lecture de la
  review sur cnil.fr le 2026-12-10, à relire en session avant usage, pour
  les art. 2.2, 4 point 7, 5.1, 6.1, 6.3, 13.1, 14.1 et 26.1 ; art. 88
  non lu (⚠️ non vérifié). CJUE C-212/13 ; CNIL 11/05/2026 ; déclaration
  CEPD 1/2026 du 13 octobre 2026, points 13–14 : consultées par l'auteur
  le 07/12/2026 — ⚠️ non vérifiées en session, à reconfirmer par outil
  avant toute citation — captation par un agent (§5.7).

---

## 10. Livrables

- **Avis DPO sectoriel** → `assets/avis-dpo-modele.md`.
- **Fiche de registre** par traitement → `assets/fiche-registre-modele.md`.
- **AIPD** (scolaire, action sociale, vidéo) → `assets/aipd-modele.md`.
- **Mention d'information** → `assets/mention-information-modele.md`.
- **Réponse à une demande de droits** → `assets/reponse-droits-modele.md`.
- Éléments obligatoires communs : responsable de traitement exact, régime,
  base légale sourcée ou « à vérifier », renvois aux branches mobilisées,
  recommandation finale au responsable de traitement.

---

## 11. Double échelle [risque / confiance]

Repères par famille (cf. `SKILL.md` §5.1) :

- **Niveau de risque et confiance par famille de traitements** — échelle de `SKILL.md` §5.1.
  > Sortie sans texte reçu : « Point à vérifier — niveau de risque et de
  > confiance du traitement concerné — échelle de `SKILL.md` §5.1 ».
  > **Carte interne — ne pas restituer sans texte reçu** : Repères par famille (cf. `SKILL.md` §5.1) :
  > - **Critique** : action sociale (données sensibles + personnes
  > vulnérables), données de santé scolaires (PAI), régime mal qualifié.
  > - **Élevé** : scolaire et petite enfance (mineurs, grande échelle),
  > vidéoprotection, publication non occultée, fichiers en période
  > électorale, données syndicales, captation par un agent (enregistrement
  > allégué ou établi ; clandestinité à établir). Un fait rapporté au
  > conditionnel reste au conditionnel ; l'hypothèse aggravante
  > (clandestinité, usagers enregistrés) est signalée comme telle.
  > - **Moyen** : GRU, urbanisme courant, téléservices standard, funéraire.
  > - **Faible** : traitements internes sans donnée sensible ni diffusion.
  > - **Confiance** : « stable » pour les principes ; « à vérifier » pour toute
  > durée, publicité, répartition État/commune et doctrine non datée en
  > session ; « jurisprudentiel » pour réseaux sociaux et open data fins.

---

## 12. Checklist de branche

1. Routeur passé : régime et **responsable de traitement** (commune, CCAS,
   État, EPCI) désignés ?
2. Texte sectoriel identifié — « à confirmer en version consolidée » si
   non vérifié en session ?
3. Base légale : source lue en session (RGPD, art. 6 ; socle §4) ?
4. Personnes concernées et catégories de données : niveau de risque et AIPD
   examinés sur les listes CNIL lues en session (→ `aipd.md`) ?
5. Publication ou transmission : texte et doctrine lus en session (§5.10) ?
6. Fichiers de service et élu en cause : doctrine CNIL élections lue en
   session (§5.2) ?
7. Cumul droit à l'image + données personnelles traité si images ?
   Captation par un agent : responsable qualifié (agent, collectivité, hors
   champ) avant tout conseil (§5.7) ?
8. Archives : texte lu en session avant toute conclusion d'effacement
   (§5.11) ?
9. Doctrine CNIL / CADA citée **avec sa date** ?
10. Renvois `dpm-fpt` / `drh-fpt` / `dsi-fpt` / `dirfi-fpt` (BASCULE annoncée,
    disponibilité indiquée, absence signalée) et branches transverses sans
    duplication ?
11. Sortie = recommandation au responsable de traitement, pas décision
    (garde-fou §5.2.a) ?

> **Carte interne — ne pas restituer sans texte reçu** (points 3, 4, 5, 6 et 8) : 3. Base légale sans consentement par défaut (sauf facultatif réel) ?
> 4. Personnes vulnérables ou données sensibles → risque relevé, AIPD
> examinée ?
> 5. Publication ou transmission → occultation / anonymisation traitée ?
> 6. Frontière fichiers de service / usage politique vérifiée si élu en cause ?
> 8. Croisement archives fait avant toute conclusion d'effacement ?
