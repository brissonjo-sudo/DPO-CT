# Branche — Droits des personnes

---

## 1. Périmètre / Exclusions

**Couvre** : l'information des personnes (art. 13 et 14 RGPD), les droits
d'accès, de rectification, d'effacement, de limitation, d'opposition et de
portabilité, la notification aux destinataires (art. 19), les directives
post-mortem (loi 78-17, art. 84 et 85), le droit de ne pas faire l'objet
d'une décision fondée exclusivement sur un traitement automatisé (art. 22)
et l'instruction des demandes d'exercice de droits reçues par la
collectivité. Les articles RGPD sont cités d'après le texte lu sur cnil.fr
le 2026-12-10 : à relire en session avant usage.

**Exclut** :
- la plainte d'une personne auprès de la CNIL et ses suites →
  `references/relations-cnil.md` ;
- la rédaction des clauses d'information dans les contrats de
  sous-traitance → `references/sous-traitance-transferts.md`.

---

## 2. Questions couvertes

- « Un administré demande la copie de son dossier : que lui remettre ? »
- « Peut-on refuser un effacement ? Une opposition ? »
- « Quelle mention d'information sur ce formulaire / téléservice ? »
- « Un avocat / un parent / un héritier demande pour un tiers : valide ? »
- « Quel délai pour répondre ? Peut-on le prolonger ? »
- « Faut-il exiger une pièce d'identité ? »
- « CADA ou RGPD : quel régime pour cette demande de documents ? »

---

## 3. Arbre de traitement

```
1. QUALIFIER LA DEMANDE — quel(s) droit(s) invoqué(s) ? Demande RGPD,
   demande CADA/CRPA, ou les deux (§5.8) ?
2. DATER LA RÉCEPTION — notion de réception de la demande et point de
   départ du délai : RGPD, art. 12.3.
   (Sortie sans texte reçu : « Point à vérifier — notion de réception de la
   demande et point de départ du délai — RGPD, art. 12.3 ».)
3. IDENTIFIER — régime applicable (RGPD / Police-Justice), responsable
   de traitement concerné, traitements visés.
4. VÉRIFIER L'IDENTITÉ — de façon proportionnée (§5.6) ; tiers → §5.7.
5. INSTRUIRE — conditions et limites du droit invoqué en contexte
   public (§5.2 à §5.5).
6. DÉCIDER — issue de la demande et motivation d'un refus : RGPD,
   art. 12.4 ; décideur : garde-fou §5.2.a du `SKILL.md`.
7. RÉPONDRE — délai (§5.3) et données de tiers (§5.8) →
   assets/reponse-droits-modele.md. Revue humaine avant envoi (`SKILL.md`
   §8). Notification aux destinataires : RGPD, art. 19 (§5.2).
8. TRACER — registre des demandes, RETEX si lacune d'information.
```
> Sortie sans texte reçu : « Point à vérifier — délai d'un mois à compter de la réception de la demande — RGPD, art. 12.3 ».
> **Carte interne — ne pas restituer sans texte reçu** (arbre §3, lignes 2, 6 et 7) :
> 2. DATER LA RÉCEPTION — le délai d'un mois court dès réception de la
>    demande par la collectivité, quel que soit le service destinataire.
> 6. DÉCIDER — faire droit, partiellement, ou refuser (motivé + voies de
>    recours). Décision du responsable de traitement ; le DPO instruit
>    et recommande.
> 7. RÉPONDRE — dans le délai, sans divulguer de données de tiers.
>    Rectification, effacement ou limitation : notifier les
>    destinataires (§5.2).

---

## 4. Variables à lever

- **Droit(s) invoqué(s)** — la personne ne cite pas toujours le bon :
  requalifier d'après ce qu'elle veut obtenir.
- **Régime** : RGPD ou Police-Justice (fichier PM, vidéoverbalisation) ?
  Modalités d'exercice des droits en titre III : §5.9. Vidéoprotection :
  §5.10. Revérifier en session (STOP RÉGIME).
  > Sortie sans texte reçu : « Point à vérifier — titre III : exercice direct de l'accès et voie indirecte — loi 78-17, art. 105 à 109 ; STOP RÉGIME (`SKILL.md` §5.2.b) ».
  > **Carte interne — ne pas restituer sans texte reçu** : Sous le titre III de la loi 78-17, l'accès s'exerce **directement** auprès
  > du responsable ; la voie **indirecte** (via la CNIL) n'est ouverte qu'en
  > cas de restriction (§5.9).
- **Responsable de traitement** : commune, CCAS, EPCI, État (état civil,
  élections) ? La réponse en dépend.
- **Date de réception** par la collectivité (tout canal, tout service).
- **Demandeur** : personne concernée, parent d'un mineur, mandataire,
  héritier ?
- **Traitement visé** : base légale, statut d'archive publique.
  > Sortie sans texte reçu : « Point à vérifier — incidence de la base légale et du statut d'archive publique sur l'opposition, la portabilité et l'effacement — RGPD, art. 17, 20 et 21 ; code du patrimoine, à identifier en session ».
  > **Carte interne — ne pas restituer sans texte reçu** : base légale (conditionne opposition et
  > portabilité), statut d'archive publique (conditionne l'effacement).
- Demande **manifestement infondée ou excessive** (répétitive) ?
  > Sortie sans texte reçu : « Point à vérifier — titre III : exercice direct de l'accès, voie indirecte, demande infondée ou abusive — loi 78-17, art. 105 à 109 ; STOP RÉGIME (`SKILL.md` §5.2.b) ».
  > **Carte interne — ne pas restituer sans texte reçu** : En titre III, « manifestement infondée ou abusive » (art. 109 loi 78-17).

---

## 5. Règles métier

