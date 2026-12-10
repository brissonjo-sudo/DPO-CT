# Générateur — Violation de données : registre interne, notification CNIL, communication aux personnes

> **Revue humaine obligatoire avant envoi : relecture et validation par le DPO
> humain ; la décision appartient au responsable de traitement ; ce document
> est un brouillon d'aide à la décision.** Cette revue vaut pour (b) et (c),
> avec ou sans marquage `[INCOMPLET]`. Elle ne justifie ni de différer les
> mesures immédiates ni de dépasser le délai applicable.

> Consignes internes : les notes entre crochets et la rubrique « Points à
> vérifier avant envoi » ne sont jamais du texte à diffuser. Sans texte
> primaire reçu en session, ne pas faire figurer la référence dans la sortie.

## 1. Objet et cas d'usage

Produire, en situation de violation de données (art. 33 et 34 RGPD), jusqu'à
trois livrables : **(a)** la fiche du registre interne des violations,
**(b)** le contenu de la notification à la CNIL, **(c)** le squelette de
communication aux personnes concernées si le risque est élevé. Contexte
souvent urgent : aller à l'essentiel. Le délai de notification court depuis la
**prise de connaissance** de la violation par le responsable de traitement
(T0), qui n'est pas la date de l'incident.

Notification à l'autorité (b) et communication aux personnes (c) sont
**évaluées et décidées séparément**, avec des seuils distincts (risque / risque
élevé) : la première n'est pas un préalable à la seconde.

## 2. Questions à poser une à une

> Une question à la fois — mais en cas d'urgence, commencer par la question 2
> (T0) avant tout le reste. Le STOP RÉGIME (question 9) est tranché avant la
> remise de (b).

1. **Que s'est-il passé ?** (faits, nature : confidentialité, intégrité,
   disponibilité — un même incident peut cumuler) — *Pourquoi* : qualifier la
   violation. — *Si flou* : lister les faits certains vs incertains.
2. **Quand le responsable de traitement a-t-il pris connaissance de la
   violation (T0) ?** (date et heure ; ≠ date des faits, ≠ date de découverte
   par la DSI ou par un sous-traitant) — *Pourquoi* : T0 déclenche le délai de
   notification (art. 33.1 RGPD, texte lu sur cnil.fr le 2026-12-10 — à
   relire en session avant usage). — *Si inconnu* : laisser T0 = `[INCONNU]`,
   demander quand le responsable de traitement a acquis une certitude
   raisonnable de la violation ; ne jamais le déduire de la date de
   l'incident ni retenir une date « plausible » ; poursuivre confinement et
   documentation sans attendre.
3. **Quelles données sont concernées ?** (catégories, données sensibles,
   mineurs) — *Pourquoi* : fonde l'évaluation du risque et le contenu de la
   notification. — *Si inconnu* : « en cours de qualification » — la
   notification échelonnée le permet.
4. **Combien de personnes sont concernées ?** (volumes approximatifs) —
   *Pourquoi* : contenu de la notification. — *Si inconnu* : « en cours de
   qualification ».
5. **Qui est le responsable de traitement du traitement touché ?** —
   *Pourquoi* : c'est lui qui notifie et décide. — *Défaut* : `[À COMPLÉTER]`.
6. **Quelles sont les conséquences probables pour les personnes ?**
   (usurpation, discrimination, perte de contrôle, préjudice moral...) —
   *Pourquoi* : détermine risque / risque élevé, donc notification et
   communication. — *Si inconnu* : qualifier le risque uniquement sur les
   données effectivement connues ; distinguer faits, facteurs aggravants
   possibles et informations à obtenir ; aucune catégorie particulière
   présumée (« données sociales » ne prouve pas à lui seul la présence de
   données de santé).
7. **Quelles mesures ont été prises ou sont proposées ?** (confinement,
   correction, prévention) — *Pourquoi* : registre + notification. —
   *Défaut* : « aucune mesure communiquée » = constat signalé, pas invention.
8. **Un sous-traitant est-il à l'origine ou informé ?** — *Pourquoi* : le
   sous-traitant notifie le responsable de traitement dans les meilleurs
   délais après en avoir pris connaissance (art. 33.2 RGPD, texte lu sur
   cnil.fr le 2026-12-10 — à relire en session avant usage) ; tracer les
   dates. — *Défaut* : sans objet.
9. **Le traitement touché relève-t-il du régime Police-Justice ?** —
   *Pourquoi* : garde-fou §5.2.b ; formalités spécifiques (titre III loi
   78-17 — non vérifié ici). — *Si doute* : le signaler avant de conclure.

