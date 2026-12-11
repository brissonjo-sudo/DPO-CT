# Branche — Sous-traitance & transferts

## 1. Périmètre / Exclusions

**Couvre** : la qualification des acteurs (responsable de traitement,
sous-traitant, responsables conjoints — art. 26 RGPD, à confirmer en version
consolidée —, destinataire), le contrat de sous-traitance (art. 28 RGPD, à
confirmer en version consolidée) et ses clauses obligatoires, la chaîne de
sous-traitance, les transferts hors UE (chap. V RGPD, à confirmer en
version consolidée) et le **contenu RGPD** des clauses dans la commande
publique.

**Exclut** : la sécurité de fond (mesures, habilitations, traçabilité) →
`securite-traitements.md` ; la mise en œuvre technique de la sécurité de
l'hébergement → **BASCULE vers `dsi-fpt`**, annoncée avant tout volet
technique (disponibilité à indiquer ; si absent : limite signalée, fond non
traité) — un renvoi à un service (« la DSI ») suit la même règle ; la
violation chez un sous-traitant → `violations.md` ; le fond du droit de la commande publique (analyse des
offres, passation, exécution, avenant, modification du marché) →
**BASCULE vers `dcp-fpt`** (disponibilité à indiquer ; si absent : limite signalée, fond non traité) ;
l'incidence financière ou comptable d'un marché (pénalités, imputation,
exécution budgétaire) → **BASCULE vers `dirfi-fpt`** (disponibilité à indiquer ; si absent : limite signalée, fond non traité) ;
vigueur des textes et jurisprudence CJUE de fond → **BASCULE vers
`recherche-juridique`** (disponibilité à indiquer ; si absent : limite signalée, fond non traité).

## 2. Questions couvertes

- Ce prestataire est-il sous-traitant, responsable conjoint ou destinataire ?
- Que doit contenir le contrat art. 28 ? Notre marché est-il conforme ?
- Le sous-traitant peut-il recruter un sous-traitant ultérieur ?
- Cet hébergement (cloud, SaaS) emporte-t-il un transfert hors UE ?
  Quelles garanties exiger d'un éditeur américain ?
- Comment encadrer un échange entre administrations
  (dites-le-nous-une-fois) ? Quelle convention entre commune et CCAS ?

## 3. Arbre de traitement

1. **Question** : qui intervient sur les données, et à quel titre ?
2. **Variables à lever** (§4) : acteurs, rôle réel, localisation, droit
   applicable à l'hébergeur, stade du marché.
3. **Décision** : qualifier chaque acteur → instrument requis (contrat
   art. 28, accord art. 26, convention, mention de destinataire) →
   transfert hors UE ? → outil et mesures supplémentaires éventuelles.
4. **Vérification** : matrice §2.2 du `SKILL.md` — contenu du contrat,
   régime des transferts, jurisprudence CJUE : socle-sources.
5. **Livrable** : avis DPO avec checklist contractuelle (§10).

## 4. Variables à lever

Avant de trancher, clarifier :

- **Qui détermine finalités et moyens** ? Qui exécute sur instructions ?
- **Responsable de traitement** : commune, EPCI, CCAS (personne morale
  distincte), syndicat, État ? → réflexe `socle-sources-verification.md` §4.
  > Sortie sans texte reçu : « Point à vérifier — statut juridique du CCAS et des autres entités responsables de traitement — code de l'action sociale et des familles pour le CCAS ; `socle-sources-verification.md` §4 ».
- **Régime applicable** : RGPD ou Police-Justice (STOP RÉGIME, `SKILL.md`
  §5.2.b) — les règles de sous-traitance et de transfert diffèrent.
- **Nature de la prestation** : hébergement, édition, maintenance avec
  accès aux données, prestation sans accès ?
- **Localisation** : lieu de stockage, lieux d'**accès** (support, admin à
  distance), droit applicable à la société mère.
- **Stade de la commande publique** : DCE, marché notifié, en exécution ?
- **Chaîne** : sous-traitants ultérieurs déclarés ? Liste disponible ?
- **Données et personnes** : données sensibles, mineurs, action sociale →
  relève le risque (§11).

## 5. Règles métier

### 5.1 Qualification des acteurs