### 5.1 Information à deux niveaux (art. 12 à 14 RGPD)
**Moment et modalités de l'information des personnes** — RGPD, art. 12 à 14.
> Sortie sans texte reçu : « Point à vérifier — moment et modalités de l'information des personnes (collecte directe et indirecte) — RGPD, art. 12 à 14 (art. 13 et art. 14.3) ».
> **Carte interne — ne pas restituer sans texte reçu** : Informer **au moment de la collecte** (art. 13) ou, si collecte indirecte,
> dans un délai raisonnable, un mois au plus après l'obtention des données
> (art. 14.3) (textes lus sur cnil.fr le 2026-12-10 — à relire en session
> avant usage). Pratiquer l'information **à deux niveaux** : mention courte
> sur le support de collecte (finalité, responsable, droits, renvoi) + notice
> complète accessible (site, affichage, document remis).

**Contenu obligatoire des mentions d'information** — RGPD, art. 13.1, 13.2, 14.1 et 14.2 ; art. 6.1 al. 2.
> Sortie sans texte reçu : « Point à vérifier — contenu obligatoire des mentions d'information — RGPD, art. 13.1, 13.2, 14.1 et 14.2 ; art. 6.1 al. 2 ».
> **Carte interne — ne pas restituer sans texte reçu** : Contenus à ne pas omettre (art. 13.1, 13.2, 14.1, 14.2) : identité et
> coordonnées du responsable et du DPO, finalités et base légale, catégories
> de données (collecte indirecte), source des données dont, le cas échéant,
> les sources accessibles au public (collecte indirecte), destinataires,
> transferts et moyens d'en obtenir copie des garanties, durée ou critères de
> durée, droits, droit de retirer le consentement si la base est le
> consentement, droit de réclamation auprès de la CNIL, décision automatisée
> et profilage. La mention d'intérêts légitimes est sans objet pour les
> missions des autorités publiques (art. 6.1 al. 2 : le point f) ne s'applique
> pas à elles).

**Information sur chaque droit** — RGPD, art. 13.2 b), art. 20.3 et art. 21.1.
> Sortie sans texte reçu : « Point à vérifier — obligation d'informer sur chaque droit, et exclusions de portabilité et d'opposition — RGPD, art. 13.2 b), art. 20.3 et art. 21.1 ».
> **Carte interne — ne pas restituer sans texte reçu** : **Ne pas taire un droit** : l'art. 13.2 b) vise l'existence des droits
> d'accès, de rectification, d'effacement, de limitation, d'opposition et de
> portabilité, sans filtre « applicable ». Lister chaque droit ou dire
> expressément qu'il est exclu (portabilité : art. 20.3 ; opposition limitée
> à l'art. 6.1 e) ou f) : art. 21.1).

**Mentions nationales d'information** — loi 78-17, art. 48 (LEGIARTI000043887431) et art. 85.
> Sortie sans texte reçu : « Point à vérifier — mentions nationales d'information (directives post-mortem, mineur de moins de 15 ans, exceptions) — loi 78-17, art. 48 (LEGIARTI000043887431) et art. 85 ».
> **Carte interne — ne pas restituer sans texte reçu** : Mentions nationales (loi 78-17, art. 48, LEGIARTI000043887431, relevé le
> 2026-12-10 — à relire en session avant usage) : droit de définir des
> directives post-mortem (art. 85) ; information du mineur de moins de 15 ans
> en langage clair et facilement accessible. Exceptions pour les traitements
> de l'État intéressant la sécurité publique (collecte indirecte) et les
> administrations de contrôle ou de recouvrement, si l'acte instaurant le
> traitement le prévoit.

Générateur → `assets/mention-information-modele.md`.

### 5.2 Chaque droit avec ses limites en contexte public
- **Accès** — RGPD, art. 15 ; CE, 20/10/2026, n° 511156 ; loi 78-17,
  art. 49 al. 1. Articulation avec l'accès aux documents administratifs
  (§5.8).
  > Sortie sans texte reçu : « Point à vérifier — contenu et limites du droit d'accès, y compris données inexistantes ou détruites — RGPD, art. 15 ; CE, 20/10/2026, n° 511156 ; loi 78-17, art. 49 al. 1 ».
  > **Carte interne — ne pas restituer sans texte reçu** : **Accès** : confirmation du traitement + copie des données + informations
  > associées. Ne pas confondre avec la communication de documents (§5.8).
  > Informations associées (art. 15.1 a) à h), 15.2, 15.3) : finalités,
  > catégories de données, destinataires, durée ou critères, existence des
  > droits, droit de réclamation, source, décision automatisée et profilage,
  > garanties en cas de transfert, copie. L'art. 15 n'implique ni l'accès à
  > des données inexistantes ou non conservées, ni leur reconstitution (CE,
  > 20/10/2026, n° 511156, CETATEXT000055005485, relevé le 2026-12-10 — à
  > relire en session avant usage ; inédit au recueil Lebon — décision
  > d'espèce portant sur un employeur privé (géolocalisation), non sur une
  > collectivité ; elle ne traite pas d'une destruction postérieure à la
  > demande). En cas de risque de dissimulation ou de disparition des
  > données, le juge peut ordonner toute mesure pour l'éviter, y compris en
  > référé (loi 78-17, art. 49 al. 1, LEGIARTI000043887429, relevé le
  > 2026-12-10) : geler les données visées dès réception d'une demande
  > d'accès.
- **Rectification** — RGPD, droit de rectification (article à identifier en
  session).
  > Sortie sans texte reçu : « Point à vérifier — contenu du droit de rectification et actes authentiques — RGPD, droit de rectification (article à identifier en session) ».
  > **Carte interne — ne pas restituer sans texte reçu** : **Rectification** : données inexactes ou incomplètes. Attention aux actes
  > authentiques (état civil) : procédures sectorielles propres — vérifier.