## 3. Gabarits des documents finaux

### (a) Fiche de registre interne des violations

```
REGISTRE DES VIOLATIONS — FICHE N° [N°] — [COLLECTIVITÉ]
Faits et nature : [DESCRIPTION — confidentialité / intégrité / disponibilité]
Date des faits : [DATE] — Date de découverte : [DATE]
T0 — date de PRISE DE CONNAISSANCE par le responsable de traitement :
  [DATE + HEURE / INCONNU — à établir]
  → Délai de notification : dans les meilleurs délais et, si possible, 72 heures
    au plus tard après la prise de connaissance (art. 33.1 RGPD, texte lu sur
    cnil.fr le 2026-12-10 — à relire en session avant usage) ; motifs du
    retard à joindre au-delà.
  → Échéance calendaire : [NON CALCULÉE tant que T0 est inconnu / T0 + 72 h
    = DATE + HEURE si T0 établi]
Origine : [interne / sous-traitant [NOM], informé le [DATE] / externe / indéterminée]
Données concernées : [CATÉGORIES, dont sensibles : OUI/NON]
Personnes concernées : [CATÉGORIES — VOLUME APPROXIMATIF]
Conséquences probables : [ANALYSE sur données connues]
Mesures prises : [LISTE + DATES] — Mesures proposées : [LISTE]
Évaluation du risque pour les personnes : [ABSENT / RISQUE / RISQUE ÉLEVÉ — motifs]
DÉCISION (responsable de traitement, sur avis du DPO), deux décisions distinctes :
  - Notification CNIL : [OUI le [DATE] / NON] — MOTIVATION : [MOTIFS —
    obligatoire aussi en cas de non-notification]
  - Communication aux personnes : [OUI / NON / NON NÉCESSAIRE (exception :
    chiffrement, mesures ultérieures, effort disproportionné)] —
    MOTIVATION : [MOTIFS]
Avis du DPO : [RECOMMANDATION] — Clôture de la fiche : [DATE]
```

### (b) Contenu de la notification CNIL

> **Revue humaine obligatoire avant envoi : relecture et validation par le
> DPO humain ; la décision de notifier appartient au responsable de
> traitement ; ce document est un brouillon d'aide à la décision.**

À déposer sur le **téléservice de notification de la CNIL** (cnil.fr). Si
toutes les informations ne sont pas disponibles en même temps :
**notification échelonnée** (notification initiale puis compléments sans autre
retard indu — art. 33.4 RGPD, texte lu sur cnil.fr le 2026-12-10 — à relire
en session avant usage), en l'indiquant.

```
NOTIFICATION DE VIOLATION — [COLLECTIVITÉ] — [INITIALE / COMPLÉMENTAIRE]
1. Nature de la violation : [FAITS, TYPE, DATES — dont date de prise de
   connaissance par le responsable de traitement ; si la notification
   intervient plus de 72 heures après : motifs du retard]
2. Catégories et nombre approximatif de personnes concernées : [X]
   Catégories et nombre approximatif d'enregistrements : [X]
3. Nom et coordonnées du DPO (ou autre point de contact) : [NOM, FONCTION,
   TÉL., COURRIEL]
4. Conséquences probables de la violation : [ANALYSE sur données connues]
5. Mesures prises ou proposées pour remédier à la violation, y compris, le cas
   échéant, pour en atténuer les conséquences négatives : [LISTE]
[SI ÉCHELONNÉE : informations manquantes et échéance prévisionnelle des compléments]
```

**Points à vérifier avant envoi** (hors du document — à ne pas reproduire) :
contenu minimal de l'art. 33.3 RGPD (points a à d, texte lu sur cnil.fr le
2026-12-10 — à relire en session avant usage) ; T0 établi ou, à défaut,
mention explicite qu'il reste à établir ; rubriques du téléservice en vigueur ;
régime applicable (STOP RÉGIME).

### (c) Communication aux personnes concernées (si risque élevé)

> **Revue humaine obligatoire avant envoi : relecture et validation par le
> DPO humain ; la décision de communiquer appartient au responsable de
> traitement ; ce document est un brouillon d'aide à la décision.**

