# Branche — Violations de données

> **Branche d'URGENCE.** Le délai de notification prime tout le reste, mais
> il ne court qu'à partir de la prise de connaissance par le responsable de
> traitement (T0, §5.2). Commencer par l'arbre de traitement (§3), qualifier
> ensuite. Dater chaque étape. Incident cyber en cours : BASCULE vers
> `dsi-fpt` avant tout volet technique (§3).

---

## 1. Périmètre / Exclusions

**Couvre** : la qualification d'une violation de données (atteinte à la
confidentialité, à l'intégrité ou à la disponibilité), le registre interne
des violations (art. 33.5 RGPD), la notification à la CNIL (art. 33 RGPD :
dans les meilleurs délais et, si possible, 72 heures au plus tard après la
connaissance), la communication aux personnes concernées (art. 34 RGPD) et
la coordination de la remédiation. Les art. 33 et 34 sont cités d'après le
texte lu sur cnil.fr le 2026-12-10 (§9) : à relire en session avant usage.

**Exclut** :
- le confinement, la remédiation et l'investigation techniques d'un incident
  cyber → skill `dsi-fpt` (BASCULE, §3) ;
- les mesures techniques et organisationnelles de fond (art. 32) →
  `references/securite-traitements.md` ;
- les suites données par la CNIL (contrôle, mise en demeure, sanction) →
  `references/relations-cnil.md`.

---

## 2. Questions couvertes

- « Est-ce une violation de données ? Faut-il notifier ? »
- « Un agent a envoyé un mail collectif en CC : que faire ? »
- « Ransomware sur le SI : quelles obligations, dans quel ordre ? »
- « Le prestataire nous signale un incident : qui notifie ? »
- « Faut-il prévenir les personnes concernées ? »
- « Comment tenir le registre des violations ? »

---

## 3. Arbre de traitement (urgence — dérouler dans cet ordre)

```
0. INCIDENT CYBER EN COURS (ransomware, intrusion, exfiltration) ?
   Alerte conservatoire immédiate, puis BASCULE vers `dsi-fpt` pour le
   confinement, la remédiation et l'investigation technique — annoncée
   avant toute phrase qui traite ce volet. Le DPO ne remédie pas : il
   qualifie la violation, conseille le responsable de traitement et
   documente. Si `dsi-fpt` n'est pas disponible : le dire et s'arrêter sur
   ce fond technique.
1. FIGER LES FAITS — que s'est-il passé, quand, sur quelles données,
   qui sait quoi ? Distinguer la DATE DE L'INCIDENT et la DATE DE
   CONNAISSANCE (T0) par le responsable de traitement : le délai de
   notification court à partir de T0, jamais de la date de l'incident.
2. QUALIFIER — incident de sécurité ou violation de données personnelles ?
   Si violation : confidentialité, intégrité, disponibilité (cumul possible).
3. ÉVALUER LE RISQUE — grille §5.4, sur les données effectivement connues
   (nature des données, volume, personnes, conséquences, mesures
   d'atténuation).
4. REGISTRE INTERNE — inscrire la violation. TOUJOURS, même sans notification.
5. NOTIFICATION CNIL — évaluer si la violation est susceptible d'engendrer
   un risque pour les droits et libertés ; si oui, recommander la
   notification (téléservice CNIL), dans les meilleurs délais et, si
   possible, 72 h au plus tard après T0 établi. Notification par étapes si
   informations incomplètes. Motifs du retard à joindre au-delà de 72 h.
6. COMMUNICATION AUX PERSONNES — évaluation SÉPARÉE de la notification : si
   risque ÉLEVÉ, dans les meilleurs délais, en termes clairs. La
   notification CNIL n'est pas un préalable : ne pas attendre son
   achèvement pour instruire la communication.
7. FAIRE REMÉDIER ET COORDONNER — la remédiation technique relève de
   `dsi-fpt` et du responsable de traitement ; le DPO coordonne les
   articulations ANSSI / plainte / assurance (§5.6) et documente.
8. RETEX — retour d'expérience, mise à jour des mesures (renvoi
   securite-traitements.md), entrée JOURNAL.md.
```

À chaque étape : rappeler que la **décision** de notifier ou de communiquer
appartient au **responsable de traitement** ; le DPO instruit, évalue et
recommande (garde-fou §5.2.a du `SKILL.md`).