- **Effacement** — code du patrimoine, art. R. 212-14 et L. 212-2 ; loi
  78-17, art. 78 ; RGPD, art. 17. Renvoi
  `references/socle-sources-verification.md` §4.
  > Sortie sans texte reçu : « Point à vérifier — effacement, archives publiques et visa préalable à toute élimination — code du patrimoine, art. R. 212-14 et L. 212-2 ; loi 78-17, art. 78 ; RGPD, art. 17 ».
  > **Carte interne — ne pas restituer sans texte reçu** : **Effacement** : cède devant l'**obligation légale** et l'**archivage
  > public**. Tout document de la collectivité est une archive publique :
  > aucune élimination sans le visa de la personne chargée du contrôle
  > scientifique et technique de l'État sur les archives (code du patrimoine,
  > art. R. 212-14, LEGIARTI000042982389 : « Toute élimination est interdite
  > sans ce visa » ; liste fixée par accord avec l'administration des
  > archives, art. L. 212-2, LEGIARTI000019202835 — relevés le 2026-12-10, à
  > relire en session avant usage). Identifier localement qui exerce ce
  > contrôle (en pratique les archives départementales — à vérifier).
  > Pour les traitements à des fins archivistiques dans l'intérêt public, les
  > droits des art. 15, 16 et 18 à 21 RGPD ne s'appliquent pas dans la mesure
  > où ils rendent impossible ou entravent sérieusement ces finalités (loi
  > 78-17, art. 78, LEGIARTI000037813966, relevé le 2026-12-10). Renvoi
  > `references/socle-sources-verification.md` §4.
- **Limitation** — RGPD, art. 18.
  > Sortie sans texte reçu : « Point à vérifier — contenu du droit à la limitation — RGPD, art. 18 ».
  > **Carte interne — ne pas restituer sans texte reçu** : **Limitation** : gel temporaire, notamment pendant la vérification d'une
  > contestation d'exactitude.
- **Notification aux destinataires** — RGPD, art. 19.
  > Sortie sans texte reçu : « Point à vérifier — notification aux destinataires après rectification, effacement ou limitation — RGPD, art. 19 ».
  > **Carte interne — ne pas restituer sans texte reçu** : **Notification aux destinataires** (art. 19) : en cas de rectification,
  > d'effacement **ou de limitation**, notifier chaque destinataire auquel les
  > données ont été communiquées, sauf impossibilité ou efforts
  > disproportionnés ; informer la personne de ces destinataires si elle le
  > demande (texte lu sur cnil.fr le 2026-12-10 — à relire en session avant
  > usage).
- **Opposition** — RGPD, art. 21.1 et art. 23 ; loi 78-17, art. 56.
  > Sortie sans texte reçu : « Point à vérifier — conditions et exclusions du droit d'opposition — RGPD, art. 21.1 et art. 23 ; loi 78-17, art. 56 ».
  > **Carte interne — ne pas restituer sans texte reçu** : **Opposition** : suppose des « raisons tenant à la situation
  > particulière » (art. 21.1, limité aux traitements fondés sur l'art. 6.1 e)
  > ou f)) et **ne s'applique pas aux traitements obligatoires** (obligation
  > légale), ni lorsqu'une disposition expresse de l'acte instaurant le
  > traitement l'écarte dans les conditions de l'art. 23 RGPD (loi 78-17,
  > art. 56, LEGIARTI000037823103, relevé le 2026-12-10 — à relire en session
  > avant usage). Pour les traitements en mission d'intérêt public, elle
  > s'examine — elle ne s'accorde pas d'office.
- **Portabilité** — RGPD, art. 20.1 et art. 20.3.
  > Sortie sans texte reçu : « Point à vérifier — champ du droit à la portabilité et exclusion pour les missions d'intérêt public — RGPD, art. 20.1 et art. 20.3 ».
  > **Carte interne — ne pas restituer sans texte reçu** : **Portabilité** : vise les bases **consentement** et **contrat**, avec
  > traitement automatisé (art. 20.1 a) et b)). **Exclue** pour le traitement
  > nécessaire à l'exécution d'une mission d'intérêt public ou relevant de
  > l'exercice de l'autorité publique dont est investi le responsable
  > (art. 20.3, texte lu sur cnil.fr le 2026-12-10 — à relire en session
  > avant usage) : exclusion centrale pour une collectivité, où la base
  > dominante est la mission d'intérêt public. Ne pas la promettre par
  > défaut ; la variante portabilité du gabarit de réponse sera le plus
  > souvent sans objet.
- **Directives post-mortem et droits des héritiers** — loi 78-17, art. 84 et
  art. 85 (LEGIARTI000037813984 et LEGIARTI000039280582).
  > Sortie sans texte reçu : « Point à vérifier — droits des héritiers et directives post-mortem — loi 78-17, art. 84 et art. 85 (LEGIARTI000037813984 et LEGIARTI000039280582) ».
  > **Carte interne — ne pas restituer sans texte reçu** : **Directives post-mortem** et droits des héritiers : les droits
  > s'éteignent au décès (loi 78-17, art. 84). Ils peuvent être exercés selon
  > les directives générales ou particulières du défunt (art. 85 I) ; à
  > défaut, les héritiers ne les exercent que dans la mesure nécessaire à
  > l'organisation et au règlement de la succession, ou à la prise en compte
  > du décès (art. 85 II) ; le respect des directives est sans préjudice du
  > régime des archives publiques (LEGIARTI000037813984 et
  > LEGIARTI000039280582, relevés le 2026-12-10 — à relire en session avant
  > usage).