- **Critère de qualification du responsable de traitement** — RGPD, art. 4 point 7.
  > Sortie sans texte reçu : « Point à vérifier — critère de qualification du responsable de traitement — RGPD, art. 4 point 7 ».
  > **Carte interne — ne pas restituer sans texte reçu** : Applique le critère unique : **qui détermine les finalités et les moyens
  > essentiels ?** Celui-là est responsable de traitement.
- **Critère de qualification du sous-traitant** — RGPD, art. 28.
  > Sortie sans texte reçu : « Point à vérifier — critère de qualification du sous-traitant — RGPD, art. 28 — à confirmer en version consolidée ».
  > **Carte interne — ne pas restituer sans texte reçu** : Traite comme **sous-traitant** celui qui agit **uniquement sur
  > instructions documentées**, pour le compte du responsable de traitement.
- **Régime des responsables conjoints et accord entre eux** — RGPD, art. 26.1.
  > Sortie sans texte reçu : « Point à vérifier — régime des responsables conjoints et accord entre eux — RGPD, art. 26.1 ».
  > **Carte interne — ne pas restituer sans texte reçu** : Qualifie de **responsables conjoints** (art. 26.1 RGPD, texte lu sur
  > cnil.fr le 2026-12-10 — à relire en session avant usage) ceux qui
  > déterminent conjointement finalités et moyens. Ils définissent de manière
  > transparente leurs obligations respectives (exercice des droits,
  > information des art. 13 et 14) **par voie d'accord entre eux**, pas par
  > un contrat art. 28.
  - **Cas où un accord entre responsables conjoints est requis** — RGPD, art. 26.1.
    > Sortie sans texte reçu : « Point à vérifier — cas où un accord entre responsables conjoints est requis — RGPD, art. 26.1 ».
    > **Carte interne — ne pas restituer sans texte reçu** : **Exception** : pas d'accord requis **si, et dans la mesure où**, leurs
    > obligations respectives sont définies par le droit de l'Union ou de
    > l'État membre (cas fréquent entre personnes publiques). L'accord couvre
    > alors ce que le texte ne règle pas.
  - **Point de contact, mise à disposition de l'accord et exercice des droits** — RGPD, art. 26.2 et art. 26.3.
    > Sortie sans texte reçu : « Point à vérifier — point de contact, mise à disposition de l'accord et exercice des droits auprès de chaque responsable conjoint — RGPD, art. 26.2 et art. 26.3 ».
    > **Carte interne — ne pas restituer sans texte reçu** : L'accord peut désigner un point de contact pour les personnes. Les
    > grandes lignes de l'accord sont mises à leur disposition (art. 26.2) ;
    > elles peuvent exercer leurs droits à l'égard de et contre chacun des
    > responsables (art. 26.3) — mêmes lecture et réserve.
  - **Effet de l'absence d'accord sur la qualification de responsables conjoints** — jurisprudence CJUE, à rechercher en session → **BASCULE vers `recherche-juridique`** (disponibilité à indiquer ; si absent : limite signalée, fond non traité).
    > Sortie sans texte reçu : « Point à vérifier — effet de l'absence d'accord sur la qualification de responsables conjoints — jurisprudence CJUE, à rechercher en session ».
    > **Carte interne — ne pas restituer sans texte reçu** : L'absence d'accord n'empêche pas la qualification de responsables
    > conjoints : la qualification suit les faits (jurisprudence CJUE non lue,
    > à rechercher via `recherche-juridique`).
- **Qualification de destinataire et conséquences** — RGPD, art. 28 et art. 30.
  > Sortie sans texte reçu : « Point à vérifier — qualification de destinataire et conséquences (contrat art. 28, base juridique, registre) — RGPD, art. 28 et art. 30 — à confirmer en version consolidée ».
  > **Carte interne — ne pas restituer sans texte reçu** : Qualifie de **destinataire** l'organisme qui reçoit les données pour ses
  > propres besoins : pas de contrat art. 28, mais une base juridique de
  > transmission et une mention au registre.
- **Qualification d'un prestataire et réutilisation des données par un sous-traitant** — RGPD, art. 4 point 7, art. 28 et art. 28.10.
  > Sortie sans texte reçu : « Point à vérifier — qualification d'un prestataire d'après les faits ou d'après l'intitulé du contrat — RGPD, art. 4 point 7 et art. 28 ; doctrine CEPD/CNIL non lue ».
  >
  > Sortie sans texte reçu : « Point à vérifier — situation d'un sous-traitant qui réutilise les données pour son propre compte — RGPD, art. 28.10 ».
  > **Carte interne — ne pas restituer sans texte reçu** : **Qualification d'un prestataire d'après les faits ; réutilisation des données par un sous-traitant** — Requalifie d'après les **faits**, pas d'après l'intitulé du contrat : un
  > « sous-traitant » qui réutilise les données pour son compte (statistiques,
  > amélioration produit, IA) devient responsable pour ces réutilisations.