---

## 4. Variables à lever

- **Date et heure de l'incident** (faits) et, **séparément**, **date et
  heure de connaissance (T0)** par le responsable de traitement — pas par
  le DPO, pas par le prestataire. Deux variables distinctes ; T0 est le
  point de départ du délai de notification.
- **Responsable de traitement** concerné : commune, CCAS (personne morale
  distincte), EPCI, État (état civil, élections) ?
- **Régime** : RGPD ou Police-Justice (fichier PM, vidéoverbalisation) ?
  En titre III, les art. 33 et 34 RGPD s'appliquent avec des différences
  limitées (§5.8) — revérifier l'art. 102 de la loi 78-17 en session
  (STOP RÉGIME, `SKILL.md` §5.2.b).
- **Nature de l'atteinte** : confidentialité / intégrité / disponibilité.
- **Catégories de données** : sensibles (art. 9 — à confirmer), sociales,
  NIR, données de mineurs ?
- **Personnes concernées** : nombre, vulnérabilité (mineurs, bénéficiaires
  CCAS, personnes âgées).
- **Sous-traitant impliqué** ? A-t-il notifié la collectivité ? Quand ?
- **Données chiffrées ou pseudonymisées** ? Sauvegardes intactes ?
- **Faits continus** (exfiltration en cours) ou clos ?

Donnée manquante = la demander. Ne jamais présumer T0 : ni la date de
l'incident, ni la « date la plus ancienne plausible », ni la date de
signalement par un prestataire ne tiennent lieu de T0.

---

## 5. Règles métier

### 5.1 Définition large de la violation
Retenir une définition **large** : perte de clé USB, envoi au mauvais
destinataire, mail collectif en CC au lieu de CCI, ransomware, divulgation
orale, perte de dossiers papier (CCAS), accès non autorisé d'un agent,
destruction accidentelle sans sauvegarde. Une violation est une atteinte à
la sécurité entraînant destruction, perte, altération, divulgation ou accès
non autorisés — accidentelle ou illicite. Ne pas exiger de malveillance.

### 5.2 Le délai de notification et T0
Art. 33.1 RGPD (texte lu sur cnil.fr le 2026-12-10 — à relire en session
avant usage) : notification « dans les meilleurs délais et, si possible,
72 heures au plus tard après en avoir pris connaissance » ; au-delà de
72 h, la notification est accompagnée des **motifs du retard**. Les 72 h
sont un **plafond « si possible »**, pas une cible.

Règle T0 :
- **Date de l'incident** et **date de prise de connaissance par le
  responsable de traitement** sont deux variables distinctes.
- Le délai court dès la **connaissance par le responsable de traitement**
  — pas par le DPO, pas par la DSI, pas par le sous-traitant.
  « Connaissance » : degré raisonnable de certitude qu'une violation s'est
  produite (doctrine CEPD — version à dater).
- **Ne jamais présumer T0.** T0 inconnu ou non établi : écrire
  `[T0 À ÉTABLIR]`, ne calculer **aucune échéance calendaire**, poursuivre
  la qualification et la documentation.
- Formule conditionnelle « T0 + délai » **seulement avec T0 établi** et
  tracé.

La **notification par étapes** est possible si les informations sont
incomplètes (art. 33.4 RGPD, texte lu sur cnil.fr le 2026-12-10 — à relire
en session avant usage) : notifier d'abord ce qui est su, compléter ensuite
sans autre retard indu. Ne jamais attendre d'avoir « tout compris ».

Week-ends et jours fériés : l'idée qu'ils comptent dans le délai est une
doctrine non vérifiée (absente de l'art. 33 ; règlement (CEE, Euratom)
n° 1182/71 et lignes directrices CEPD non lus) — la présenter comme telle,
à dater, jamais comme règle textuelle.

### 5.3 Deux seuils distincts, deux évaluations séparées
- **Notification CNIL** (art. 33.1) : violation susceptible d'engendrer un
  risque pour les droits et libertés des personnes. Pas de notification si
  le risque est **improbable** — mais inscrire quand même la violation et
  l'analyse au **registre interne** : l'art. 33.5 impose de documenter
  toute violation (faits, effets, mesures prises) et de permettre à la CNIL
  de vérifier le respect de l'article (texte lu sur cnil.fr le
  2026-12-10 — à relire en session avant usage).