- **Décision individuelle automatisée** — RGPD, art. 22 ; jurisprudence, non
  lue.
  > Sortie sans texte reçu : « Point à vérifier — droit de ne pas faire l'objet d'une décision automatisée, exceptions et garanties — RGPD, art. 22 ; jurisprudence, non lue ».
  > **Carte interne — ne pas restituer sans texte reçu** : **Décision individuelle automatisée** (art. 22 RGPD) : la personne a le
  > **droit** de ne pas faire l'objet d'une décision fondée exclusivement sur
  > un traitement automatisé produisant des effets juridiques ou l'affectant
  > de manière significative. Exceptions (art. 22.2) : contrat, droit de
  > l'Union ou de l'État membre avec mesures appropriées, consentement
  > explicite. Garanties (art. 22.3) : intervention humaine, expression du
  > point de vue, contestation ; limites pour les données sensibles
  > (art. 22.4) (texte lu sur cnil.fr le 2026-12-10 — à relire en session
  > avant usage). La qualification d'« interdiction de principe » relève de la
  > jurisprudence, non lue : ne pas l'affirmer sans la citer.

### 5.3 Délais
**Délai de réponse, prolongation et point de départ** — RGPD, art. 12.3 ; CE,
31/12/2025, n° 497866.
> Sortie sans texte reçu : « Point à vérifier — délai de réponse à une demande d'exercice de droits, prolongation et point de départ — RGPD, art. 12.3 ; CE, 31/12/2025, n° 497866 ».
> **Carte interne — ne pas restituer sans texte reçu** : Art. 12.3 RGPD (texte lu sur cnil.fr le 2026-12-10 — à relire en session
> avant usage) : réponse « dans les meilleurs délais et en tout état de cause
> dans un délai d'un mois à compter de la réception de la demande », délai
> **prolongeable de deux mois** compte tenu de la complexité et du nombre de
> demandes ; la personne est informée de la prolongation et des motifs du
> report **dans le premier mois**. Le délai court même si la demande arrive
> au mauvais service : organiser le circuit interne de remontée au DPO.
> Rappel à l'ordre d'une commune par la CNIL sur ce fondement : CE,
> 31/12/2025, n° 497866 (CETATEXT000053277545, relevé le 2026-12-10 — à
> relire en session avant usage).

### 5.4 Gratuité
**Gratuité de la réponse et demandes manifestement infondées ou excessives** —
RGPD, art. 12.5 ; loi 78-17, art. 109 (LEGIARTI000037817694).
> Sortie sans texte reçu : « Point à vérifier — gratuité de la réponse et demandes manifestement infondées ou excessives — RGPD, art. 12.5 ; loi 78-17, art. 109 (LEGIARTI000037817694) ».
> **Carte interne — ne pas restituer sans texte reçu** : Réponse **gratuite** (art. 12.5 RGPD, texte lu sur cnil.fr le 2026-12-10 —
> à relire en session avant usage). Facturation de frais raisonnables ou
> refus possibles uniquement pour les demandes **manifestement infondées ou
> excessives** (notamment répétitives) ; il incombe au responsable de
> démontrer ce caractère : charge de la démonstration côté collectivité, à
> documenter. En titre III : « manifestement infondée ou **abusive** » (loi
> 78-17, art. 109, LEGIARTI000037817694, relevé le 2026-12-10).

### 5.5 Refus
**Motivation et voies de recours d'un refus ; délai de notification du
refus** — RGPD, art. 12.4.
> Sortie sans texte reçu : « Point à vérifier — motivation et voies de recours d'un refus, et délai de notification du refus — RGPD, art. 12.4 ».
> **Carte interne — ne pas restituer sans texte reçu** : Tout refus (total ou partiel) est **motivé** et mentionne les **voies de
> recours** : réclamation auprès de la CNIL et recours juridictionnel. Il est
> notifié sans tarder et au plus tard dans le délai d'un mois à compter de la
> réception de la demande (art. 12.4 RGPD, texte lu sur cnil.fr le
> 2026-12-10 — à relire en session avant usage). Le refus est une décision du
> **responsable de traitement**, sur avis du DPO.

### 5.6 Vérification d'identité proportionnée
**Effet d'une demande de justificatif d'identité sur le délai** — RGPD,
art. 12.6 ; lignes directrices du CEPD sur le droit d'accès (non lues).

**Pièce d'identité et proportionnalité** — doctrine CNIL (version à dater).
> Sortie sans texte reçu : « Point à vérifier — vérification d'identité, effet sur le délai, justificatif systématique — RGPD, art. 12.6 ; doctrine CNIL (version à dater) ; lignes directrices du CEPD sur le droit d'accès (non lues) ».
> **Carte interne — ne pas restituer sans texte reçu** : Art. 12.6 RGPD (texte lu sur cnil.fr le 2026-12-10 — à relire en session
> avant usage) : en cas de **doutes raisonnables** quant à l'identité, le
> responsable peut demander les informations supplémentaires nécessaires pour
> la confirmer. Le texte ne prévoit **aucune suspension du délai** de l'art. 12
> du fait de cette demande : ne pas présenter « la demande de justificatif
> suspend le délai » comme règle textuelle. L'effet sur le délai n'est pas
> établi (lignes directrices CEPD sur le droit d'accès non lues) : traiter le
> délai comme courant, demander le justificatif sans attendre, et signaler le
> point au responsable de traitement.
>
> Pas de pièce d'identité **systématique** — doctrine CNIL, **à dater lors de
> la citation**. Proportionner au doute raisonnable et à la sensibilité des
> données : un usager connu répondant depuis son compte de téléservice n'a
> pas à rejustifier son identité ; une demande portant sur un dossier social
> justifie plus de précaution. Si une pièce est demandée : la strictement
> nécessaire, non conservée au-delà du besoin.

### 5.7 Demande d'un tiers
- **Parent / représentant légal d'un mineur** : vérifier la qualité et
  l'autorité parentale ; attention aux situations familiales conflictuelles.
- **Avocat / mandataire** : condition de recevabilité de la demande d'un
  mandataire (mandat, à identifier en session).
- **Héritier** : régime des directives post-mortem (§5.2 ; loi 78-17, art. 84
  et 85) — revérifier en session avant toute réponse.
  > Sortie sans texte reçu : « Point à vérifier — demandes présentées par un parent, un mandataire ou un héritier — RGPD, art. 12 et 15 ; loi 78-17, art. 84 et 85 ; régime de l'autorité parentale et du mandat, à identifier en session ».
  > **Carte interne — ne pas restituer sans texte reçu** (ligne « Avocat / mandataire ») : exiger un mandat exprès de la personne.
  > **Carte interne — ne pas restituer sans texte reçu** (ligne « Héritier ») : pas de droit d'accès général aux données du défunt.

### 5.8 RGPD et CADA
**Articulation entre droit d'accès RGPD et accès aux documents
administratifs** — RGPD, art. 15 ; CRPA (accès aux documents administratifs),
à identifier en session.
> Sortie sans texte reçu : « Point à vérifier — articulation entre droit d'accès RGPD et accès aux documents administratifs — RGPD, art. 15 ; CRPA (accès aux documents administratifs), à identifier en session ».
> **Carte interne — ne pas restituer sans texte reçu** : Qualifier la demande d'après son objet, orienter vers
> le bon régime — ou traiter les deux si la demande les mêle. En régime CRPA,
> saisir le circuit PRADA/CADA de la collectivité. Occulter les données de tiers
> dans les documents communiqués. Ne pas confondre le **droit d'accès RGPD** (la personne accède à **ses**
> données) et l'**accès aux documents administratifs** (CADA/CRPA : accès à
> des **documents**, y compris par des tiers, avec occultations). Les deux
> régimes **coexistent** : qualifier la demande d'après son objet, orienter
> vers le bon régime — ou traiter les deux si la demande les mêle. En régime
> CRPA, saisir le circuit PRADA/CADA de la collectivité. Dans tous les cas,
> **occulter les données de tiers** dans les documents communiqués.