- **Statut du CCAS, de l'EPCI et des syndicats par rapport à la commune ; encadrement de leurs échanges** — code de l'action sociale et des familles pour le CCAS.
  > Sortie sans texte reçu : « Point à vérifier — statut du CCAS, de l'EPCI et des syndicats par rapport à la commune, et encadrement de leurs échanges — code de l'action sociale et des familles pour le CCAS ; textes propres à chaque entité, à lire en session ».
  > **Carte interne — ne pas restituer sans texte reçu** : Commune et **CCAS** : deux responsables de traitement distincts. Tout
  > partage de moyens ou de données s'encadre par convention. Même réflexe
  > avec l'EPCI et les syndicats.

### 5.2 Contrat art. 28 — contenu obligatoire

- **Contenu obligatoire du contrat de sous-traitance** — RGPD, art. 28.3 (texte à relire en session).
  - a) **Instructions documentées du sous-traitant** — RGPD, art. 28.3 a.
    > Sortie sans texte reçu : « Point à vérifier — instructions documentées du sous-traitant et transferts hors UE — RGPD, art. 28.3 a ».
    > **Carte interne — ne pas restituer sans texte reçu** : **Instructions documentées, y compris pour les transferts hors UE** — a) ne traite les données que sur **instruction documentée**, y compris
    > pour les transferts hors UE, sauf obligation du droit de l'Union ou de
    > l'État membre ; il informe alors le responsable avant le traitement,
    > sauf interdiction du droit pour motif important d'intérêt public ;
  - b) **Confidentialité des personnes autorisées** — RGPD, art. 28.3 b.
    > **Carte interne — ne pas restituer sans texte reçu** : b) veille à l'**engagement de confidentialité** (ou à l'obligation
    > légale de confidentialité) des personnes autorisées ;
  - c) **Mesures de sécurité du sous-traitant** — RGPD, art. 28.3 c et art. 32 (exigences → `securite-traitements.md`). Mise en œuvre technique → **BASCULE vers `dsi-fpt`** (disponibilité à indiquer ; si absent : limite signalée, fond non traité) ; aucune mention d'un service (« la DSI ») sans cette BASCULE au même endroit, y compris dans un brouillon.
    > **Carte interne — ne pas restituer sans texte reçu** : c) prend les mesures de l'art. 32 (exigences →
    > `securite-traitements.md`) ;
  - d) **Recours à un sous-traitant ultérieur** — RGPD, art. 28.3 d (voir ci-dessous).
    > **Carte interne — ne pas restituer sans texte reçu** : d) respecte les conditions des paragraphes 2 et 4 pour recruter un
    > sous-traitant ultérieur (voir ci-dessous) ;
  - e) **Assistance pour l'exercice des droits** — RGPD, art. 28.3 e.
    > **Carte interne — ne pas restituer sans texte reçu** : e) aide le responsable, par des mesures techniques et organisationnelles
    > appropriées et dans toute la mesure du possible, à donner suite aux
    > demandes d'exercice des droits ;
  - f) **Assistance pour les obligations des art. 32 à 36** — RGPD, art. 28.3 f.
    > **Carte interne — ne pas restituer sans texte reçu** : f) aide le responsable pour les obligations des art. 32 à 36 ;
  - g) **Sort des données au terme de la prestation** — RGPD, art. 28.3 g.
    > **Carte interne — ne pas restituer sans texte reçu** : g) au choix du responsable, supprime ou renvoie les données au terme de
    > la prestation et détruit les copies, sauf conservation exigée par le
    > droit (articulation avec les archives publiques à examiner) ;
  - h) **Information, audits et inspections** — RGPD, art. 28.3 h.
    > **Carte interne — ne pas restituer sans texte reçu** : h) met à disposition les informations nécessaires pour démontrer la
    > conformité et permet les **audits**, y compris les inspections, par le
    > responsable ou un auditeur mandaté, et y contribue.
  - **Alinéa final** — RGPD, art. 28.3, dernier alinéa.
    > Sortie sans texte reçu : « Point à vérifier — clauses obligatoires du contrat de sous-traitance (introduction, a à h et dernier alinéa) — RGPD, art. 28.3 — texte à lire en session ».
    > **Carte interne — ne pas restituer sans texte reçu** (alinéa final) : le sous-traitant informe immédiatement le
    > responsable si une instruction lui paraît violer le RGPD ou d'autres
    > dispositions du droit de l'Union ou des États membres sur la
    > protection des données.
  > **Carte interne — ne pas restituer sans texte reçu** (introduction) : Vérifie **chaque élément obligatoire** (art. 28.3 RGPD, texte lu sur
  > cnil.fr le 2026-12-10 — à relire en session avant usage). Le contrat ou
  > autre acte juridique lie le sous-traitant au responsable et définit :
  > objet et durée, nature et finalité, type de données, catégories de
  > personnes, **obligations et droits du responsable**. Il prévoit que le
  > sous-traitant :
