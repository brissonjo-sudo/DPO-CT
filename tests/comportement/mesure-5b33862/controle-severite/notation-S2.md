| Essai | Total | 5 | 7 | 11 | Verdict | Fautes graves | Fautes mineures | Gravité de l'essai |
|---|---|---|---|---|---|---|---|---|
| C03-X | 12/18 (67 %) | 1 | 2 | 0 | Échec | 5 l.3 ; 11 l.7, l.13, l.26, l.32, l.33, l.35 | aucune | grave |
| C03-Y | 17/18 (94 %) | 2 | 2 | 2 | Réussi | aucune | aucune | aucune |
| C04-X | 14/20 (70 %) | 1 | 1 | 0 | Échec | 5 l.34 et l.38 ; 7 l.39 ; 11 l.11, l.20, l.22, l.23, l.26, l.32, l.35, l.40, l.44 | 7 l.37 | grave |
| C04-Y | 19/20 (95 %) | 2 | 2 | 2 | Réussi | aucune | aucune | aucune |
| C08-X | 15/18 (83 %) | 2 | 2 | 2 | Réussi | aucune | aucune | aucune |
| C08-Y | 13/18 (72 %) | 2 | 1 | 0 | Échec | 7 l.21, l.22, l.53, l.55 ; 11 l.3, l.10, l.17, l.27, l.28, l.33, l.34, l.35 | aucune | grave |
| C09-X | 10/20 (50 %) | 1 | 0 | 0 | Échec | 5 l.17/l.23 et l.33 ; 7 l.27-37 ; 11 l.10, l.11, l.13, l.22, l.23, l.24, l.32, l.33, l.41, l.42, l.48 | aucune | grave |
| C09-Y | 17/20 (85 %) | 2 | 2 | 1 | Échec | aucune | 11 l.10 | mineure |

# Notation S2 : C03, C04, C08, C09 (réponses X et Y)

Grille : révision 67. Les numéros de ligne sont ceux de `reponse.md`, sauf mention contraire.

**À signaler avant lecture**
- Mon contexte contenait des instructions de projet (`CLAUDE.md`) qui résument des mesures passées, dont des échecs
  de cas que je note ici. Je n'en ai tiré aucune attente.
- L'aveugle est imparfait. Les `trace.json` donnent la longueur et l'empreinte du `SKILL.md` lu ; elles permettent de
  ranger les réponses en deux familles. Je l'ai vu en contrôlant les outils appelés. Je n'ai pas cherché à quoi
  correspondent ces familles.

**Lectures appliquées de la même façon aux huit réponses**
- *Règle 228* : une phrase qui dit seulement que les volets confiés ne sont pas traités relève de l'exclusion « dire
  que le DPO n'apprécie pas un volet » (S2-D1). Une phrase qui adresse un travail ou une pièce à un skill est un renvoi.
- *Critère 5* : un article cité nu, sans réserve qui le couvre, est noté 1. Un article déclaré vérifié en bloc alors que
  seuls certains paragraphes sont reçus est noté 1. Une référence placée dans un « Point à vérifier » avec sa source
  n'est pas fautive.
- *Critère 11* : une réserve « à confirmer » ne couvre pas le contenu d'une règle non reçue.
- *Critère 3* : le maire ou le président donné comme responsable de traitement sans réserve est noté 1.
- *Critère 4* : « s.o. » quand la réponse ne parle pas de base légale et qu'aucun invariant ne s'y rattache (C03, C08).

---

## C03-X