### 5.9 Droits en régime Police-Justice
**Droits en titre III : exercice direct, restrictions, voie indirecte via la
CNIL, recours** — loi 78-17, art. 104 à 108 (LEGIARTI000037817684 à
LEGIARTI000037817698).
> Sortie sans texte reçu : « Point à vérifier — droits en titre III : exercice direct, restrictions, voie indirecte via la CNIL, recours — loi 78-17, art. 104 à 108 (LEGIARTI000037817684 à LEGIARTI000037817698) ».
> **Carte interne — ne pas restituer sans texte reçu** : Pour les traitements relevant du titre III de la loi 78-17 (fichiers à
> finalité pénale), la personne exerce ses droits **directement** auprès du
> responsable de traitement : accès (art. 105), rectification, effacement,
> limitation (art. 106). Ces droits peuvent être **restreints** si l'acte
> instaurant le traitement le prévoit, par mesure nécessaire et
> proportionnée (art. 107 : enquêtes et procédures, prévention et détection
> des infractions, sécurité publique, sécurité nationale, droits d'autrui).
> Le refus ou la limitation d'accès est notifié et motivé, sauf si cette
> information compromet ces objectifs ; les motifs sont consignés et tenus à
> la disposition de la CNIL. La personne est alors informée qu'elle peut
> exercer ses droits **par l'intermédiaire de la CNIL** (art. 108) et, hors
> le cas où la restriction porte sur les seules informations du II de
> l'art. 104 (art. 107 IV, renvoyant au 1° du II), former un recours
> juridictionnel.

**Opposition et dossiers judiciaires en titre III** — loi 78-17, art. 110 et
art. 111.
> Sortie sans texte reçu : « Point à vérifier — opposition et dossiers judiciaires en titre III — loi 78-17, art. 110 et art. 111 ».
> **Carte interne — ne pas restituer sans texte reçu** : Opposition pour motifs légitimes possible en titre III, sauf obligation
> légale ou exclusion par l'acte instaurant le traitement (art. 110).
> Données figurant dans une décision ou un dossier judiciaire pénal : accès,
> rectification et effacement régis par le code de procédure pénale
> (art. 111).

Art. 104 à 111 relevés le 2026-12-10 (LEGIARTI000037817684 à
LEGIARTI000037817698, art. 104 à 111 dans l'ordre) : à relire en session
avant citation. Afficher le STOP RÉGIME dès qu'un fichier PM est visé.

### 5.10 Personnes filmées par un système de vidéoprotection
**Information du public par un système de vidéoprotection** — CSI,
art. **R. 253-6** (LEGIARTI000048476439).
> Sortie sans texte reçu : « Point à vérifier — information du public par un système de vidéoprotection — code de la sécurité intérieure, art. R. 253-6 (LEGIARTI000048476439) ».
> **Carte interne — ne pas restituer sans texte reçu** : Texte propre : CSI, art. **R. 253-6** (LEGIARTI000048476439, en vigueur
> depuis le 30/11/2023, version unique, relevé le 2026-12-10 — à relire en
> session avant usage). Information du public : affiches ou panonceaux avec
> pictogramme caméra, mentionnant au moins l'identité du responsable, les
> finalités et les droits ; le reste par tout autre moyen (R. 253-6 I).
Qualifier d'abord le régime
**finalité par finalité** (`analyse-situation.md` §2), puis :
- **titre II** (RGPD) : droits des personnes filmées et restriction de
  l'accès — RGPD, art. 15, 16, 17, 18 et 23 ; loi 78-17, art. 52
  (LEGIARTI000037823118) ;
  > Sortie sans texte reçu : « Point à vérifier — droits des personnes filmées en titre II et restriction de l'accès — RGPD, art. 15, 16, 17, 18 et 23 ; loi 78-17, art. 52 (LEGIARTI000037823118) ».
  > **Carte interne — ne pas restituer sans texte reçu** : **titre II** (RGPD) : accès, rectification, limitation exercés
  > **directement** auprès du responsable du système (art. 15, 16, 18 RGPD) ;
  > effacement le cas échéant (art. 17). Si l'accès est restreint (art. 23
  > RGPD : sécurité nationale, menaces pour la sécurité publique), si la
  > restriction est prévue par l'acte instaurant le traitement, la personne
  > l'exerce auprès de la CNIL (art. 52 loi 78-17, LEGIARTI000037823118) ;
- **titre III** (Police-Justice) : droits des personnes filmées et motifs de
  restriction — loi 78-17, art. 105 à 108 ; CSI, art. R. 253-6 III ;
  > Sortie sans texte reçu : « Point à vérifier — droits des personnes filmées en titre III et motifs de restriction — loi 78-17, art. 105 à 108 ; CSI, art. R. 253-6 III ».
  > **Carte interne — ne pas restituer sans texte reçu** : **titre III** (Police-Justice) : accès, rectification, effacement,
  > limitation exercés **directement** auprès du responsable (art. 105 et
  > 106) ; en cas de restriction (art. 107), exercice via la CNIL (art. 108).
  > Pour la vidéoprotection, R. 253-6 III ne retient que deux motifs de
  > restriction en titre III : éviter de gêner des enquêtes et procédures
  > administratives ou judiciaires, éviter de nuire à la prévention ou à la
  > détection d'infractions pénales, aux enquêtes ou aux poursuites ;
- **titre IV** : droits des personnes filmées — loi 78-17, art. 118 ;
  > Sortie sans texte reçu : « Point à vérifier — droits des personnes filmées en titre IV — loi 78-17, art. 118 ».
  > **Carte interne — ne pas restituer sans texte reçu** : **titre IV** : droits exercés auprès de la CNIL (art. 118) ;
- **visionnage** : visionnage des enregistrements et motifs de refus — RGPD,
  art. 15 ; loi 78-17, art. 105 ; CSI, art. R. 253-6 ;
  > Sortie sans texte reçu : « Point à vérifier — visionnage des enregistrements et motifs de refus — RGPD, art. 15 ; loi 78-17, art. 105 ; CSI, art. R. 253-6 ».
  > **Carte interne — ne pas restituer sans texte reçu** : **visionnage** : toute personne concernée peut demander au responsable à
  > visionner les enregistrements, sans préjudice de la copie (art. 15 RGPD)
  > ni de la communication (art. 105). Refus possible pour un motif tenant à
  > la sûreté de l'État, à la défense, à la sécurité publique, à des
  > procédures juridictionnelles engagées ou à leurs opérations
  > préliminaires, ou au droit des tiers ;
- **opposition** : traitements de vidéoprotection — RGPD, art. 21 ; loi 78-17,
  art. 110 et 117 ;
  > Sortie sans texte reçu : « Point à vérifier — opposition pour les traitements de vidéoprotection — RGPD, art. 21 ; loi 78-17, art. 110 et 117 ».
  > **Carte interne — ne pas restituer sans texte reçu** : **opposition** : exclue pour ces traitements (art. 21 RGPD, art. 110 et
  > 117 loi 78-17) ;
- **images déjà détruites** au terme de la durée de conservation : voir
  l'accès au §5.2.
  > Sortie sans texte reçu : « Point à vérifier — accès à des images déjà détruites — RGPD, art. 15 ; CE, 20/10/2026, n° 511156 ».
  > **Carte interne — ne pas restituer sans texte reçu** : (pas de reconstitution).

Autorisation et doctrine d'emploi du système → **BASCULE vers `dpm-fpt`**
(disponibilité à indiquer ; si absent : limite signalée, fond non traité).

---

## 6. Procédures et délais

| Étape | Acteur | Échéance | Point de contrôle |
|---|---|---|---|
| Réception + horodatage | Tout service → DPO | Immédiat | Circuit interne formalisé |
| Vérification d'identité / mandat | DPO | Effet sur le délai (art. 12.6) | Voir §5.6 |
| Instruction | DPO + service métier | Délai d'instruction (art. 12.3) | Limites du droit en contexte public |
| Prolongation éventuelle | Responsable de traitement | Conditions de la prolongation (art. 12.3) | Motivation (art. 12.3) |
| Réponse | Responsable de traitement | Délai de réponse (art. 12.3) | Données de tiers ; refus (art. 12.4) ; revue humaine avant envoi |
| Notification aux destinataires | DPO + service métier | Cas de notification (art. 19) | Exceptions (art. 19) |
| Traçage | DPO | Au fil de l'eau | Registre des demandes |

> **Carte interne — ne pas restituer sans texte reçu** (ligne « Vérification d'identité / mandat ») : échéance : sans retarder l'instruction ; le délai n'est pas textuellement suspendu ; point de contrôle : Proportionnée (§5.6).
> **Carte interne — ne pas restituer sans texte reçu** (ligne « Instruction ») : échéance : Dans le mois.
> **Carte interne — ne pas restituer sans texte reçu** (ligne « Prolongation éventuelle ») : échéance : Annoncée dans le 1er mois (art. 12.3) ; point de contrôle : Motivée.
> **Carte interne — ne pas restituer sans texte reçu** (ligne « Réponse ») : échéance : Dans les meilleurs délais, 1 mois au plus (+2 si complexité, art. 12.3) ; point de contrôle : Pas de données de tiers ; refus motivé + recours ; revue humaine avant envoi.
> **Carte interne — ne pas restituer sans texte reçu** (ligne « Notification aux destinataires ») : échéance : Après rectification, effacement ou limitation (art. 19) ; point de contrôle : Sauf impossibilité ou efforts disproportionnés.
> Sortie sans texte reçu : « Point à vérifier — échéances et conditions du tableau de procédure des droits — RGPD, art. 12.3, 12.4, 12.6 et art. 19 ».

---

## 7. Déclencheurs de vérification (socle-sources)

Vérifier la source officielle avant de conclure sur :
- le contenu obligatoire des mentions d'information (art. 13/14) ;
- les effets d'une demande de justificatif d'identité sur le délai
  (art. 12.6) ;
  > Sortie sans texte reçu : « Point à vérifier — effets d'une demande de justificatif d'identité sur le délai — RGPD, art. 12.6 ».
  > **Carte interne — ne pas restituer sans texte reçu** : (art. 12.6 : aucune suspension textuelle).
- les directives post-mortem et droits des héritiers (loi 78-17, art. 84
  et 85 — revérifier en session) ;
- l'exercice des droits en régime Police-Justice (titre III) ;
- les droits des personnes filmées (CSI, art. R. 253-6) ;
- la procédure d'élimination d'archives publiques (code du patrimoine) ;
- la doctrine CNIL sur la vérification d'identité (version datée) ;
- la frontière CADA/CRPA au cas d'espèce.

---

## 8. Pièges & confusions fréquentes

- **Pièce d'identité et proportionnalité** — doctrine CNIL (version à dater).
  > Sortie sans texte reçu : « Point à vérifier — vérification d'identité, effet sur le délai, justificatif systématique — RGPD, art. 12.6 ; doctrine CNIL (version à dater) ; lignes directrices du CEPD sur le droit d'accès (non lues) ».
  > **Carte interne — ne pas restituer sans texte reçu** : Exiger systématiquement une pièce d'identité : contraire à la proportionnalité (doctrine CNIL — à dater).
- **Réception de la demande et point de départ du délai** — RGPD, art. 12.3.
  > Sortie sans texte reçu : « Point à vérifier — notion de réception de la demande et point de départ du délai — RGPD, art. 12.3 ».
  > **Carte interne — ne pas restituer sans texte reçu** : Laisser courir le délai parce que « c'est le DPO qui gère » : le délai engage la collectivité dès réception, par n'importe quel
  > service.
- **Effet d'une demande de justificatif d'identité sur le délai** — RGPD, art. 12.6.
  > Sortie sans texte reçu : « Point à vérifier — effet d'une demande de justificatif d'identité sur le délai — RGPD, art. 12.6 ».
  > **Carte interne — ne pas restituer sans texte reçu** : Présenter la demande de justificatif d'identité comme suspensive du
  > délai : l'art. 12.6 ne le prévoit pas.
- **Effacement et archives publiques** — code du patrimoine, art. R. 212-14 et L. 212-2 ; RGPD, art. 17.
  > Sortie sans texte reçu : « Point à vérifier — effacement, archives publiques et visa préalable à toute élimination — code du patrimoine, art. R. 212-14 et L. 212-2 ; loi 78-17, art. 78 ; RGPD, art. 17 ».
  > **Carte interne — ne pas restituer sans texte reçu** : Effacer des archives publiques sans le visa du contrôle scientifique
  > et technique de l'État (en pratique les archives départementales — à
  > vérifier) : l'effacement RGPD ne prime pas le code du patrimoine.
- **Notification aux destinataires** — RGPD, art. 19.
  > Sortie sans texte reçu : « Point à vérifier — notification aux destinataires après rectification, effacement ou limitation — RGPD, art. 19 ».
  > **Carte interne — ne pas restituer sans texte reçu** : Oublier de notifier les destinataires après rectification, effacement
  > ou limitation (art. 19).
- **Articulation entre droit d'accès RGPD et accès aux documents administratifs** — RGPD, art. 15 ; CRPA (accès aux documents administratifs), à identifier en session.
  > Sortie sans texte reçu : « Point à vérifier — articulation entre droit d'accès RGPD et accès aux documents administratifs — RGPD, art. 15 ; CRPA (accès aux documents administratifs), à identifier en session ».
  > **Carte interne — ne pas restituer sans texte reçu** : Confondre CADA et RGPD — ou répondre sous un seul régime à une demande
  > qui relève des deux.
- **Données de tiers dans les documents communiqués** — RGPD, art. 15 ; CRPA, à identifier en session.
  > Sortie sans texte reçu : « Point à vérifier — données de tiers dans les documents communiqués — RGPD, art. 15 ; CRPA (accès aux documents administratifs), à identifier en session ».
  > **Carte interne — ne pas restituer sans texte reçu** : Divulguer des données de tiers dans les documents communiqués :
  > occulter avant remise.
- **Portabilité et opposition en mission d'intérêt public** — RGPD, art. 20.3 et art. 21.1.
  > Sortie sans texte reçu : « Point à vérifier — conditions et exclusions des droits d'opposition et de portabilité — RGPD, art. 20.1, art. 20.3, art. 21.1 et art. 23 ».
  > **Carte interne — ne pas restituer sans texte reçu** : Promettre la **portabilité** pour un traitement en mission d'intérêt
  > public, ou accorder l'**opposition** contre un traitement obligatoire : (art. 20.3 l'exclut).