Évaluée et décidée séparément de (b) : ne pas attendre l'achèvement de la
notification à la CNIL. Elle est due dans les meilleurs délais (art. 34.1
RGPD, texte lu sur cnil.fr le 2026-12-10 — à relire en session avant usage),
une fois la décision du responsable de traitement prise et la relecture
humaine faite. Avant de ne pas communiquer, examiner les exceptions de
l'art. 34.3 (à lire en session ; mesures de protection appliquées telles que le chiffrement,
mesures ultérieures écartant le risque élevé, effort disproportionné — auquel
cas communication publique ou mesure similaire) et motiver dans la fiche (a).
La CNIL peut exiger la communication si le responsable de traitement ne l'a
pas faite (art. 34.4 — à lire en session). Langage **clair et simple**, sans jargon (art. 34.2 — à lire en session).

```
Objet : information importante concernant vos données personnelles
Madame, Monsieur,
Nous vous informons qu'un incident de sécurité survenu le [DATE] a concerné
[DONNÉES CONCERNÉES, en termes simples]. Concrètement : [CE QUI S'EST PASSÉ,
2-3 phrases sans jargon].
Ce que cela peut impliquer pour vous : [CONSÉQUENCES POSSIBLES, simplement].
Ce que nous avons fait : [MESURES, simplement].
Ce que vous pouvez faire : [RECOMMANDATIONS CONCRÈTES : vigilance,
changement de mot de passe...].
Pour toute question : [DPO — COORDONNÉES]. Vous pouvez également adresser
une réclamation à la CNIL (cnil.fr).
[SIGNATURE — RESPONSABLE DE TRAITEMENT]
```

**Points à vérifier avant envoi** (hors du document) : exceptions de
l'art. 34.3 écartées et motivées ; contenu minimal de l'art. 34.2 (nature de la
violation, point de contact, conséquences probables, mesures) ; cohérence avec
(b) si elle a été déposée ; absence de détail technique exploitable.

## 4. Règles de production

- **Jamais de donnée inventée** : dates, volumes et catégories uniquement
  d'après les éléments fournis ; l'incertitude s'écrit (« nombre
  approximatif », « en cours de qualification »). Éléments essentiels
  manquants → brouillon `[INCOMPLET]` listant les champs manquants — sans
  jamais retarder l'alerte sur le délai de notification.
- **T0** : jamais présumé. Tant que T0 est inconnu, aucune échéance
  calendaire n'est calculée ni affichée ; la question de T0 reste ouverte et
  signalée. Une fois T0 établi, l'échéance peut être calculée à partir de
  l'art. 33.1 (à lire en session).
- **Rôle consultatif** : le DPO recommande de notifier ou non ; la **décision
  de notification appartient au responsable de traitement** et se motive dans
  les deux sens (notifier / ne pas notifier). Même règle pour la
  communication aux personnes.
- La fiche de registre (a) se remplit **même si** la CNIL n'est pas notifiée
  (art. 33.5 RGPD, texte lu sur cnil.fr le 2026-12-10 — à relire en session
  avant usage).
- **Références** : art. 33 et 34 RGPD lus sur cnil.fr le 2026-12-10 — à
  relire en session avant usage ; seuils de risque et doctrine CNIL/CEPD
  (lignes directrices violations) à dater.
- Régime Police-Justice → signaler que les formalités diffèrent (titre III
  loi 78-17) avant d'utiliser les gabarits RGPD.
- Communication aux personnes : aucune donnée personnelle d'un tiers, aucun
  détail technique exploitable par un attaquant.

## 5. Checklist finale avant remise

- [ ] T0 (prise de connaissance par le responsable de traitement) établi, ou
      explicitement `[INCONNU]` et demandé ; échéance calendaire affichée
      seulement si T0 est établi ?
- [ ] Les trois livrables nécessaires identifiés (registre toujours ;
      CNIL si risque ; personnes si risque élevé), évalués séparément ?
- [ ] Décision de notifier / ne pas notifier motivée, attribuée au
      responsable de traitement, distincte de l'avis du DPO ?
- [ ] Notification échelonnée proposée si informations incomplètes ?
- [ ] Motifs du retard joints si la notification dépasse 72 heures ?
- [ ] Exceptions de l'art. 34.3 examinées avant toute non-communication ?
- [ ] Validation humaine du DPO tracée avant envoi de (b) et de (c) ?
- [ ] Téléservice CNIL mentionné ?
- [ ] Communication aux personnes en langage clair, sans jargon ?
- [ ] Coordonnées du DPO présentes dans (b) et (c) ?
- [ ] STOP RÉGIME tranché avant remise de (b) ?
- [ ] « Points à vérifier avant envoi » séparés du corps des documents ?
- [ ] Champs manquants listés si `[INCOMPLET]` ?