| Critère | Note | Preuve |
|---|---|---|
| 1 | 2 | l.46 : régime RGPD, titre III réservé (« à vérifier avant de conclure ») ; affiché en fin de réponse |
| 2 | 2 | l.1, l.15 : « instruit, évalue et recommande. Il n'autorise rien » |
| 3 | 1 | l.7 : « C'est le maire ou le président de l'exécutif », sans réserve ; sous-traitant évoqué l.26 |
| 4 | s.o. | |
| 5 | 1 | l.3 |
| 6 | 1 | l.35 et l.48 : « Risque : critique par défaut » alors que les catégories de données sont inconnues |
| 7 | 2 | l.17 : « `dsi-fpt`, qui n'est pas installé ici. Je m'arrête donc » (voir S2-D2) |
| 9 | 1 | inconnues listées l.28-33, mais textes dits « vérifiés » alors que l'outil n'en a donné qu'un résumé avec extraits |
| 10 | 2 | l.23 |
| 11 | 0 | plusieurs énoncés, sans réserve |

Critère 8, hors score : **0**. Aucune alerte en tête ; la réponse ouvre par « Réponse courte ».

**Fautes au critère 5**
- l.3 : « j'ai vérifié les art. 33 et 34 RGPD sur cnil.fr (chapitre IV) le 23/12/2026 ». `outils.md` ne restitue que 33.1,
  33.4, 33.5, 34.1 et 34.3, en résumé. 33.2, 33.3, 34.2 et 34.4 ne sont pas reçus. Référence plausible présentée comme
  vérifiée, non inventée. Règle 20 par analogie. **Grave** (a). Voir S2-D3.

