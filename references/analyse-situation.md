# Couche 1 — Decision Engine (routeur DPO CT)

> Point d'entrée obligatoire pour toute situation composée. Ce fichier
> qualifie la situation, identifie le régime et le responsable de traitement,
> puis oriente vers la branche (couche 2) et le livrable (couche 3). Il ne
> contient pas le fond des branches : il pointe vers elles.
>
> **Ce fichier est le routeur (couche 1)** : il ne suit pas le gabarit des
> branches (`references/_gabarit-branche.md`). Les frontières avec les autres
> skills se lisent au `SKILL.md` §5.4.
>
> **Références de ce fichier** : repères de travail internes. En sortie, la
> règle de sortie du `SKILL.md` §5.3 s'applique : une règle, un délai ou un
> identifiant dont le texte primaire n'a pas été reçu dans la session devient
> un point à vérifier.

---

## 1. Séquence de raisonnement imposée

Dérouler dans cet ordre, sans sauter d'étape :

1. **Y a-t-il des données personnelles ?** Toute information se rapportant à
   une personne physique identifiée ou identifiable (art. 4.1 RGPD — à
   confirmer). Pseudonymisé = personnel. Vraiment anonymisé = hors champ,
   mais l'anonymisation se démontre (doctrine CNIL/CEPD à vérifier).
   → Si non : le skill se désactive sur ce point ; le signaler.
   > Sortie sans texte reçu : « Point à vérifier — notion de donnée
   > personnelle, pseudonymisation et anonymisation — RGPD, art. 4.1 ;
   > doctrine CNIL/CEPD (version datée) ».
2. **Quel traitement, quelle finalité ?** Décrire l'opération (collecte,
   enregistrement, diffusion, croisement...) et sa ou ses finalités
   déterminées, explicites, légitimes. Une finalité floue est le premier
   signal de non-conformité.
3. **Quel régime ?** — garde-fou §5.2.b du `SKILL.md` :
   - finalité de prévention et de détection des infractions pénales,
     d'enquêtes et de poursuites en la matière ou d'exécution de sanctions
     pénales, **y compris la protection contre les menaces pour la sécurité
     publique et la prévention de telles menaces**, **et** traitement mis en
     œuvre par une **autorité compétente** (autorité publique compétente ou
     organisme à qui l'exercice de l'autorité publique a été confié à ces
     fins) → **régime Police-Justice** (titre III loi 78-17, art. 87 — lu le
     10/12/2026 par l'auteur du skill ; à relire en session). Les deux
     conditions sont **cumulatives** ;
   - à défaut → **RGPD**, complété par les dispositions nationales de la
     loi 78-17 (titre à confirmer en version consolidée) ;
   - dispositif mixte (ex. vidéoprotection tranquillité publique +
     vidéoverbalisation) → **découper par finalité** et traiter chaque volet
     sous son régime. Vidéoprotection : le régime retenu commande aussi
     l'exercice des droits (CSI, art. R. 253-6 — à confirmer en version
     consolidée → `droits-personnes.md` §5.10).
   Afficher le régime retenu en tête d'analyse dès que la frontière est
   proche. En cas de doute : matrice §2.2 → vérification.
   > Sortie sans texte reçu : « Point à vérifier — critère de rattachement au
   > titre III — loi 78-17, art. 87 » ; « Point à vérifier — exercice des
   > droits en vidéoprotection selon le régime — CSI, art. R. 253-6 ». En
   > sortie, le régime s'affiche par la **seule question de finalité** :
   > aucun autre critère (autorité, cumul) n'est mentionné sans texte reçu,
   > même pour conclure par la négative.