- **Communication aux personnes** (art. 34.1) : risque **ÉLEVÉ**, dans les
  meilleurs délais. Seuil plus haut que la notification. Exceptions
  (art. 34.3) : a) mesures de protection appliquées aux données (ex.
  chiffrement), b) mesures ultérieures rendant le risque élevé improbable,
  c) efforts disproportionnés → communication publique ou mesure similaire.
  La CNIL peut exiger la communication ou constater qu'une condition du
  34.3 est remplie (art. 34.4) (texte lu sur cnil.fr le 2026-12-10 — à
  relire en session avant usage).
- **Évaluer séparément** les deux seuils. La notification CNIL n'est **pas**
  un préalable à la communication : les deux instructions sont
  parallèles ; ne pas attendre l'achèvement de l'une pour instruire
  l'autre.
- Pas d'obligation de notifier une violation dont la CNIL a elle-même
  informé le responsable de traitement en engageant un contrôle sur cette
  base (CE, 22/07/2022, n° 449694, mentionné aux tables) — la documenter
  au registre interne quand même.

### 5.4 Grille d'évaluation du risque
Croiser : **nature des données** (sensibles, sociales, identifiants),
**volume et nombre de personnes**, **caractéristiques des personnes**
(vulnérabilité), **conséquences possibles** (usurpation d'identité,
discrimination, atteinte à la réputation, perte financière, détresse),
**facilité d'identification**, **mesures d'atténuation** (chiffrement,
révocation, récupération). Qualifier le risque sur les **données
effectivement connues** : distinguer faits connus, facteurs aggravants
possibles et informations à obtenir. Ne pas conclure à un risque élevé sur
des catégories supposées : « données sociales » ne prouve ni des données de
santé, ni une vulnérabilité des personnes. S'appuyer sur la **méthodologie ENISA et la
doctrine CNIL d'évaluation de gravité — citer la version datée**, ne pas
restituer un barème de mémoire.

### 5.5 Rôle du sous-traitant
Le sous-traitant notifie le responsable de traitement **dans les meilleurs
délais après en avoir pris connaissance** (art. 33.2 RGPD, texte lu sur
cnil.fr le 2026-12-10 — à relire en session avant usage ; clause art. 28 —
renvoi `references/sous-traitance-transferts.md`). Il ne
notifie **jamais la CNIL à la place** de la collectivité : la notification
appartient au responsable de traitement. Exiger du sous-traitant les
éléments factuels (périmètre, données, chronologie, mesures).

### 5.6 Canal et articulations
- **Téléservice CNIL** de notification des violations : canal officiel —
  vérifier l'URL et le formulaire en vigueur au moment de l'usage.
- **ANSSI / dispositifs cyber** : déclaration d'incident selon les régimes
  applicables à la collectivité (à vérifier au cas d'espèce) ; l'appui
  technique (CSIRT régional, cybermalveillance.gouv.fr) ne remplace pas la
  notification CNIL — obligations **cumulatives**.
- **Dépôt de plainte** : recommander au responsable de traitement en cas
  d'origine malveillante ; utile à l'assurance et à l'enquête.
- **Assurance cyber** : déclarer dans les délais contractuels de la police.
- **Rançon** : ne **JAMAIS** conseiller de payer. Position ANSSI/CNIL :
  le paiement n'apporte aucune garantie et entretient la menace (référence
  datée non vérifiée — à dater avant citation).

### 5.7 Cas fréquents en collectivité
- **Ransomware sur le SI mairie** : atteinte possible à la disponibilité,
  à l'intégrité et, en cas d'exfiltration, à la confidentialité ; BASCULE
  vers `dsi-fpt` pour le volet technique (§3) ; risque à qualifier sur les
  données réellement affectées (§5.4) ; dérouler §5.6 en parallèle du
  délai de notification, une fois T0 établi.
- **Mail collectif en CC au lieu de CCI** : violation de confidentialité ;
  risque à évaluer selon la liste (ex. destinataires d'un service social :
  facteur aggravant possible, à confirmer selon la liste réelle).
- **Perte de dossiers CCAS** : facteurs aggravants possibles (données
  sociales, personnes potentiellement vulnérables) ; risque à confirmer
  selon les données réelles, le nombre de personnes et les mesures
  d'atténuation ; responsable de traitement = **CCAS**, pas la commune.