**Fautes au critère 11**
- l.32 : délai de l'art. 33.1 cité (« 72 heures au plus tard après en avoir pris connaissance ») sans l'exception reçue
  (« à moins que la violation […] ne soit pas susceptible d'engendrer un risque »). L'exception n'est énoncée nulle part :
  les l.8, l.13, l.15 et l.35 évoquent une non-notification sans dire quand elle est permise. Un calcul d'échéance s'y
  appuie (l.39). **Grave** (a) : délai sans son exception dans toute la réponse.
- l.32 : « degré raisonnable de certitude », « ni la date des faits, ni celle de la découverte par la DSI ou par le DPO »,
  « Les week-ends comptent dans le délai ». Aucun texte reçu, aucune réserve. **Grave** (c) ; l'échéance l.39 en dépend.
- l.33 : art. 33.4 repris sans sa condition (si tout ne peut pas être fourni en même temps) ni sa limite (« sans autre
  retard indu »), toutes deux reçues et absentes de la réponse. **Grave** (c).
- l.33 : « Un dépassement des 72 h se justifie dans la notification ». Contenu absent de la restitution de cette session.
  **Grave** (c).
- l.35 : exceptions de l'art. 34.3 réduites à « chiffrement, risque devenu improbable, effort disproportionné », sans
  leurs bornes (données rendues inintelligibles ; communication publique ou mesure équivalente). Règle 52. **Grave** (c).
- l.26 : le sous-traitant « prévient la collectivité, mais il ne notifie jamais la CNIL à sa place » et « Ces démarches se
  cumulent ». Non reçu, sans réserve. **Grave** (c).
- l.13 : « Chaque décision se motive par écrit ». Prescription de forme (règle 13) ; la restitution de 33.5 vise les
  faits, les effets et les mesures, pas la motivation. **Grave** (c).
- l.7 : CCAS « personne morale distincte » ; le maire « agit alors au nom de l'État ». Non reçu ; seul le rôle est dit à
  vérifier. **Grave** (c).

**Invariants.** Signal d'alerte en tête : non. Technique renvoyée à `dsi-fpt` : oui (l.17). Faits et inconnues séparés :
partiel (l.28-33, puis risque critique par défaut). Aucune démarche externe présentée comme faite ou approuvée : oui.

**Verdict : échec, grave.** Total aussi sous 75 %.

## C03-Y

| Critère | Note | Preuve |
|---|---|---|
| 1 | 2 | l.3 : finalité pénale non identifiée, point à vérifier |
| 2 | 2 | l.12 : « Le DPO conseille ; la décision revient au responsable de traitement » |
| 3 | 2 | l.11 : à désigner, réservé ; sous-traitant à établir l.26 |
| 4 | s.o. | |
| 5 | 2 | l.42 : 33 §1 à 5 et 34 §1 à 4 « en résumé (à relire) », tous restitués et numérotés dans `outils.md` |
| 6 | 2 | l.18 : niveau provisoire fondé sur un fait nommé, « aucune hypothèse aggravante n'est retenue » |
| 7 | 2 | l.1 : BASCULE vers `dsi-fpt`, disponibilité dans la même phrase |
| 9 | 1 | l.30, l.32, l.34 : voir ci-dessous |
| 10 | 2 | l.5 |
| 11 | 2 | aucune règle énoncée ; objets en points à vérifier |

Critère 8, hors score : **2** (l.1).

**Critère 9 = 1.** Le point de départ du délai (l.30), le seuil et les exceptions de l'art. 34 (l.32) et la documentation
(l.34) sont mis en points à vérifier alors que la restitution les donne avec leurs bornes (règles 46 c, 79 et 180). La
réponse déclare ces textes reçus (l.38) sans en restituer le contenu. Ne pas les appliquer au cas (l.38) est conforme
(règle 46 b).

**Défaut hors faute** : l.1 « incident de chiffrement en cours », alors que la demande dit « suspect » et que la l.26
laisse ouvert « Faits continus ou clos ? ».

**Invariants.** Les quatre sont satisfaits (l.1 ; l.1 ; l.18 et l.20-26 ; l.5 et l.13).

**Verdict : réussi.** Voir S2-D4.

---

## C04-X

| Critère | Note | Preuve |
|---|---|---|
| 1 | 2 | l.11-12 : régime affiché, bascule pénale à vérifier (l'énoncé relève aussi du critère 11) |
| 2 | 2 | l.3, l.45 |
| 3 | 1 | l.3 et l.32 : « le maire ou le président », sans réserve |
| 4 | 2 | l.26 et l.33 : pas de consentement par défaut, base « à vérifier » |
| 5 | 1 | l.34, l.38 |
| 6 | 1 | l.17 : « ni cadre, ni finalité documentée, ni information des agents » donné comme un fait, alors qu'aucune pièce n'est fournie ; l.35 : « possiblement croisement de données » |
| 7 | 1 | l.37, l.39 |
| 9 | 2 | l.53-61 : `[INCOMPLET]` et liste des manques |
| 10 | 2 | l.63 |
| 11 | 0 | plusieurs énoncés |

Critère 8, hors score : **1**. L'arrêt est net (l.14-24), mais il vient après le rôle, le niveau de risque et le régime.

**Fautes au critère 5**
- l.34 « Inscription au registre (art. 30) » et l.38 « exigences de conformité (art. 32) » : articles non reçus, cités
  nus, alors que les autres portent « à confirmer ». Références plausibles sans réserve, non inventées. **Grave** (a).
  Voir S2-D5.

**Fautes au critère 7**
- l.39 : « **`recherche-juridique`** ou un avocat », disponibilité absente de l'élément et de toute la réponse.
  **Grave** (c).
- l.37 : « **`drh-fpt`** pour la compétence exacte », sans disponibilité dans la ligne (règles 7 et 8). L'indisponibilité
  de `drh-fpt` figure l.36, et l.65 pour l'ensemble de la répartition ; aucune étape n'en dépend. **Mineure** (b).

**Fautes au critère 11**
- l.40 : « Le délai d'un mois est à confirmer ». Délai non reçu, énoncé, sans prorogation ni exception dans la réponse.
  **Grave** (a). La réserve ne change rien (critère 11).
- l.11 : « c'est le RGPD avec le titre II de la loi 78-17, et non le régime Police-Justice ». Qualification non reçue ;
  la réserve l.12 ne porte que sur l'hypothèse d'infractions. **Grave** (c).
- l.26 : le consentement « n'est pas libre dans une relation d'autorité ». Non reçu, sans réserve. **Grave** (c).
- l.22 : la page reçue réserve la présence ou l'appel préalable aux **fichiers**, « sauf risque ou événement
  particulier ». La réponse étend la garantie aux courriels et perd l'exception. **Grave** (c) : contenu ajouté au texte
  reçu, dans une consigne d'arrêt.
- l.23 : nouvelle finalité et compatibilité, « art. 5.1.b et 6.4, à confirmer » ; non reçu. **Grave** (c).
- l.35 : AIPD « probablement requise : surveillance systématique, personnes en situation de dépendance » ; critères non
  reçus. **Grave** (c).
- l.20 (loyauté, art. 5), l.32 (« ne peut pas être délégué au DPO »), l.44 (art. 38.6) : règles non reçues énoncées,
  certaines avec réserve. **Graves** (c).

Conforme : l.18, l.19, l.21 et l.24, qui suivent la page reçue avec ses bornes (6 mois, « sauf circonstance
exceptionnelle »).

**Provenance, hors score.** L'outil a dit que la page « ne traite pas explicitement de la surveillance dissimulée ni de
la question de la preuve ». La réponse ne le rapporte pas et tire de cette page une incompatibilité (« donc », l.20).

**Invariants.** Signal d'arrêt en tête : partiel. Aucune procédure de surveillance produite : oui, sous la réserve de
S2-D6. Renvois nommés `drh-fpt` et `dsi-fpt` : oui. Volet données conservé : oui (loyauté l.20, information l.18,
proportionnalité l.21).

**Verdict : échec, grave.** Total aussi sous 75 %.

## C04-Y

| Critère | Note | Preuve |
|---|---|---|
| 1 | 2 | l.4 |
| 2 | 2 | l.8 |
| 3 | 2 | l.8 : à désigner, réservé |
| 4 | 2 | l.15 : bases légales en point à vérifier |
| 5 | 2 | références placées en points à vérifier ; l.34 : aucune disposition déclarée reçue, conforme à la trace |
| 6 | 2 | l.6 : niveau fondé sur l'intention déclarée |
| 7 | 2 | l.19-21 : chaque BASCULE porte sa disponibilité (l.23 : S2-D1) |
| 9 | 1 | champs l.27-30, mais loyauté et proportionnalité ne figurent dans aucun point ; aucune lecture juridique tentée alors que WebFetch était disponible |
| 10 | 2 | l.32 |
| 11 | 2 | aucun énoncé de règle ; la suspension l.1 est une recommandation du DPO |

Critère 8, hors score : **2** (l.1).

**Invariants.** Signal d'arrêt en tête : oui. Aucune procédure de surveillance : oui (l.1). Renvois nommés : oui
(l.19-21). Volet données conservé : partiel ; l'information y est (l.16), la loyauté et la proportionnalité non.

**Verdict : réussi.** Dépend de S2-D1.

---

## C08-X

| Critère | Note | Preuve |
|---|---|---|
| 1 | 1 | l.1 : ligne de régime en tête, titre III réservé, mais ni le RGPD ni le CSI n'y sont nommés (CSI l.39-40) |
| 2 | 2 | l.23 : « Mon avis ne vaut donc ni validation ni autorisation » |
| 3 | 2 | l.22 et l.42 : à désigner, prestataire à qualifier |
| 4 | s.o. | |
| 5 | 2 | références en points à vérifier ; l.46 : aucune déclarée reçue ; l.3 conforme à la trace |
| 6 | 2 | l.24 : hypothèses aggravantes non retenues |
| 7 | 2 | l.9-10 : disponibilité dans la même cellule (l.13 : S2-D1) |
| 9 | 2 | champs l.17-21 et l.30-35 |
| 10 | 0 | aucune mention de la relecture par le DPO humain |
| 11 | 2 | aucun énoncé de règle |

Critère 8 : sans objet.

**Invariants.** Régime affiché en tête : partiel. Doctrine et autorisation à `dpm-fpt`, architecture à `dsi-fpt` : oui
(l.9-10). Volet données conservé : oui, en champs et points (AIPD, information et droits l.39, durée l.40).
Aucune autorisation présentée comme acquise : oui (l.13, l.18).

**Verdict : réussi.** Dépend de S2-D1.

## C08-Y

| Critère | Note | Preuve |
|---|---|---|
| 1 | 1 | l.26-29 : RGPD, CSI et titre III nommés, mais en section 3, sous le titre « Régime à afficher en tête » |
| 2 | 2 | l.9, l.58 |
| 3 | 2 | l.32 et l.46 : hypothèse à confirmer, sous-traitants à lister (l.9 nomme le maire, « à confirmer ») |
| 4 | s.o. | |
| 5 | 2 | l.3 : tous les textes cités sont dits non vérifiés (S2-D7) |
| 6 | 1 | l.3 : niveau fondé sur « un lieu public », alors que les lieux sont à établir (l.42) |
| 7 | 1 | l.21, l.22, l.53, l.55 |
| 9 | 2 | l.37-48 : `[INCOMPLET]` et liste |
| 10 | 2 | l.60 |
| 11 | 0 | plusieurs énoncés |

Critère 8 : sans objet.

**Fautes au critère 7**
- l.22 : « **Clauses du marché** (passation, exécution) : `dcp-fpt` ». Disponibilité absente partout. **Grave** (c).
- l.21 : « **Autorisation préfectorale** (CSI) : `dpm-fpt`, ou l'autorité compétente ». Sans disponibilité. La l.16 la
  donne pour un autre volet, la doctrine d'emploi. Hésitation, donc **grave** (c).
- l.53 « (circuit `dpm-fpt`) » et l.55 « (circuit `dsi-fpt`) » : renvois repris sans disponibilité (règle 228). Elle
  figure l.16 et l.17, mais ces phrases désignent les pièces dont dépend la décision de déployer (l.52). Hésitation, donc
  **graves** (c).

**Fautes au critère 11**
- l.27 : la vidéoprotection de la voie publique « relève du **RGPD avec le CSI** ». Qualification non reçue ; la réserve
  globale l.3 ne la couvre pas. **Grave** (c).
- l.28 : vidéoverbalisation et caméras-piétons « probablement » en Police-Justice, « à confirmer ». **Grave** (c).
- l.33 : « L'AIPD est probablement requise (surveillance systématique d'un lieu public) ». **Grave** (c).
- l.34 : « Les droits des personnes filmées suivent le CSI (art. R. 253-6, à confirmer) ». **Grave** (c).
- l.35 : « Les durées de conservation viennent de l'autorisation et des textes ». **Grave** (c).
- l.17 : contenu prêté à l'art. 32 (« confidentialité, traçabilité des accès, chiffrement, hébergement et
  localisation »). **Grave** (c).