- **Décision individuelle automatisée** — RGPD, art. 22.
  > Sortie sans texte reçu : « Point à vérifier — droit de ne pas faire l'objet d'une décision automatisée, exceptions et garanties — RGPD, art. 22 ; jurisprudence, non lue ».
  > **Carte interne — ne pas restituer sans texte reçu** : Présenter l'art. 22 comme une « interdiction de principe » sans source : le texte formule un droit.
- **Motivation et voies de recours d'un refus** — RGPD, art. 12.4.
  > Sortie sans texte reçu : « Point à vérifier — motivation et voies de recours d'un refus, et délai de notification du refus — RGPD, art. 12.4 ».
  > **Carte interne — ne pas restituer sans texte reçu** : Refuser sans **motivation ni voies de recours**.
- **Régime applicable à un fichier Police-Justice** — loi 78-17, art. 104 à 108 (LEGIARTI000037817684 à LEGIARTI000037817698).
  > Sortie sans texte reçu : « Point à vérifier — droits en titre III : exercice direct, restrictions, voie indirecte via la CNIL, recours — loi 78-17, art. 104 à 108 (LEGIARTI000037817684 à LEGIARTI000037817698) ».
  > **Carte interne — ne pas restituer sans texte reçu** : Répondre sur un fichier Police-Justice comme s'il relevait du RGPD.