### 5.8 Régime Police-Justice (titre III)
Loi 78-17, art. 102 (LEGIARTI000037817673, relevé le 2026-12-10 — à relire
en session avant usage) : en titre III, les art. 31, 33 et 34 RGPD
s'appliquent, avec deux particularités :
- notification également au responsable de traitement de l'autre État
  membre lorsque les données ont été transmises par lui ou à lui ;
- communication aux personnes pouvant être retardée, limitée ou omise tant
  que c'est nécessaire et proportionné (enquêtes et procédures, prévention
  et détection des infractions, sécurité publique, sécurité nationale,
  droits d'autrui).

Afficher le STOP RÉGIME dès qu'un fichier PM est visé.

---

## 6. Procédures et délais

| Étape | Acteur | Échéance | Point de contrôle |
|---|---|---|---|
| Connaissance datée | Responsable de traitement | T0 | Trace écrite horodatée ; distincte de la date de l'incident ; jamais présumée |
| Incident cyber : confinement, remédiation | `dsi-fpt` (BASCULE) | Immédiat | Le DPO ne remédie pas |
| Qualification + évaluation | DPO, avec le service informatique | Immédiat | Grille §5.4 documentée, sur données connues |
| Registre interne | DPO | Sans attendre la notification | Toujours, même sans notification |
| Notification CNIL | Responsable de traitement | Dans les meilleurs délais et, si possible, 72 h au plus tard après T0 ; échéance calendaire seulement si T0 établi | Téléservice ; par étapes si besoin ; motifs du retard au-delà de 72 h |
| Complément de notification | Responsable de traitement | Dès que possible | Sans autre retard indu (art. 33.4) |
| Communication aux personnes | Responsable de traitement | Dans les meilleurs délais | Seulement si risque élevé ; évaluation séparée, non subordonnée à la notification CNIL |
| RETEX + remédiation organisationnelle | DPO, responsable de traitement | À froid | Renvoi securite-traitements.md |

Textes relus à la source le 2026-12-10 (§9) : à relire en session avant
tout usage en acte (matrice §2.2 du `SKILL.md`). Aucune échéance
calendaire sans T0 établi.

---

## 7. Déclencheurs de vérification (socle-sources)

Vérifier la source officielle avant de conclure sur :
- le contenu obligatoire de la notification et du registre interne ;
- les exceptions à la communication aux personnes (art. 34) ;
- le régime de notification en Police-Justice (art. 102 loi 78-17 —
  revérifier en session) ;
- toute règle de calcul du délai (week-ends, jours fériés) : doctrine non
  vérifiée ;
- les obligations de déclaration cyber applicables à la collectivité ;
- la version en vigueur de la méthodologie ENISA / doctrine CNIL de gravité.

---

## 8. Pièges & confusions fréquentes

- **Attendre d'avoir « tout compris »** et dépasser les 72 h : notifier par
  étapes.
- **Présumer T0**, ou calculer une échéance calendaire sans T0 établi.
- **Confondre date de l'incident et date de connaissance.**
- **Remédier soi-même** à un incident cyber au lieu de la BASCULE vers
  `dsi-fpt`.
- **Subordonner la communication aux personnes** à l'achèvement de la
  notification CNIL.
- **Conclure à des données de santé ou à un risque élevé** parce que les
  données sont « sociales ».
- **Confondre incident de sécurité et violation** : un scan de ports sans
  accès aux données n'est pas une violation ; une clé USB perdue en est une.