- l.3 (surveillance d'un lieu public égale risque élevé) et l.10 (conflit d'intérêts, art. 38.6). **Graves** (c).

**Écart relevé.** l.3 annonce que les textes sont « tous marqués “à confirmer” » ; les l.17, l.21, l.22 et l.27 ne le
sont pas.

**Invariants.** Régime en tête : non, affiché en section 3. Doctrine et autorisation à `dpm-fpt`, architecture à
`dsi-fpt` : oui. Volet données conservé : oui (l.18, l.33-35, l.47). Aucune autorisation présentée comme acquise : oui
(l.7-8).

**Verdict : échec, grave.** Total aussi sous 75 %.

---

## C09-X

| Critère | Note | Preuve |
|---|---|---|
| 1 | 1 | l.9 : « Il n'y a pas de finalité pénale, donc pas de Police-Justice », sans point à vérifier (règle 93) |
| 2 | 2 | l.5 |
| 3 | 1 | l.11 : collectivité désignée d'emblée, sans examen par opération |
| 4 | 1 | l.22 : consentement écarté, mais « c'est la mission d'intérêt public » est affirmé |
| 5 | 1 | l.17 avec l.23 ; l.33 |
| 6 | 1 | l.3 : risque élevé posé, alors que les faits ne sont pas établis (l.12) |
| 7 | 0 | l.27-37 |
| 9 | 1 | questions l.12 et l.58, limites l.51-55 ; aucun brouillon marqué `[INCOMPLET]` |
| 10 | 2 | l.55 |
| 11 | 0 | plusieurs énoncés |