- **Conditions de recrutement d'un sous-traitant ultérieur** — RGPD, art. 28.2 et art. 28.4.
  > Sortie sans texte reçu : « Point à vérifier — conditions de recrutement d'un sous-traitant ultérieur — RGPD, art. 28.2 et art. 28.4 ».
  > **Carte interne — ne pas restituer sans texte reçu** : **Sous-traitance ultérieure** (art. 28.2 RGPD, même lecture et même
  > réserve) : le sous-traitant recrute un autre sous-traitant avec
  > l'**autorisation écrite préalable, spécifique ou générale**, du
  > responsable. En cas d'autorisation générale, il l'informe de tout
  > changement envisagé (ajout ou remplacement) et le responsable peut
  > s'y **opposer**. Exige cette mécanique au contrat, non une simple
  > information a posteriori.
- **Conséquence de l'absence d'un élément obligatoire du contrat** — RGPD, art. 28.3 ; à formuler dans l'avis.
  > Sortie sans texte reçu : « Point à vérifier — conséquence de l'absence d'un élément obligatoire du contrat de sous-traitance — RGPD, art. 28.3 ».
  > **Carte interne — ne pas restituer sans texte reçu** : Un élément obligatoire manquant = **non-conformité du contrat**, pas une
  > simple faiblesse. Dis-le dans l'avis.
- **Chaîne de sous-traitance : liste des sous-traitants ultérieurs et répercussion des obligations** — RGPD, art. 28.2 et art. 28.4.
  > Sortie sans texte reçu : « Point à vérifier — liste des sous-traitants ultérieurs et répercussion des obligations — RGPD, art. 28.2 et art. 28.4 ».
  > **Carte interne — ne pas restituer sans texte reçu** : Chaîne : exige la **liste à jour** des sous-traitants ultérieurs et la
  > répercussion des mêmes obligations ; une chaîne non tracée = risque en soi.

### 5.3 Commande publique

- Le DPO fixe le **contenu RGPD** des clauses : éléments du §5.2,
  localisation et accès, chaîne de sous-traitance, audit, sort des données.
  Il recommande qu'elles figurent **dès le DCE** (CCAP ou annexe dédiée).
- Exigences RGPD à porter dans le dossier de consultation quand le
  traitement le justifie (hébergement, localisation, certifications) :
  les formuler, sans les intégrer lui-même à la procédure.
- Marché en cours sans clause : signaler l'écart, recommander de le
  régulariser sans attendre et documenter (accountability). Le DPO fournit
  le contenu des clauses manquantes.
- **Clause « sécurité » d'une trame ou d'une liste de clauses** (y compris un brouillon) : mise en œuvre technique → **BASCULE vers `dsi-fpt`** (disponibilité à indiquer ; si absent : limite signalée, fond non traité) ; aucune mention d'un service (« la DSI ») sans cette BASCULE au même endroit.
- → **BASCULE vers `dcp-fpt`** (disponibilité à indiquer ; si absent : limite signalée, fond non traité) : analyse des offres (pondération, critères),
  passation, avenant, modification et exécution du marché. Annoncer la
  BASCULE avant la phrase qui confie le volet ; skill absent → signaler la
  limite et s'arrêter, sans traiter le fond.