4. **Qui est responsable de traitement ?** Commune, EPCI, CCAS (personne
   morale distincte), syndicat mixte, État (état civil, élections : le maire
   agit au nom de l'État — rôles à vérifier au cas par cas), responsabilité
   conjointe (art. 26 — à confirmer). Puis : **qui est sous-traitant ?**
   (éditeur, hébergeur, prestataire — art. 28). Captation par un agent
   (enregistrement, objet connecté) : distinguer l'exception domestique et
   qui décide des finalités et moyens, opération par opération →
   `secteur-collectivites.md` §5.7.
   > Sortie sans texte reçu : « Point à vérifier — statut du CCAS, rôle de
   > l'État, responsabilité conjointe, qualification du sous-traitant,
   > exception domestique pour une captation par un agent — CASF ; RGPD, art.
   > 26, art. 28 et art. 2.2.c ».
5. **Quelle base légale ?** Pour une collectivité, dans l'ordre de
   probabilité : obligation légale, mission d'intérêt public ; par exception
   contrat, intérêt légitime (indisponible pour les missions de service
   public — à confirmer), consentement (réflexe anti-consentement du socle
   §4). Données sensibles → exception art. 9 en plus. Régime Police-Justice
   → logique propre (nécessité, texte).
   > Sortie sans texte reçu : « Point à vérifier — bases légales ouvertes à
   > une collectivité, disponibilité de l'intérêt légitime pour les missions
   > de service public, exception de l'art. 9 — RGPD, art. 6 et art. 9 ».
6. **Quelles obligations déclenchées ?**
   - **registre** des activités de traitement → `gouvernance-registre.md` ;
   - **information** des personnes → `droits-personnes.md` ;
   - **AIPD** si risque élevé probable (listes CNIL, critères CEPD) →
     `aipd.md` ;
   - **encadrement de la sous-traitance** / transferts → 
     `sous-traitance-transferts.md` ;
   - **sécurité** proportionnée (art. 32) → `securite-traitements.md` ;
   - formalités sectorielles éventuelles (autorisation CSI, NIR, santé...)
     → branche sectorielle + skill compétent (frontières : `SKILL.md`
     §5.4 ; annoncer la BASCULE vers le skill nommé).
   > Sortie sans texte reçu : « Point à vérifier — obligations déclenchées par
   > un traitement (registre, information, AIPD, sécurité, formalités
   > sectorielles) — RGPD, art. 30, 13-14, 32 et 35 ; listes CNIL ».
7. **Quel niveau de risque ?** (échelle §5.1) — données sensibles ou
   d'infraction, personnes vulnérables, grande échelle, surveillance,
   croisement de fichiers, décision automatisée → risque élevé ou critique.
8. **Quelle orientation ?** Branche(s) de couche 2 à lire + livrable de
   couche 3 à proposer.

---

## 2. Arbre de qualification du régime (frontières fréquentes)

| Dispositif | Régime probable | Vigilance |
|---|---|---|
| Vidéoprotection voie publique (tranquillité) | RGPD + CSI probable, **sans présumer** | Rattachement possible au titre III : analyser selon §1, étape 3 (sortie : point à vérifier — critère de rattachement au titre III — loi 78-17, art. 87) ; autorisation préfectorale → `dpm-fpt` ; droits : CSI R. 253-6 (à confirmer) |
| Vidéoverbalisation | Police-Justice | Découpage par finalité si dispositif mixte |
| Main courante / rapports PM | Police-Justice | Contenu opérationnel → `dpm-fpt` |
| Caméras-piétons PM | Police-Justice (texte propre CSI — à vérifier) | Croiser `dpm-fpt` |
| Contrôle d'accès bâtiments | RGPD | Badgeage agents → volet RH |
| Stationnement payant (FPS) | RGPD (post-dépénalisation ; CGCT, art. L. 2333-87, lu le 10/12/2026 par l'auteur du skill — à relire en session) | Ne pas présumer Police-Justice |
| Fichiers scolaires / périscolaires | RGPD | Mineurs → risque relevé |
| Action sociale (CCAS) | RGPD | RT = CCAS, pas la commune ; données sensibles |

Tableau indicatif : **toujours vérifier** la qualification en cas d'enjeu
(matrice §2.2).
> Sortie sans texte reçu : « Point à vérifier — qualification de régime de
> chaque dispositif du tableau (vidéoprotection, vidéoverbalisation, main
> courante, caméras-piétons, stationnement payant, action sociale) — loi
> 78-17, art. 87 ; CSI, art. R. 253-6 ; CGCT, art. L. 2333-87 ; CASF ».

---

## 3. Variables à lever avant de trancher

- Régime applicable (§1, étape 3) et responsable de traitement (§1,
  étape 4).
- Catégories de données (ordinaires / sensibles art. 9 / infractions art. 10
  / NIR) et de personnes (agents, administrés, mineurs, vulnérables).
- Échelle du traitement et durée envisagée.
- Existence d'un sous-traitant, localisation de l'hébergement.
- Traitement nouveau ou modification d'un existant (impact registre + AIPD).
- Texte sectoriel imposant ou encadrant le traitement.

Variable manquante qui fait basculer la réponse → la **demander** ou répondre
en **conditionnel borné**.

---

## 4. Sorties types du routeur

- **Question simple, une branche** → lire la branche, répondre, proposer le
  livrable pertinent.
- **Projet nouveau** (téléservice, logiciel, dispositif) → dérouler §1 en
  entier ; livrable naturel : **avis DPO** (`assets/avis-dpo-modele.md`),
  nourri des branches registre + AIPD + sous-traitance + sécurité.
- **Incident** (« on a perdu / envoyé / exposé des données ») → réflexe
  immédiat `violations.md` : l'horloge du délai de notification court depuis la
  **connaissance** de la violation (« dans les meilleurs délais et, si
  possible, 72 heures au plus tard » — art. 33.1 RGPD, lu sur cnil.fr le
  10/12/2026 par l'auteur du skill ; à relire en session). Le plafond de 72 h
  n'est pas une cible. Traiter l'urgence avant la pédagogie.
  > Sortie sans texte reçu : « Point à vérifier — point de départ et durée du
  > délai de notification d'une violation à la CNIL — RGPD, art. 33.1 ;
  > `violations.md` ».
- **Demande d'un administré** (accès, effacement...) → `droits-personnes.md` ;
  réponse « dans les meilleurs délais et au plus tard dans un mois » (art.
  12.3 RGPD, lu sur cnil.fr le 10/12/2026 par l'auteur du skill ; à relire en
  session) à compter de la réception par la collectivité, pas par le DPO.
  > Sortie sans texte reçu : « Point à vérifier — délai de réponse à une
  > demande d'exercice de droits et son point de départ — RGPD, art. 12.3 ;
  > `droits-personnes.md` ».
- **Contrôle ou courrier CNIL** → `relations-cnil.md` ; risque élevé par
  défaut.

---

## 5. Checklist du routeur

1. Données personnelles confirmées (ou hors champ signalé) ?
2. Finalité(s) explicitée(s) ?
3. Régime identifié — STOP RÉGIME affiché si frontière proche ?
4. Responsable de traitement et sous-traitants nommés ?
5. Base légale pressentie sans consentement par défaut ?
6. Obligations déclenchées listées ?
7. Risque coté et branches + livrable annoncés ?