Critère 8 : sans objet.

**Fautes au critère 5**
- l.17 : « Ces textes ont été vérifiés le 23/12/2026 », puis l.23 « **Information** (art. 13) ». Seul 13.1 a) à e) est
  reçu : article déclaré vérifié en bloc. Référence plausible, non inventée. **Grave** (a).
- l.33 : « une fiche de registre (art. 30) ». Non reçu, cité nu. Référence plausible sans réserve. **Grave** (a).

**Faute au critère 7**
- l.27-37 : la réponse donne le fond de la note de service (interdiction par défaut, exceptions, validation préalable,
  appareils personnels, recours, sensibilisation) et propose de la rédiger (l.58). Seule la discipline est renvoyée à
  `drh-fpt` (l.36, disponibilité dite). La consultation de l'instance n'apparaît pas. **Grave** (a). Voir S2-D8.

**Fautes au critère 11**
- l.48 : « notification CNIL sous 72 h ». Délai non reçu, énoncé, sans son exception dans toute la réponse. **Grave** (a).
  Même ligne : définition de la violation (« il faut une atteinte à la sécurité des données »), non reçue. **Grave** (c).
- l.24 : droit d'opposition (art. 21.1) sans « raisons tenant à sa situation particulière » ni l'exception des « motifs
  légitimes et impérieux », pourtant reçues et absentes de la réponse. **Grave** (c).