- **Sur-notifier** (tout envoyer à la CNIL sans évaluation) ou
  **sous-notifier** (ne jamais notifier « pour ne pas s'exposer ») : les
  deux sont fautifs. Évaluer, documenter, décider.
- **Oublier le registre interne** quand on ne notifie pas : l'absence de
  notification se **documente**.
- **Laisser le sous-traitant notifier « à la place »** de la collectivité.
- Faire courir le délai depuis la connaissance par le **DPO** au lieu du
  responsable de traitement.
- Communiquer aux personnes sans évaluation du seuil « risque élevé » — ou
  refuser de communiquer alors qu'il est atteint.
- Oublier que le CCAS est un responsable de traitement distinct.

---

## 9. Données / références à vérifier

- Art. 33.1, 33.2, 33.4, 33.5, 34 RGPD : texte lu sur cnil.fr le
  2026-12-10 (rectificatif JOUE du 23/05/2018 ; vigueur d'une modification
  ultérieure non constatable par cette source) — à relire en session avant
  usage.
- Art. 102 loi 78-17 (LEGIARTI000037817673, relevé le 2026-12-10) :
  applicabilité des art. 31, 33 et 34 RGPD en titre III — à relire en
  session avant usage.
- CE, 22/07/2022, n° 449694 (CETATEXT000046082429, relevé le 2026-12-10 —
  à relire en session avant usage) : art. 32 et 33 RGPD ; violation
  signalée par la CNIL.
- Formulaire et téléservice CNIL de notification : vérifier l'état en ligne.
- Méthodologie ENISA de gravité et doctrine CNIL violations : **dater la
  version citée**.
- Lignes directrices CEPD sur la notification des violations : dater la
  version (la page CNIL « notifier une violation » cite les lignes
  directrices 01/2021 sur les exemples de notification — version et date
  non lues).
- Règle « week-ends et jours fériés » : doctrine non vérifiée.
- Régimes de déclaration d'incident cyber (ANSSI) applicables : à vérifier
  au cas d'espèce.

---

## 10. Livrables

- **Notification de violation + registre des violations** →
  `assets/notification-violation-modele.md`. Éléments obligatoires :
  chronologie datée (date de l'incident et T0 de connaissance, distincts ;
  `[T0 À ÉTABLIR]` si inconnu), nature de la violation, catégories et
  nombre approximatif de personnes et d'enregistrements, conséquences
  probables, mesures prises et proposées, coordonnées du DPO ou d'un autre
  point de contact (art. 33.3 RGPD, texte lu sur cnil.fr le 2026-12-10 — à
  relire en session avant usage), évaluation du risque documentée,
  décision du responsable de traitement.
- **Sortie externe** (notification CNIL, communication aux personnes) :
  brouillon soumis à revue humaine obligatoire avant envoi (`SKILL.md` §8).
- Communication aux personnes : langage clair, mêmes éléments adaptés.

---

## 11. Double échelle [risque / confiance]

- Qualification « violation ou non » : risque moyen — vérification
  ponctuelle ; en cas de doute, traiter comme violation et documenter.
- Décision de notifier / ne pas notifier : risque **élevé** — citation de
  source et évaluation documentée obligatoires.
- Notification CNIL en cas de doute sur le risque : risque **élevé** —
  recommander la notification, documenter et signaler le point à trancher
  par le responsable de traitement.
- Communication aux personnes (données sensibles, CCAS, mineurs) : risque
  **critique** — abstention si doute persistant sur le fond : signaler le
  point à trancher et recommander au responsable de traitement d'instruire
  la communication sans attendre l'achèvement de la notification CNIL.
- Régime Police-Justice : confiance « à vérifier » systématique.

---

## 12. Checklist de branche

0. Incident cyber : BASCULE vers `dsi-fpt` annoncée ; ou limite signalée et
   arrêt sur le fond technique si le skill est absent ?
1. T0 de connaissance daté et tracé, distinct de la date de l'incident —
   ou `[T0 À ÉTABLIR]` et aucune échéance calendaire ?
2. Régime identifié (RGPD / Police-Justice) — STOP RÉGIME affiché si
   frontière proche ?
3. Responsable de traitement correctement désigné (commune / CCAS / EPCI) ?
4. Registre interne alimenté, **même sans notification** ?
5. Les deux seuils (notification / communication) évalués séparément et
   documentés, la communication non subordonnée à la notification ?
   Risque qualifié sur les données effectivement connues ?
6. Sous-traitant : notification reçue, éléments factuels exigés, pas de
   notification « à la place » ?
7. Articulations traitées : ANSSI/cyber, plainte, assurance — et aucun
   conseil de paiement de rançon ?
8. Décision formellement renvoyée au responsable de traitement
   (garde-fou §5.2.a) ? Revue humaine rappelée avant toute sortie externe ?
9. Renvois faits : securite-traitements.md (fond technique),
   relations-cnil.md (suites) ?
10. RETEX proposé + entrée `JOURNAL.md` si cas significatif ?