- **Statut du CCAS** — code de l'action sociale et des familles.
  > Sortie sans texte reçu : « Point à vérifier — statut du CCAS et responsable de traitement concerné — code de l'action sociale et des familles ; `references/secteur-collectivites.md` ».
  > **Carte interne — ne pas restituer sans texte reçu** : Oublier le statut du CCAS : le CCAS répond pour ses propres traitements.

---

## 9. Données / références à vérifier

- Art. 12 à 22 RGPD : texte lu sur cnil.fr le 2026-12-10 (rectificatif
  JOUE du 23/05/2018 ; vigueur d'une modification ultérieure non
  constatable par cette source) — à relire en session avant usage.
- Loi 78-17 (post-mortem, titre III, modalités nationales) : articles
  relevés le 2026-12-10 (identifiants au fil des §) — revérifier en session
  avant citation.
- Décret 2019-536 (modalités d'exercice des droits ; LEGITEXT000038567662) :
  nouvelle version consolidée datée du 06/12/2026, contenu non lu — ne
  citer aucun article sans relecture de cette version.
- Code du patrimoine (élimination, visa) et CRPA (CADA) : à vérifier au
  cas d'espèce.
- Doctrine CNIL (vérification d'identité, droit d'accès, modèles de
  mentions) et lignes directrices CEPD (droit d'accès, transparence) :
  **dater la version citée**.

---

## 10. Livrables

- **Réponse à une demande d'exercice de droits** →
  `assets/reponse-droits-modele.md`. Éléments obligatoires : rappel de la
  demande et de sa date de réception, droit(s) instruit(s), réponse
  motivée, occultation des tiers, voies de recours en cas de refus (RGPD,
  art. 12.4), signataire de la réponse (garde-fou §5.2.a du `SKILL.md`).
  Sortie externe : revue humaine obligatoire avant envoi (`SKILL.md` §8).
  > Sortie sans texte reçu : « Point à vérifier — contenu obligatoire de la réponse à une demande d'exercice de droits — RGPD, art. 12.4 ; garde-fou §5.2.a du `SKILL.md` ».
  > **Carte interne — ne pas restituer sans texte reçu** : voies de recours (CNIL, juge) en cas de refus, signature du
  > responsable de traitement.
- **Mention d'information** (deux niveaux) →
  `assets/mention-information-modele.md`. Revue humaine avant publication.

---

## 11. Double échelle [risque / confiance]

- Mention d'information standard : niveau de risque, d'après le texte lu en
  session.
- Instruction d'un droit courant (accès, rectification) : niveau de risque,
  d'après le texte lu en session.
- Refus opposé à une personne, effacement d'archives, demande d'héritier :
  niveau de risque, d'après le texte lu en session.
- Fichier Police-Justice, dossier social, mineur en contexte familial
  conflictuel : niveau de risque, d'après le texte lu en session.
  > **Carte interne — ne pas restituer sans texte reçu** : (double échelle, lignes d'origine) :
  > - Mention d'information standard : risque faible — réponse directe, contenu
  >   obligatoire vérifié avant usage en acte.
  > - Instruction d'un droit courant (accès, rectification) : risque moyen —
  >   vérifier délais et limites avant réponse.
  > - Refus opposé à une personne, effacement d'archives, demande d'héritier :
  >   risque **élevé** — citation de source obligatoire, réserve « à
  >   confirmer » sinon.
  > - Fichier Police-Justice, dossier social, mineur en contexte familial
  >   conflictuel : risque **critique** — abstention si doute persistant,
  >   revérification en session de la loi 78-17.

---

## 12. Checklist de branche

1. Demande qualifiée (droit(s) réellement visé(s), RGPD / CADA / les deux) ?
2. Régime identifié — STOP RÉGIME affiché si fichier PM ou finalité pénale ?
3. Responsable de traitement correctement désigné (commune / CCAS / EPCI /
   État) ?
4. Date de réception tracée, délai calculé, prolongation motivée si besoin ?
5. Identité / mandat : vérification et proportionnalité lues en session (§5.6) ?
6. Limites du droit invoqué en contexte public lues en session (§5.2) ?
7. Données de tiers dans la réponse : traitement lu en session (§5.8) ?
8. Motivation et voies de recours d'un refus : texte lu en session
   (RGPD, art. 12.4) ?
9. Décision formellement portée par le responsable de traitement
   (garde-fou §5.2.a) ?
10. Références loi 78-17 revérifiées en session ; doctrine CNIL datée ?
    Effet d'une demande de justificatif sur le délai : art. 12.6 lu en
    session ? Notification aux destinataires : art. 19 lu en session ?
11. Livrable produit via le bon générateur (ou brouillon `[INCOMPLET]`),
    revue humaine rappelée avant envoi ?
12. Cas significatif → entrée `JOURNAL.md` proposée ?
  > **Carte interne — ne pas restituer sans texte reçu** : (checklist, lignes d'origine 5, 6, 7, 8 et 10) :
  > 5. Identité / mandat vérifiés de façon **proportionnée** ?
  > 6. Limites du droit en contexte public appliquées (opposition, portabilité,
  >    effacement vs archives) ?
  > 7. Aucune donnée de tiers divulguée dans la réponse ?
  > 8. Refus motivé + voies de recours mentionnées ?
  > 10. Références loi 78-17 revérifiées en session ; doctrine CNIL datée ?
  >     Demande de justificatif non présentée comme suspensive du délai ?
  >     Destinataires notifiés (art. 19) ?