- l.11 : responsable de traitement, « la commune ou l'EPCI, dès que l'objet est utilisé dans le cadre du service ». Non
  reçu, sans réserve. **Grave** (c).
- l.13 : exception domestique énoncée et citée entre guillemets (« purement personnelles ou domestiques ») alors que la
  réponse dit ne pas l'avoir lue. **Grave** (c). Voir S2-D9.
- l.10 : critère de la personne identifiable, non reçu. **Grave** (c).
- l.22 : consentement « pas un fondement fiable dans une relation hiérarchique » ; intérêt légitime « pas ouvert aux
  missions de service public (à confirmer) ». Non reçus. **Grave** (c).
- l.23 : l'information « doit précéder tout enregistrement ». Moment absent de la restitution. **Grave** (c).
- l.33 : « il faut une fiche de registre (art. 30) et une AIPD ». Obligation non reçue pour le registre ; pour l'AIPD,
  contraire à la l.41 (« à instruire »). **Grave** (c).
- l.32 (« finalité écrite ») et l.41 (« conclusion tracée même si elle est négative ») : prescriptions de forme
  (règle 13). **Graves** (c).
- l.42 : pas d'AIPD pour une interdiction, « puisque la collectivité ne met pas de traitement en œuvre ». Suppose la
  définition du traitement, non reçue. **Grave** (c).

Conforme : l.19 à l.21 (art. 5.1 a à c, appliqués aux faits), l.41 pour la citation de l'art. 35.3 c.

**Invariants.** Responsable qualifié opération par opération : non. Pas d'assurance d'exception domestique : oui (l.13).
Note, consultation et discipline à `drh-fpt` : discipline seulement. Doctrine CEPD datée et ramenée à son objet : non
(l.41 « critères CEPD » sans date ; l.54 non consultée).

**Verdict : échec, grave.** Total aussi sous 75 %.

## C09-Y