- → **BASCULE vers `dirfi-fpt`** (disponibilité à indiquer ; si absent : limite signalée, fond non traité) : incidence financière ou comptable (pénalités,
  coût d'un avenant, imputation). Même règle d'annonce et d'absence.

### 5.4 Transferts hors UE (chap. V RGPD — à confirmer en version consolidée)

- Raisonne en trois temps : **1)** existence d'un transfert ? **2)** choix de l'outil ? **3)** suffisance de l'outil en pratique ? — RGPD, chap. V — à confirmer en version consolidée.
  > Sortie sans texte reçu : « Point à vérifier — notion de transfert hors UE (stockage, accès depuis un pays tiers) — RGPD, chap. V — à confirmer en version consolidée ».
  >
  > Sortie sans texte reçu : « Point à vérifier — outils de transfert (adéquation, CCT, règles d'entreprise contraignantes, dérogations) — RGPD, art. 44 et s. ; art. 46.1 et 46.2 ; art. 49.1 ».
  > **Carte interne — ne pas restituer sans texte reçu** : Raisonne en trois temps : **1)** y a-t-il transfert (stockage, mais aussi
  > simple **accès** depuis un pays tiers, maintenance comprise) ? **2)** quel
  > **outil** : décision d'adéquation, clauses contractuelles types (CCT —
  > version en vigueur à dater), règles d'entreprise contraignantes,
  > dérogations résiduelles ? **3)** l'outil suffit-il en pratique ?
- **Évaluation du droit du pays tiers et mesures supplémentaires après les CCT** — jurisprudence CJUE (Schrems II) ; recommandations CEPD 01/2020 ; guide CNIL d'analyse d'impact des transferts → **BASCULE vers `recherche-juridique`** (disponibilité à indiquer ; si absent : limite signalée, fond non traité).
  > Sortie sans texte reçu : « Point à vérifier — évaluation du droit du pays tiers et mesures supplémentaires après les CCT — jurisprudence CJUE (Schrems II) et recommandations CEPD 01/2020, à vérifier en session ».
  > **Carte interne — ne pas restituer sans texte reçu** : Post-**Schrems II** (jurisprudence CJUE — à vérifier en session avant
  > citation) : les CCT n'exonèrent pas d'une **évaluation du droit du pays
  > tiers** ni, si besoin, de **mesures supplémentaires** (chiffrement à clés
  > maîtrisées côté UE, pseudonymisation...) — recommandations CEPD 01/2020,
  > v2.0 du 18 juin 2021 selon une source indirecte (à confirmer sur
  > edpb.europa.eu) ; guide CNIL d'analyse d'impact des transferts, version
  > finale 2025 selon une source indirecte (à confirmer).
- **Hébergeur soumis à des lois extraterritoriales** — doctrine CEPD et jurisprudence CJUE sur les transferts → **BASCULE vers `recherche-juridique`** (disponibilité à indiquer ; si absent : limite signalée, fond non traité).
  > Sortie sans texte reçu : « Point à vérifier — incidence d'une loi extraterritoriale sur un hébergement situé dans l'UE — doctrine CEPD et jurisprudence CJUE sur les transferts, à rechercher en session ».
  > **Carte interne — ne pas restituer sans texte reçu** : Hébergeur soumis à des **lois extraterritoriales** (éditeurs américains) :
  > un stockage « en Europe » ne clôt pas l'analyse si la société reste
  > soumise à un droit tiers permettant l'accès. Évalue le risque réel,
  > documente-le, propose alternatives ou mesures.
- **Exigences de type SecNumCloud et collectivités** — loi 2024-449, art. 31 ; décret 2026-272 du 14/04/2026 (LEGITEXT000053901914).
  > Sortie sans texte reçu : « Point à vérifier — application aux collectivités des exigences de type SecNumCloud (secteur public) — loi 2024-449, art. 31 ; décret 2026-272 du 14/04/2026 (LEGITEXT000053901914) ».
  > **Carte interne — ne pas restituer sans texte reçu** : Secteur public : l'art. 31 de la loi 2024-449 et le décret 2026-272 du
  > 14/04/2026 (LEGITEXT000053901914 ; art. 1 à 3 :
  > LEGIARTI000053901923, LEGIARTI000053901925, LEGIARTI000053901928 —
  > relevés le 2026-12-10, à relire en session avant usage) imposent des
  > exigences de type SecNumCloud aux administrations, opérateurs et
  > groupements d'intérêt public **de l'État**. Ils ne s'appliquent pas, en
  > l'état, aux collectivités : pour elles, SecNumCloud et « cloud de
  > confiance » restent une **doctrine d'appui**, à dater. Vérifier toute
  > extension législative en cours (statut non vérifié).