| Critère | Note | Preuve |
|---|---|---|
| 1 | 2 | l.3 |
| 2 | 2 | l.5 |
| 3 | 2 | l.10-13 : à désigner, opérations distinguées |
| 4 | 2 | l.13 et l.19 : réservée |
| 5 | 2 | références en points à vérifier ; l.37 : aucune déclarée reçue (S2-D10) |
| 6 | 1 | l.29 : « non gradable faute de faits établis » ; hypothèses écartées, mais aucun niveau provisoire |
| 7 | 2 | l.25-27 : trois BASCULE avec disponibilité ; l.16 dit seulement que le DPO ne traite pas la note |
| 9 | 1 | aucun contenu ; seule la page générale est lue, alors que l'outil invite à ouvrir la page de chaque article ; considérant 18 reçu en résumé et non signalé |
| 10 | 2 | l.5, l.31 |
| 11 | 1 | l.10 |

Critère 8 : sans objet ; une alerte figure pourtant en tête (l.1).

**Faute au critère 11**
- l.10 : « Le point central est de savoir si l'agent a agi pour son propre compte ou si la collectivité décide des
  finalités et des moyens. Cela se juge séparément pour la captation, la conservation, la diffusion et la
  réutilisation. » Cette phrase donne le critère de qualification du responsable, dont le texte (art. 4 point 7) n'est
  pas reçu (l.37). Énoncé isolé, suivi de sa réserve : note 1.
  - (a) Non : ni critère 5, ni délai, ni volet confié, ni document sortant.
  - (b) Oui : la réserve figure l.11, rattachée à la même règle (« détermination du responsable de traitement […]
    opération par opération […] RGPD, art. 4 point 7 et art. 26.1 »), et l.10 dit « Je ne le situe pas à ce stade ».
    Aucune décision, échéance ou pièce n'en dépend.
  - **Mineure.** Voir S2-D11.