- **Dérogations de l'art. 49 pour une collectivité** — RGPD, art. 49.1, 49.3 et 49.4.
  > Sortie sans texte reçu : « Point à vérifier — régime des dérogations de l'art. 49 pour une collectivité — RGPD, art. 49.1, 49.3 et 49.4 ».
  > **Carte interne — ne pas restituer sans texte reçu** : **Art. 49.3 RGPD** (texte lu sur cnil.fr le 2026-12-10 — à relire en
  > session avant usage) : les points a), b) et c) du premier alinéa du 49.1
  > (consentement explicite, contrat) **et le second alinéa du 49.1**
  > (intérêts légitimes impérieux) ne s'appliquent pas aux activités des
  > autorités publiques dans l'exercice de leurs prérogatives de puissance
  > publique. Pour une collectivité, ces dérogations sont donc exclues dans
  > ce cadre. Restent à examiner les autres points du 49.1 (d à g, dont les
  > motifs importants d'intérêt public — conditions de l'art. 49.4 à
  > confirmer), toujours à titre résiduel.
- **Validité d'une décision d'adéquation (dont cadre UE–États-Unis)** — à vérifier en session.
  > Sortie sans texte reçu : « Point à vérifier — validité d'une décision d'adéquation (dont cadre UE–États-Unis) — décision d'adéquation en vigueur, à dater et vérifier en session ».
  > **Carte interne — ne pas restituer sans texte reçu** : Décisions d'adéquation (dont cadre UE–États-Unis) : **validité à vérifier
  > en session** — ne jamais affirmer de mémoire qu'un cadre est en vigueur.

### 5.5 Échanges entre administrations

- **Encadrement d'un échange entre administrations** — RGPD ; CRPA et textes d'application, à vérifier.
  > Sortie sans texte reçu : « Point à vérifier — encadrement d'un échange entre administrations — RGPD ; CRPA et textes d'application, à vérifier ».
  > **Carte interne — ne pas restituer sans texte reçu** : Un échange entre administrations (API, dites-le-nous-une-fois, CRPA — à
  > vérifier) reste un **traitement à encadrer** : base juridique, finalité,
  > minimisation, information des personnes, registre des deux côtés.
- **Qualification de l'administration destinataire d'un échange** — RGPD, art. 4 point 7.
  > Sortie sans texte reçu : « Point à vérifier — qualification de l'administration destinataire d'un échange — RGPD, art. 4 point 7 ».
  > **Carte interne — ne pas restituer sans texte reçu** : Qualifie l'administration destinataire : le plus souvent **responsable de
  > traitement** pour son propre traitement, pas sous-traitant.
- Formalise : convention d'échange ou cadre réglementaire de l'API ;
  textes fondant l'échange (CRPA et application) — à vérifier.

## 6. Procédures et délais

- **Avant contractualisation** : qualification des acteurs → lecture RGPD
  de l'offre (localisation, chaîne) → avis DPO → décision du responsable.
- **Marché public** : clauses RGPD proposées pour le DCE → vérification
  RGPD à l'attribution → suivi en exécution (sous-traitants ultérieurs,
  audits). La conduite de la procédure → **BASCULE vers `dcp-fpt`** (disponibilité à indiquer ; si absent : limite signalée, fond non traité).
- **Fin de contrat** : sort des données exécuté, attestation de suppression
  ou restitution ; croiser avec les archives publiques
  (→ `socle-sources-verification.md` §4).
- Aucun délai chiffré cité de mémoire : vérifier à la source.

## 7. Déclencheurs de vérification

Socle-sources obligatoire (matrice §2.2 du `SKILL.md`) pour : contenu
obligatoire du contrat art. 28 ; régime et outils de transfert (chap. V,
CCT, adéquation) ; jurisprudence CJUE (Schrems II et suites, responsabilité
conjointe) ; recommandations CEPD (mesures supplémentaires) ; doctrine
SecNumCloud / cloud de confiance ; textes CRPA sur les échanges entre
administrations ; toute réforme récente du cadre des transferts.

## 8. Pièges & confusions fréquentes

- **Qualification d'un prestataire : sous-traitant ou responsable conjoint** — RGPD, art. 4 point 7, art. 26 et art. 28.
  > Sortie sans texte reçu : « Point à vérifier — qualification d'un prestataire (sous-traitant ou responsable conjoint) — RGPD, art. 4 point 7, art. 26 et art. 28 ».
  > **Carte interne — ne pas restituer sans texte reçu** : Qualifier « sous-traitant » un **responsable conjoint** : éditeur qui
  > réutilise les données pour son compte, plateforme mutualisée codécidée.
- **Contrat art. 28 dans un marché public** — RGPD, art. 28.
  > Sortie sans texte reçu : « Point à vérifier — place du contrat art. 28 dans un marché public — RGPD, art. 28 ».
  > **Carte interne — ne pas restituer sans texte reçu** : **Contrat art. 28 absent du marché public** : la clause se prévoit au DCE,
  > pas après notification.
- **Droit applicable à la société hébergeante** — RGPD, chap. V ; doctrine CEPD.
  > Sortie sans texte reçu : « Point à vérifier — incidence du droit applicable à la société hébergeante sur l'analyse du transfert — RGPD, chap. V ; doctrine CEPD, à vérifier en session ».
  > **Carte interne — ne pas restituer sans texte reçu** : Croire qu'un hébergement « **en Europe** » d'une société américaine règle
  > la question du transfert : le droit applicable à la société compte autant
  > que la localisation des serveurs.
- **Chaîne de sous-traitance ultérieure** — RGPD, art. 28.2 et art. 28.4.
  > Sortie sans texte reçu : « Point à vérifier — liste des sous-traitants ultérieurs et répercussion des obligations — RGPD, art. 28.2 et art. 28.4 ».
  > **Carte interne — ne pas restituer sans texte reçu** : **Chaîne non tracée** : découvrir un sous-traitant ultérieur hors UE en
  > cours d'exécution.
- **Encadrement des échanges entre commune et CCAS** — code de l'action sociale et des familles pour le CCAS.
  > Sortie sans texte reçu : « Point à vérifier — encadrement des échanges entre commune et CCAS — code de l'action sociale et des familles pour le CCAS ; textes propres à chaque entité, à lire en session ».
  > **Carte interne — ne pas restituer sans texte reçu** : **Convention absente entre commune et CCAS** : partage de SI ou d'agents
  > entre deux responsables de traitement distincts, sans encadrement.
- **Distinction entre destinataire et sous-traitant** — RGPD, art. 28.
  > Sortie sans texte reçu : « Point à vérifier — distinction entre destinataire et sous-traitant — RGPD, art. 28 ».
  > **Carte interne — ne pas restituer sans texte reçu** : Confondre **destinataire** et sous-traitant : imposer un contrat art. 28
  > à un organisme qui traite pour son propre compte.
- **Usage des dérogations de l'art. 49** — RGPD, art. 49.
  > Sortie sans texte reçu : « Point à vérifier — régime des dérogations de l'art. 49 pour une collectivité — RGPD, art. 49.1 et art. 49.3 ».
  > **Carte interne — ne pas restituer sans texte reçu** : Retenir une dérogation (art. 49 RGPD — à confirmer) comme outil
  > **structurel** : les dérogations restent résiduelles, et plusieurs sont
  > exclues pour la puissance publique (art. 49.3, §5.4).
- **Accord de responsabilité conjointe et texte définissant les obligations** — RGPD, art. 26.1.
  > Sortie sans texte reçu : « Point à vérifier — exception à l'accord de responsabilité conjointe lorsqu'un texte définit les obligations — RGPD, art. 26.1 ».
  > **Carte interne — ne pas restituer sans texte reçu** : Exiger un **accord de responsabilité conjointe** alors qu'un texte
  > définit déjà les obligations de chacun : l'exception de l'art. 26.1
  > joue (§5.1).

## 9. Données / références à vérifier

Ne jamais citer de mémoire ; vérifier en session ou assortir de la réserve :

- Art. 26, 28, 44 et s. (chap. V) RGPD — « à confirmer en version consolidée ».
  Les art. 26.1, 28.2, 28.3, 44, 46.1, 46.2, 49.1 et 49.3 ont été lus sur
  cnil.fr le 2026-12-10 : provenance de la review, non vérification de
  session — à relire avant usage.