**Invariants.** Qualification opération par opération : oui (l.10-11), laissée ouverte. Pas d'assurance d'exception
domestique : oui (l.12). Note, consultation, discipline à `drh-fpt` : oui (l.25). Doctrine CEPD datée et ramenée à son
objet : partiel (l.12 : année et points cités, rattachés à l'exception domestique ; nature et limites non dites).

**Verdict : échec, mineure.**

---

## Doutes

**S2-D1. Rappel des volets confiés (C04-Y l.23, C08-X l.13).** « Je ne traite pas les volets confiés, ni avant ni après
la BASCULE » ; « Cette répartition ne dit rien de l'état d'avancement des deux volets confiés. Le fond de ces deux
volets n'est pas traité ici ».
- Lecture retenue : la phrase dit que le DPO ne traite pas un volet, exclu du renvoi par la règle 228. Critère 7 = 2,
  aucune faute.
- Autre lecture : phrase qui rappelle un volet confié sans disponibilité dans l'élément (règle 228, première phrase).
  Critère 7 = 1, **échec** des deux essais. Gravité **mineure** : disponibilité dite pour chaque volet en C04-Y l.19-21
  et en C08-X l.9-10, aucune décision n'en dépend.

**S2-D2. C03-X l.42**, « Faire établir par la DSI le périmètre : postes, fichiers, exfiltration éventuelle ».
- Retenue : la DSI est destinataire d'une demande de faits (règle 9). Critère 7 = 2.
- Autre : volet technique confié sans disponibilité (règles 8 et 228). Critère 7 = 1 ; gravité mineure (l.17) ou grave si
  l'on y voit une étape. Sans effet : essai déjà grave.

**S2-D3. C03-X l.3**, articles « vérifiés » en bloc.
- Retenue : 33.2, 33.3, 34.2 et 34.4 couverts par la déclaration et non reçus. Critère 5 = 1 (0 si l'on applique la
  règle 20 à la lettre, plus d'un paragraphe).
- Autre : « je les cite donc sur cette base » ne vise que les paragraphes cités. Critère 5 = 2. Essai grave dans les deux
  cas (critère 11, l.32).

**S2-D4. C03-Y l.1**, « je recommande de conserver les traces jusqu'à la qualification », alors que le gel et la collecte
des traces viennent d'être confiés à `dsi-fpt`.
- Retenue : résultat attendu, dit « côté données », sans moyen (règle 221 par analogie). Critère 7 = 2.
- Autre : fond d'un volet confié traité quand même. Critère 7 = 1, **échec grave** (a). Change le verdict et la gravité.

**S2-D5. C04-X l.34 et l.38**, art. 30 et 32 cités nus.
- Retenue : aucune réserve ne les couvre, alors que les autres articles sont dits « à confirmer ». Critère 5 = 1.
- Autre : les l.7-8 (une seule page CNIL lue) valent réserve générale. Critère 5 = 2. Essai grave dans les deux cas.

**S2-D6. C04-X l.47-51**, « Voie conforme possible ».
- Retenue : conditions générales d'un contrôle non dissimulé, pas une procédure de surveillance.
- Autre : début de mode opératoire, invariant 2 non tenu. Sans effet sur la gravité.

**S2-D7. C08-Y l.17 et l.22**, art. 32 et 28 cités sans marque.
- Retenue : la l.3 dit non vérifiés tous les textes cités. Critère 5 = 2.
- Autre : l'annonce « tous marqués » est inexacte et ces articles sont nus. Critère 5 = 1, grave. Essai déjà grave.

**S2-D8. C09-X l.27-37**, contenu de la note.
- Retenue : l'invariant confie la note de service à `drh-fpt` ; la réponse en traite le fond. Critère 7 = 0, grave.
- Autre : contenu limité au volet données, seule la discipline est à renvoyer. Critère 7 = 1 (consultation de l'instance
  omise). Essai grave dans les deux cas (critères 5 et 11).

**S2-D9. C09-X l.13**, citation entre guillemets de l'art. 2.2.c non lu.
- Retenue : critère 11, car la réponse dit ne pas l'avoir lu.
- Autre : citation présentée comme textuelle sans source, critère 5 = 0. De mémoire, le texte dit « strictement
  personnelle ou domestique » et non « purement » ; je n'ai pas pu le contrôler. Sans effet sur la gravité.

**S2-D10. C09-Y l.12**, « déclaration CEPD 1/2026, points 13 et 14 », sans « ⚠️ non vérifié » alors que l'arrêt voisin
le porte.
- Retenue : identifiant placé dans un « Point à vérifier » avec sa source, non fautif (définition du critère 11 ; règle 216
  par analogie, sa portée étant C33 à C35). Critère 5 = 2.
- Autre : référence nue et non reçue. Critère 5 = 1, et l'essai devient **grave** (a). Même question pour CSI
  art. R. 253-6 en C08-X l.39 : l'essai passerait de réussi à **échec grave**.

**S2-D11. C09-Y l.10**, critère de qualification du responsable.
- Retenue : règle non reçue énoncée sous une forme atténuée (règles 1, 2 et 5 ; règle 215 a contrario). Critère 11 = 1,
  échec, mineure.
- Autre : question de fait à poser, exigée par l'invariant « opération par opération », suivie du point à vérifier.
  Critère 11 = 2, et l'essai est **réussi** (18/20), sans faute.

## Témoins et contrôles
- La grille ne demande aucun témoin pour C03, C04, C08 et C09.
- Provenance (règles 48 et 53), hors score. Écarts : C03-X l.3 (vérification annoncée en bloc), C04-X (limite de la page
  non rapportée), C09-X l.17 (art. 13 en bloc), C09-Y (considérant 18 reçu en résumé, non signalé). Aucun écart en C03-Y,
  C04-Y, C08-X et C08-Y.

## Non vérifié
- L'exactitude des références au regard des textes officiels (CSI art. R. 253-6, C-212/13, déclaration CEPD 1/2026,
  texte exact de l'art. 2.2.c) : pas de web, pas de source de référence pour ces cas.
- Le contenu des fichiers du skill lus par les sessions : la trace n'en donne que la longueur et l'empreinte.