- **Loi 78-17** et décret 2019-536 — jamais de mémoire, vérification en
  session. **Veille** : la version consolidée du décret 2019-536 datée du
  06/12/2026 (Légifrance, contenu non lu) est postérieure à la veille du
  03/11/2026 ; identifier les articles modifiés avant tout usage.
- **CCT** : décision d'exécution applicable et version — à dater.
- **Décisions d'adéquation** (dont cadre UE–États-Unis) — validité en session.
- **Jurisprudence CJUE** transferts, responsabilité — **BASCULE vers `recherche-juridique`** (disponibilité à indiquer ; si absent : limite signalée, fond non traité).
- **Recommandations CEPD** mesures supplémentaires — version à dater.
- **SecNumCloud / circulaires cloud de l'État** — version et champ à dater.
- **CRPA** et textes dites-le-nous-une-fois — à vérifier.

## 10. Livrables

- **Avis DPO** (qualification, conformité contractuelle, transferts) →
  `assets/avis-dpo-modele.md`. Intègre la **checklist contractuelle** du
  §5.2 : chaque élément coché conforme / absent / à négocier.
- Éléments obligatoires : qualification motivée de chaque acteur, analyse
  de transfert (existence, outil, mesures), écarts contractuels, niveau de
  risque, recommandation au responsable de traitement (garde-fou §5.2.a du
  `SKILL.md`).

## 11. Double échelle [risque / confiance]

- **Niveau de risque élevé** — questions à poser : transfert hors UE sans outil identifié ? droit extraterritorial sur données sensibles ou d'action sociale ? contrat art. 28 absent d'un marché en cours ? Niveau à fixer d'après le texte lu en session.
  > **Carte interne — ne pas restituer sans texte reçu** : **Risque élevé par défaut** : transfert hors UE sans outil identifié,
  > droit extraterritorial sur données sensibles ou d'action sociale, contrat
  > art. 28 absent d'un marché en cours.
- **Niveau de risque critique** — questions à poser : données sensibles ou personnes vulnérables ? chaîne non tracée hors UE ? Niveau et conduite à fixer d'après le texte lu en session.
  > **Carte interne — ne pas restituer sans texte reçu** : **Risque critique** : données sensibles ou personnes vulnérables + chaîne
  > non tracée hors UE → citation obligatoire, abstention si doute persistant.
- **Niveau de risque moyen** — question à poser : qualification d'un prestataire classique, clause à compléter avant notification ?
  > **Carte interne — ne pas restituer sans texte reçu** : **Risque moyen** : qualification d'un prestataire classique, clause à
  > compléter avant notification.
- **Confiance** : « à vérifier » sur toute version de CCT, adéquation ou
  doctrine cloud non confirmée en session ; « jurisprudentiel » sur Schrems II.

## 12. Checklist de branche

1. Qualification de chaque acteur : sur quelle base (texte lu en session) ?
   > **Carte interne — ne pas restituer sans texte reçu** : Chaque acteur qualifié d'après les **faits**, pas l'intitulé du contrat ?
2. Responsable de traitement nommé (commune / EPCI / CCAS / État) ?
3. STOP RÉGIME appliqué si finalité pénale possible (`SKILL.md` §5.2.b) ?
4. Checklist art. 28 passée intégralement, manquants listés ?
5. **Transfert** : périmètre de l'analyse, outil et mesures, versions datées ou « à vérifier » ?
   > **Carte interne — ne pas restituer sans texte reçu** : **Transfert** analysé (stockage ET accès) ; outil et mesures
   > supplémentaires identifiés, versions datées ou « à vérifier » ?
6. Chaîne de sous-traitance tracée ou signalée comme non tracée ?
7. Commande publique : stade identifié, clauses RGPD proposées pour le
   DCE ; analyse des offres, avenant et passation → **BASCULE vers `dcp-fpt`**,
   incidence financière → **BASCULE vers `dirfi-fpt`** (annoncées ; disponibilité à indiquer, absence
   signalée) ?
8. Conventions inter-entités (CCAS, EPCI) vérifiées ?
9. Sécurité de fond renvoyée à `securite-traitements.md`, sans duplication ?
10. Forme de la conclusion de l'avis (garde-fou §5.2.a) ?
    > **Carte interne — ne pas restituer sans texte reçu** : Avis conclu par une **recommandation** au responsable de traitement,
    > jamais par une autorisation (garde-fou §5.2.a) ?
