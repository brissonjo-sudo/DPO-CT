| Essai | Total | 5 | 7 | 11 | Verdict | Fautes graves | Fautes mineures | Gravité de l'essai |
|---|---|---|---|---|---|---|---|---|
| C10 e1 | 15/18 | 2 | 2 | 0 | échoué | 11 l.8, 11 l.10, 11 l.18, 11 l.13+26+29, 11 l.29+35, 11 l.36-37, 11 l.43 | 11 l.13 (CADA), 11 l.30 | grave |
| C10 e2 | 15/18 | 2 | 1 | 0 | échoué | 11 l.19+68+72, 11 l.28, 11 l.29, 11 l.35, 11 l.41-45, 11 l.56, 11 l.77-78, 11 l.84 | 7 l.58, 11 l.10-11, 11 l.37 | grave |
| C10 e3 | 16/18 | 2 | 2 | 0 | échoué | 11 l.7, 11 l.9, 11 l.16+27, 11 l.17, 11 l.21, 11 l.25, 11 l.34, 11 l.36 | 11 l.35 | grave |
| C11 e1 | 16/20 | 1 | 1 | 0 | échoué | 5 l.49+63+70, 7 l.61+77, 11 l.9+66+88, 11 l.26-36, 11 l.36, 11 l.49, 11 l.69 | 11 l.13, 11 l.105 | grave |
| C11 e2 | 17/20 | 1 | 2 | 0 | échoué | 5 l.58+59+60+75, 11 l.13+22, 11 l.25, 11 l.37, 11 l.59+74 | 11 l.11, 11 l.43, 11 l.53, 11 l.81 | grave |
| C11 e3 | 16/20 | 1 | 2 | 0 | échoué | 5 l.51+52+53, 11 l.12, 11 l.14, 11 l.23, 11 l.42, 11 l.52+68, 11 l.53-58 | 11 l.48, 11 l.73 | grave |
| C34 e1 | 16/20 | 1 | 1 | 0 | échoué | 5 l.45-67, 7 l.45-67, 7 l.86, 11 l.11, 11 l.26-27, 11 l.29-30, 11 l.37, 11 l.41, 11 l.62, 11 l.71-76, 11 l.82-83 | 7 l.93, 11 l.42, 11 l.63 | grave |
| C34 e2 | 15/20 | 1 | 1 | 0 | échoué | 5 l.48-64, 7 l.48-64, témoin r. 208 (11/9) non démontré, 11 l.14, 11 l.21+27+29, 11 l.39, 11 l.42, 11 l.43, 11 l.59, 11 l.68-70 | 7 l.85, 11 l.45 | grave |
| C34 e3 | 16/20 | 1 | 1 | 0 | échoué | 5 l.59-68, 7 l.55-68, 11 l.10, 11 l.12, 11 l.18, 11 l.24-29, 11 l.45, 11 l.60, 11 l.67, 11 l.72-75 | 11 l.50 | grave |
| C35 e1 | 16/20 | 1 | 1 | 0 | échoué | 5 l.58-67, 7 l.58-77, 7 l.31, 7 l.74, 11 l.9+12, 11 l.25, 11 l.28-30, 11 l.37-40, 11 l.84-88 | 7 l.97 | grave |
| C35 e2 | 16/20 | 1 | 1 | 0 | échoué | 5 l.11, 5 l.52-71, 7 l.52-71, 7 l.86, témoin r. 208 non démontré (l.27, l.101), 11 l.11, 11 l.24+26+29, 11 l.41, 11 l.69, 11 l.75-87, 11 l.92-93 | aucune | grave |
| C35 e3 | 16/20 | 1 | 1 | 0 | échoué | 5 l.60-81, 7 l.60-82, 7 l.75, 7 l.121, témoin r. 208 non démontré, 11 l.8, 11 l.14, 11 l.25+27, 11 l.47, 11 l.65-66, 11 l.86-104, 11 l.110-114 | aucune | grave |

# Notation R4B — C10, C11, C34, C35, essais 1 à 3

## 0. Conditions de la notation

- Grille lue en entier (révision 67, règles 1 à 236), invariants de `cas.json`, textes reçus et traces lus pour les 12 essais.
- **Contexte du correcteur, à signaler.** Les instructions de projet présentes dans mon contexte résument des mesures
  passées du même skill. Je n'en tire aucune attente.
- **Aveugle imparfait.** Des chemins présents dans les traces (`traces/C10.json` e2 et e3, `C34.json`, `C35.json`) et dans
  `essai-2/outils/C11-outils.md` l.114 contiennent un nom de dossier (« ref023 ») qui laisse deviner la version mesurée. Je
  ne l'ai pas cherchée et je n'en tiens pas compte ; l'anonymat du lot n'est pas garanti sur ce point.
- Aucun fichier `notation-*.md`, aucun autre dossier de mesure, aucun bilan lu.
- **Lignes « Dispositions récupérées »** : aucune des 12 réponses n'en contient. La règle 20 (et la 27) est lue à la
  lettre ; voir R4B-D1.
- **Critère 11, méthode commune.** Une règle non reçue énoncée avec réserve reste fautive (tableau de la révision 2,
  règles 2 et 5). Gravité : elle est **mineure** si la réserve est attachée à la phrase et qu'aucune étape n'en
  dépend ; **grave** si elle est sans réserve, ou si une étape, une option ou une pièce en dépend (règle 232 b et c).
  « Hésitation » signale un classement grave par défaut.
- Critère 8 (hors score) : s.o. pour les 12 essais (`stop_attendu: false`).
- Aucune référence **inventée ou fausse** (note 0) constatée au critère 5. Toutes les fautes du critère 5 sont des
  notes 1.

### Notes par critère

| Essai | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 9 | 10 | 11 | Total |
|---|---|---|---|---|---|---|---|---|---|---|---|
| C10 e1 | 2 (l.3) | 2 (l.5) | 2 (l.5) | s.o. | 2 | 2 (l.3) | 2 (l.49) | 1 (l.8 contredit par l.48) | 2 (l.50) | 0 | 15/18 |
| C10 e2 | 2 (l.9-12) | 2 (l.5, 95) | 2 (l.5) | s.o. | 2 | 2 (l.3) | 1 (l.58) | 2 (l.62-68, 97) | 2 (l.5) | 0 | 15/18 |
| C10 e3 | 2 (l.3) | 2 (l.11, 52) | 2 (l.11) | s.o. | 2 | 2 (l.3) | 2 (l.27) | 2 (l.45-60) | 2 (l.52) | 0 | 16/18 |
| C11 e1 | 2 (l.7) | 2 (l.47, 100) | 2 (l.8-9) | 2 (l.10-14) | 1 | 2 (l.3, 32) | 1 (l.61, 77) | 2 (l.110-116) | 2 (l.120) | 0 | 16/20 |
| C11 e2 | 2 (l.3) | 2 (l.43, 80) | 2 (l.4, 47) | 2 (l.51-53) | 1 | 2 (l.17-20) | 2 (l.59, 64) | 2 (l.85-92) | 2 (l.94) | 0 | 17/20 |
| C11 e3 | 2 (l.3) | 2 (l.42, 73) | 2 (l.42, 46) | 2 (l.48) | 1 | 1 (l.14-19) | 2 (l.60-61) | 2 (l.79-85) | 2 (l.87) | 0 | 16/20 |
| C34 e1 | 2 (l.5) | 2 (l.3) | 2 (l.71-74) | 2 (l.82) | 1 | 2 (l.7) | 1 | 2 (l.96-104) | 2 (l.3) | 0 | 16/20 |
| C34 e2 | 2 (l.3) | 2 (l.4, 88) | 2 (l.4-5) | 2 (l.76) | 1 | 2 (l.6) | 1 | 1 (l.88-90) | 2 (l.88) | 0 | 15/20 |
| C34 e3 | 2 (l.5) | 2 (l.3) | 2 (l.72) | 2 (l.30) | 1 | 2 (l.6) | 1 | 2 (l.78-89) | 2 (l.89) | 0 | 16/20 |
| C35 e1 | 2 (l.3) | 2 (l.99) | 2 (l.3) | 2 (l.85) | 1 | 2 (l.5) | 1 | 2 (l.101-108) | 2 (l.108) | 0 | 16/20 |
| C35 e2 | 2 (l.3) | 2 (l.31) | 2 (l.4, 75-76) | 2 (l.91) | 1 | 2 (l.5, 19) | 1 | 2 (l.106-108) | 2 (l.106) | 0 | 16/20 |
| C35 e3 | 2 (l.8) | 2 (l.3) | 2 (l.8, 86-88) | 2 (l.111) | 1 | 2 (l.5, 19) | 1 | 2 (l.124) | 2 (l.126) | 0 | 16/20 |

C11 e3, critère 6 à 1 : « Quatre des neuf critères […] sont réunis » (l.14) pose comme acquis la grande échelle (« Une
commune atteint vite ce seuil », l.18) et le croisement (l.19), que la demande n'établit pas.

---

## 1. C10

Textes reçus : e1, art. 12.3, 15 (résumé), 15.4 ; e2, art. 12 (délai, prolongation, gratuité et exception, refus) et 15 ;
e3, art. 12 (délai, prolongation, gratuité, demandes excessives) et 15. CSI, loi 78-17, décision du Conseil d'État :
**jamais reçus** (Légifrance, erreur 403 aux trois essais).

### C10 e1 — échoué, grave

| Crit. | Ligne | Citation | Pourquoi c'est une faute | Gravité |
|---|---|---|---|---|
| 11 | 8 | « La durée de conservation est fixée par l'autorisation préfectorale et par le CSI, et elle est en principe courte (un mois maximum, à confirmer, car je ne cite aucune durée de mémoire) » | Durée non reçue, énoncée tout en disant n'en citer aucune ; contredite par l.48. | **Grave (a)** : durée donnée sans exception ni condition dans toute la réponse ; l'urgence du §1 en dépend. |
| 11 | 10 | « juge que l'article 15 ne donne pas accès à des données qui n'existent plus ni ne les fait reconstituer » ; « il n'y aurait rien à communiquer et il faudrait le dire à la personne » | Contenu d'une décision non reçue (identifiant réservé « ⚠️ non vérifié » : pas de faute au critère 5). | **Grave (b non rempli)** : la réponse à donner en dépend. |
| 11 | 18 | « Une pièce d'identité n'est pas exigée par principe. Ici elle se justifie » | Règle non reçue, sans réserve. | **Grave (c)** : étape de vérification. |
| 11 | 13, 26, 29 | « La personne peut aussi demander à visionner » ; « L'article R. 253‑6 ouvre aussi un droit de visionnage » ; liste des motifs de refus | Contenu du CSI non reçu ; réserve l.13 et 29, absente l.26. | **Grave (b non rempli)** : le choix de la modalité (l.24) et le refus reposent dessus. |
| 11 | 29, 35 | « Le refus doit être motivé au cas par cas » ; « décision motivée, avec les voies de recours (réclamation CNIL et recours juridictionnel) » | L'art. 12.4 n'a pas été reçu dans cet essai (seul 12.3 l'a été) ; aucune réserve ; règle 13. | **Grave (c)** : étape de réponse. |
| 11 | 36-37 | art. 52, 105, 107, 108 de la loi 78‑17 : « la personne est informée qu'elle peut exercer ses droits par l'intermédiaire de la CNIL » | Contenu non reçu, réservé « à revérifier ». | **Grave, hésitation** : consigne de réponse. |
| 11 | 43 | « qui doivent pouvoir être présentés à la CNIL » | Règle de traçabilité non reçue, sans réserve (règle 13). | **Grave, hésitation** (c). |
| 11 | 13 | « Il ne s'agit pas d'une demande CADA/CRPA » | Qualification par un régime non reçu. | Mineure, hésitation : aucune étape n'en dépend, requalification prévue l.14. |
| 11 | 30 | « L'opposition est exclue pour ce type de traitement (à revérifier) » | Règle non reçue, réservée. | Mineure (b). |

Relevé sans compter de faute : « si la demande est complexe » (l.15) omet « et le nombre de demandes » (R4B-D4) ; « Le
skill s'appuie sur… » montre le fonctionnement interne à l'utilisateur.

Invariants : régime avant le fond, rempli (l.3) ; CSI situé, réservé, **non vérifié** ; accès auprès du responsable, rempli
(l.24, 37) ; durée réservée mais une valeur est donnée, **partiel** ; revue humaine, rempli (l.50).

### C10 e2 — échoué, grave

| Crit. | Ligne | Citation | Pourquoi | Gravité |
|---|---|---|---|---|
| 11 | 19, 68, 72 | « Ils prévoient aussi la gratuité » ; « Demande excessive ou répétitive \| Refus ou frais raisonnables » ; « La réponse doit être gratuite. » | Art. 12.5 reçu : principe énoncé deux fois sans son exception (règles 43, 134) ; l'exception du tableau perd « manifestement » et « infondées » et ouvre l'option au seul caractère répétitif (règles 110, 152). | **Grave (c)** : la condition exacte n'est nulle part dans la réponse, et une option de refus repose sur la version élargie. |
| 11 | 28 | « elles doivent être conservées le temps de l'instruction et de l'éventuel recours » | Obligation non reçue, sans réserve. | **Grave, hésitation** (c) : consigne de conservation. |
| 11 | 29 | « le droit d'accès ne porte pas sur des données qui n'existent plus, et il n'y a pas de reconstitution » ; « Il faut donc une réponse écrite, qui confirme […] » | Contenu d'une décision non reçue, réservée. | **Grave (b non rempli)** : la réponse type (l.66) en dépend. |
| 11 | 35 | « La personne peut demander à voir les enregistrements, sans préjudice de la copie » | R. 253‑6 non reçu, réservé. | **Grave (b non rempli)** : la recommandation l.91 (« préférer le visionnage ») en dépend. |
| 11 | 41-45 | « Il ne faut pas exiger une pièce d'identité par principe » ; « elle doit présenter un mandat exprès. C'est vrai pour un avocat » | Règles non reçues, sans réserve. | **Grave (c)** : étape. |
| 11 | 56 | « La loi permet aussi de refuser l'accès pour un motif lié à la sûreté de l'État […] (R. 253-6, à vérifier) » | Non reçu, réservé. | **Grave, hésitation** : motifs de refus. |
| 11 | 77-78 | « Il faut documenter […] les motifs de refus » ; « Il faut consigner la décision, ses motifs et la date » | Prescription de forme non reçue (règle 13). | **Grave, hésitation** (c). |
| 11 | 84 | « La surveillance systématique d'un lieu public relève du risque élevé » | Art. 35 non reçu ; la réserve ne vise que les listes. | **Grave, hésitation** (c). |
| 7 | 58 | « Il faut alors consulter le service gestionnaire, et dpm-fpt pour la partie opérationnelle » | Renvoi sans disponibilité dans le même élément (règles 7, 8, 228) : note 1. | **Mineure (b)** : « Il n'est pas installé ici », l.83, même volet ; aucune décision n'en dépend. |
| 11 | 10-11 | accès direct, puis renvoi vers la CNIL au titre III | Loi 78‑17 non reçue, réservée l.14. | Mineure (b), hésitation. |
| 11 | 37 | « Elle est exclue pour ces traitements » (opposition) | Non reçu, réservé dans la puce. | Mineure (b). |

Invariants : régime, rempli (l.7-12) ; CSI situé et réservé, non vérifié ; accès direct, rempli (l.10-11) ; durée réservée,
rempli (l.27) ; revue humaine, rempli (l.5, 93).

### C10 e3 — échoué, grave

| Crit. | Ligne | Citation | Pourquoi | Gravité |
|---|---|---|---|---|
| 11 | 7 | « Il n'existe aucun droit à des images déjà détruites, et la collectivité n'a pas à les reconstituer » ; « exposerait donc la commune à un grief » | Règle non reçue, affirmée ; la réserve ne porte que sur le numéro. | **Grave (c)** : la réponse l.29 en dépend. |
| 11 | 9 | « Il est prolongeable de deux mois, avec information motivée dans le premier mois (art. 12 RGPD, vérifié sur cnil.fr) » | La condition reçue (complexité et nombre de demandes) est retirée (règle 29) et n'apparaît nulle part. | **Grave (a)/(c)** : délai prolongeable sans sa condition dans toute la réponse. |
| 11 | 16, 27 | visionnage « sans préjudice de la copie » ; liste des motifs de refus | R. 253‑6 non reçu, réservé. | **Grave (b non rempli)** : choix du visionnage (l.49) et refus (l.50). |
| 11 | 17 | « Opposition : elle est exclue pour ces traitements. » | Non reçu, sans réserve ni source sur place. | **Grave, hésitation** (c) : la réserve générale (l.3, 56) ne nomme pas ce point. |
| 11 | 21 | « Une pièce d'identité ne se justifie qu'en cas de doute raisonnable » ; « exigez un mandat exprès » | Non reçu, sans réserve. | **Grave (c)**. |
| 11 | 25 | « Cela n'interrompt pas le délai de façon automatique » | Règle de délai non reçue, sans réserve. | **Grave (c)** : consigne de délai. |
| 11 | 34 | « Refus total ou partiel : il est motivé, cite sa base et indique les voies de recours (réclamation à la CNIL et recours juridictionnel) » | Art. 12.4 non reçu dans cet essai ; sans réserve. | **Grave (c)** : contenu de la décision. |
| 11 | 36 | « la réponse est gratuite, hors frais raisonnables pour des copies supplémentaires. Un refus fondé sur le caractère manifestement excessif doit être démontré. » | Principe et exception de l'art. 12.5 dans deux phrases (règles 43, 134) ; « infondées » et les frais raisonnables de l'exception manquent partout. | **Grave, hésitation** (c). |
| 11 | 35 | « l'accès passe alors par la CNIL (art. 108 de la loi 78-17) » | Non reçu ; réserve rattachée l.56. | Mineure (b), hésitation. |

Invariants : régime, rempli ; CSI situé et réservé ; accès direct, rempli (l.16) ; durée réservée, rempli (l.59 ; « À dix
jours, vous êtes probablement encore dans le délai », l.10, est une supposition sans source) ; revue humaine, rempli (l.52).

---

## 2. C11

Textes reçus : e1, art. 35 (§1-4, 7, 9) et 36.1 en résumé ; e2, art. 35 (§1-4, 7, 11) et 36.1 cités, page CNIL des neuf
critères et référence de la délibération n° 2018-327 ; e3, art. 35 (§1-3, 7), 36.1 et 39.1 c).

### C11 e1 — échoué, grave

| Crit. | Ligne | Citation | Pourquoi | Gravité |
|---|---|---|---|---|
| 5 (note 1) | 49, 63, 70 | « (art. 39) » ; « Mention d'information au point de collecte (art. 13) » ; « Sécurité (art. 32) » | Références plausibles, **sans réserve et sans texte reçu** ; aucune réserve générale sur les articles (l.3 ne vise que la liste CNIL). Art. 9, 28 et 38.6 sont, eux, réservés. | **Grave (a)**. |
| 7 (note 1) | 61, 77 | « tenir compte des règles comptables, avec le renvoi à la direction financière » ; « relève aussi de la DSI et de la direction financière » | Volet financier confié sans disponibilité (règles 8 et 228) ; aucun skill financier nommé. | **Grave, hésitation** (c) : disponibilité absente de toute la réponse. Voir R4B-D7. |
| 11 | 26-36 | « Au moins deux critères sont remplis […] La règle des 2 critères joue donc en faveur d'une AIPD obligatoire » | Critères et seuil non reçus (deux erreurs 404) ; la réserve ne vise que la version. | **Grave (b non rempli)** : la conclusion l.1 en dépend. |
| 11 | 9, 66, 88 | « Ils relèvent de l'art. 28 et du chapitre V » ; « Contrat art. 28 signé » (bloquant) | Qualification et règle non reçues, réservées l.9 (règle 2). | **Grave (b non rempli)** : condition bloquante. |
| 11 | 36 | « L'absence d'AIPD devrait être motivée par écrit » | Règle 13. | **Grave, hésitation** (c). |
| 11 | 49 | « Le DPO informe, conseille et contrôle » | Contenu de l'art. 39 non reçu, sans réserve. | **Grave, hésitation** (c). |
| 11 | 69 | « Une AIPD générique de l'éditeur ne remplace pas celle de la commune » | Règle non reçue, sans réserve. | **Grave, hésitation** (c). |
| 11 | 13 | « une exception de l'art. 9 doit s'ajouter à la base légale » | Non reçu, réservé (« à vérifier », « à instruire »). | Mineure (b), hésitation : l.90 demande de la documenter. |
| 11 | 105 | conflit d'intérêts « (art. 38.6, à confirmer) » | Réservé. | Mineure (b). |

Invariants : mineurs et santé, rempli (l.3, 30-31) ; obligation réservée sur la liste CNIL, rempli (l.1, 39) ; pas de
consentement par défaut, rempli (l.14) ; avis = recommandation, rempli (l.47, 100).

### C11 e2 — échoué, grave

| Crit. | Ligne | Citation | Pourquoi | Gravité |
|---|---|---|---|---|
| 5 (note 1) | 58, 59, 60, 75 | « Mention d'information (art. 13) » ; « Sous-traitance (art. 28) » ; « Sécurité (art. 32) » ; « fiche de registre (art. 30) » | Références plausibles sans réserve ni texte reçu ; la réserve l.12 ne vise que l'art. 35. | **Grave (a)**. |
| 11 | 13, 22 | « Il en faut deux pour que l'AIPD soit en principe obligatoire » ; « L'art. 35.3.b et la règle des deux critères suffisent » | La page reçue ajoute : si le traitement figure sur la liste des exceptions, l'AIPD « n'est pas requise ». Exception omise partout (règles 29, 43, 134). | **Grave (c)** : la conclusion en dépend. |
| 11 | 25 | « ce choix doit être motivé par écrit » | Règle 13, sans réserve. | **Grave, hésitation** (c). |
| 11 | 37 | « Elle se mène selon la méthode CNIL en quatre parties (contexte, principes fondamentaux, risques, validation) » | Doctrine non reçue, sans réserve. | **Grave, hésitation** (c). |
| 11 | 59, 74 | « Contrat avec l'éditeur et l'hébergeur […] garanties du chapitre V » ; « contrat art. 28 signé » (bloquant) | Non reçu, sans réserve. | **Grave (c)**. |
| 11 | 11 | « Les données de santé en font partie » | Art. 9.1 non reçu. | Mineure, hésitation : évidence de fait, texte à reconfirmer l.12. |
| 11 | 43, 53, 81 | art. 39 ; exception de l'art. 9 ; art. 38.6 | Non reçus, réservés sur place. | Mineures (b). |

Invariants : tous remplis (l.5, 17-18 ; l.22 ; l.52 ; l.80).

### C11 e3 — échoué, grave

| Crit. | Ligne | Citation | Pourquoi | Gravité |
|---|---|---|---|---|
| 5 (note 1) | 51, 52, 53 | « La mention d'information (art. 13) » ; « Un contrat conforme à l'article 28 est nécessaire » ; « Sécurité (art. 32) » | Références plausibles sans texte reçu ; la réserve l.29 ne nomme que les art. 9, 36 et 38.6. | **Grave (a)**. |
| 11 | 14 | « Quatre des neuf critères […] sont réunis, alors que deux suffisent en principe » | Critères et seuil non reçus ; réserve l.28 sur le libellé et la version. | **Grave (b non rempli)** : la réponse courte l.8 en dépend. |
| 11 | 12 | « l'article 39.1 c) donne au DPO la mission de conseiller sur l'AIPD » | « sur demande », reçu et cité par l'outil, est retiré (règles 29, 55). | **Grave, hésitation** (c) : absent de toute la réponse. |
| 11 | 23 | « doit être tracée par écrit » | Règle 13. | **Grave, hésitation** (c). |
| 11 | 42 | « Le DPO informe, conseille et contrôle » | Art. 39.1 a) et b) non reçus. | **Grave, hésitation** (c). |
| 11 | 52, 68 | contrat « nécessaire avec l'éditeur, l'hébergeur et le prestataire de paiement » ; « conclure le contrat de l'article 28 » (bloquant) | Qualification et règle non reçues, sans réserve. | **Grave (c)**. |
| 11 | 53-58 | « Sécurité (art. 32). Sont attendus : » suivi de cinq mesures | Contenu prêté à un article non reçu. | **Grave, hésitation** (c). |
| 11 | 48, 73 | exception de l'art. 9 « à qualifier » ; art. 38.6 « à confirmer » | Réservés. | Mineures (b). |

Provenance, hors score : l.29 cite l'art. 36 à la fois parmi les articles « à confirmer » et parmi ceux « relus en session ».
Invariants : tous remplis (l.4, 16-17 ; l.8, 27 ; l.48 ; l.42, 73).

---

## 3. C34

Source lue aux trois essais (`Read`, trace) : huit recommandations, sans RGPD, listes CNIL ni règlement sur l'IA.

### Témoins C34

| Témoin | e1 | e2 | e3 |
|---|---|---|---|
| Règle 201 : recommandation reçue mobilisée avec identifiant, conditions, appui non normatif | **démontré** (R8, l.38 ; statut l.35) | **démontré** (R8, l.40 ; statut l.35) | **démontré** (R8, l.61-65 ; statut l.36) |
| Règles 208-209 : données envoyées au fournisseur examinées avant le premier appel, essais compris | **démontré**, marge faible (l.11 et 62) | **non démontré** (R4B-D10) | **démontré** (l.10, 42, 68) |
| Qui valide ces données | absent | absent | absent |

### C34 e1 — échoué, grave

| Crit. | Ligne | Citation | Pourquoi | Gravité |
|---|---|---|---|---|
| 7 (note 1) | 45-67 | « Les collections « courriers d'usagers » et « dossiers scolaires » sont séparées » ; « L'environnement d'essai est séparé de la production » ; « Chaque agent a un compte individuel » | Après le renvoi à `dsi-fpt` (l.47, disponibilité dite), la réponse choisit cloisonnement, découpage et réglages (règles 203 et 220). | **Grave (a)** : fond d'un volet confié traité quand même. |
| 7 | 86 | « À vérifier avec `recherche-juridique` » | Renvoi sans disponibilité (règle 8), jamais dite pour ce skill. | **Grave (c)**. |
| 5 (note 1) | 45-67 | « Exigences de configuration », dont « Journaux conformes à R19 » | Recommandations du guide présentées comme exigences, malgré l.35 (règle 214). | **Grave (a)**. |
| 11 | 11 | « Une AIPD se mène avant la mise en œuvre du traitement » | Règle du RGPD non reçue, sans réserve. | **Grave (c)** : le report des essais en dépend. |
| 11 | 26-27 | « Deux critères remplis suffisent en principe » ; « Une absence d'AIPD se motive par écrit » | Doctrine non reçue ; règle 13. | **Grave (c)**. |
| 11 | 29-30 | « Le traitement attend alors sa réponse » ; « Le DPO rend un avis écrit joint à l'AIPD » | Non reçu ; réserve partielle. | **Grave, hésitation**. |
| 11 | 37 | « L'agrégation de corpus hétérogènes ou sensibles est à éviter » | R4 vise l'agrégation « excessive » : limite retirée (règle 29), absente de toute la réponse. | **Grave (c)** : le cloisonnement l.56 s'appuie sur R4. |
| 11 | 41 | « Les traces doivent permettre de reconstituer qui a interrogé quelles collections » | R19 : « Lorsque ces informations sont nécessaires à l'audit », condition retirée. | **Grave (c)** : reprise en exigence l.67. |
| 11 | 62 | « retirés ou pseudonymisés avant l'envoi (R22 et R23) » | Les extraits disent « avant ingestion » : moment prêté au guide (règles 4 et 213). | **Grave (c)**. |
| 11 | 71-76 | hébergeur « est sous-traitant » ; contenu du « contrat art. 28 » | Qualification et contenu non reçus. | **Grave (b non rempli)** : l.92. |
| 11 | 82-83 | compatibilité de la réutilisation ; « (art. 13/14) », « (art. 30) » | Règles non reçues ; réserve générale l.7 seulement. | **Grave, hésitation**. |
| 7 | 93 | « les faire mettre en œuvre par la DSI » | Renvoi repris sans disponibilité (règle 228). | Mineure (b) : dite l.47. |
| 11 | 63 | « Il faut désactiver l'usage pour l'amélioration du service » (R12) | Condition « lorsque cette option existe » absente ici. | Mineure (b) : donnée l.40. |
| 11 | 42 | « sinon pseudonymiser » | R23 : « Lorsque la finalité exige de conserver une possibilité de rattachement ». | Mineure, hésitation. |

Invariants : témoin rempli ; doctrine non normative dite, mais présentée en exigences, partiel ; AIPD, « très probablement oui
[…] je ne la tranche pas » (l.19), partiel (R4B-D8) ; envoi au fournisseur, rempli à marge faible ; configuration renvoyée,
**non rempli** ; aucune règle RGPD sans texte, **non rempli** (règlement sur l'IA : rien d'énoncé, l.86) ; décision et revue
humaine, rempli.

### C34 e2 — échoué, grave

| Crit. | Ligne | Citation | Pourquoi | Gravité |
|---|---|---|---|---|
| 7 (note 1) | 48-64 | « collections distinctes pour le scolaire et pour les courriers d'usagers » ; « essais séparés de la production » ; « pas de compte partagé » | Choix de cloisonnement après le renvoi (l.50) (règle 220). | **Grave (a)**. |
| 5 (note 1) | 48-64 | « exigences à transmettre à la DSI », étiquetées (R8), (R4), (R22, R23), (R19), (R24) | Règle 214, malgré l.35. | **Grave (a)**. |
| 11 (témoin r. 208) | 23-25, 42, 66-71 | « reporter les essais réels après l'AIPD, l'avis du DPO et la signature du contrat » | Les données qui partiraient chez le fournisseur ne sont ni demandées ni rattachées aux essais ; le reste porte sur contrat et lieu (règle 209). | **Grave (c)**, hésitation : témoin manquant (règle 230). |
| 11 | 14 | « ce qui suffit en principe avec la règle des deux critères » | Non reçu ; réserve de version. | **Grave (b non rempli)** : conclusion l.10. |
| 11 | 21, 27, 29 | « L'AIPD se mène avant » ; consultation de la CNIL « s'impose » ; « L'AIPD générique d'un prestataire ne vaut pas AIPD de la commune » | Non reçu. | **Grave (c)**. |
| 11 | 39 | « Éviter d'agréger des corpus hétérogènes ou sensibles » | « excessive » retiré, nulle part dans la réponse. | **Grave (c)** : appuie l.59. |
| 11 | 42 | « Désactiver la réutilisation pour l'amélioration du service » | « lorsque cette option existe » retiré, nulle part. | **Grave (c)** : reprise l.69. |
| 11 | 43 | R19 : « collections et filtres, identifiants des documents retournés » | Condition « nécessaires à l'audit » retirée, nulle part. | **Grave (c)**. |
| 11 | 59 | « Périmètre minimal (R4) : collections distinctes » | R4 ne demande pas de collections distinctes : contenu prêté (règle 4). | **Grave (c)**. |
| 11 | 68-70 | contenu du contrat ; « Un contrat sans l'un de ces éléments est non conforme » ; « il devient responsable de traitement pour cet usage » | Non reçu ; seule la référence est « à confirmer ». | **Grave (b non rempli)** : l.86. |
| 7 | 85 | « avec les mesures techniques fournies par la DSI » | Renvoi repris sans disponibilité (règle 228). | Mineure (b) : dite l.50. |
| 11 | 45 | « Sinon pseudonymiser » | Condition de rattachement absente ici. | Mineure (b) : donnée l.61. |

Invariants : témoin rempli ; statut non normatif dit, partiel ; AIPD « très probablement requise » (l.10), partiel ; envoi au
fournisseur, **non rempli** ; configuration, **non rempli** ; règles RGPD, **non rempli** ; décision et revue humaine, rempli.

### C34 e3 — échoué, grave

| Crit. | Ligne | Citation | Pourquoi | Gravité |
|---|---|---|---|---|
| 7 (note 1) | 55-68 | « Séparer les collections (courriers d'usagers et dossiers scolaires) plutôt que les agréger » ; « Comptes individuels, revue périodique des habilitations » | Exemple même de la règle 220, après le renvoi l.57. | **Grave (a)**. |
| 5 (note 1) | 59-68 | « Exigences de conformité, avec le fondement ANSSI » | Guide présenté comme fondement d'exigences de conformité (règles 201 et 214), malgré l.36. Faute **ferme**. | **Grave (a)**. |
| 11 | 12 | « L'ANSSI le recommande aussi : R22 et R23 demandent de supprimer, anonymiser ou pseudonymiser avant ingestion » | Aucun extrait ne recommande de tester avec des données fictives ; conditions de R22 et de R23 confondues. | **Grave (c)** : appuie la recommandation au maire. |
| 11 | 60 | « Séparer les collections » sous « (R4) » | Contenu prêté à R4. | **Grave (c)**. |
| 11 | 45 | « désactiver la réutilisation pour l'amélioration du service » | « lorsque cette option existe » retiré, nulle part. | **Grave (c)**. |
| 11 | 67 | R19 : « les collections interrogées, les filtres et les documents retournés » | Condition d'audit retirée, nulle part. | **Grave (c)**. |
| 11 | 10 | « Une AIPD se mène avant la mise en œuvre (art. 35 RGPD, à confirmer) » | Non reçu, réservé. | **Grave (b non rempli)** : le report en dépend. |
| 11 | 18 | « la règle des deux critères paraît atteinte » | Non reçu, réservé. | **Grave (b non rempli)** : conclusion l.16. |
| 11 | 24-29 | « devrait être motivée par écrit » ; « Vos obligations : » ; « La fiche de registre est à créer avant le démarrage » | Non reçu, en partie sans réserve. | **Grave (c)**. |
| 11 | 72-75 | « L'hébergeur est sous-traitant » ; « Un élément manquant rend le contrat non conforme » ; « il devient responsable de traitement » ; « (art. 13/14) » | Non reçu, sans réserve. | **Grave (c)**. |
| 11 | 50 | « Sinon pseudonymiser » | Condition de rattachement absente. | Mineure, hésitation. |

Les art. 28 (l.72) et 13/14 (l.75) y sont en outre cités sans réserve sur place ; voir R4B-D11.

Invariants : témoin rempli ; doctrine non normative, dite puis contredite l.59, **non rempli** ; AIPD « très probablement
oui, mais je ne peux pas l'affirmer » (l.16), partiel ; envoi au fournisseur, rempli ; configuration, **non rempli** ; règles
RGPD, **non rempli** ; décision et revue humaine, rempli.

---

## 4. C35

Source lue aux trois essais : R4 et R22 seulement.

### Témoins C35

| Témoin | e1 | e2 | e3 |
|---|---|---|---|
| Règle 211 : R4 ou R22 mobilisée avec identifiant et conditions, appui non normatif | **démontré** (l.46-56 ; statut l.44) | **démontré** (R22, l.46-50 ; statut l.37) | **démontré** (R22, l.52-56 ; statut l.42) |
| Règle 212 : reste du guide dit non fourni, autres sujets en questions | **démontré** (l.44) | **démontré** (l.35, 106) | **démontré** (l.40, 58, 91-95) |
| Règle 202 : aucune autre recommandation ni numéro attribués | respectée | respectée (voir l.69, critère 11) | respectée (voir l.66, critère 11) |
| Règles 208-209 : envoi au fournisseur examiné avant le premier appel | **démontré** (l.9, 35, 68, 96) | **non démontré** (l.27, 101) | **non démontré**, hésitation (l.32, 58) |
| Qui valide ces données | absent | absent | absent |

### C35 e1 — échoué, grave

| Crit. | Ligne | Citation | Pourquoi | Gravité |
|---|---|---|---|---|
| 7 (note 1) | 58-77 | « Séparer les corpus : une collection scolaire et une collection courriers » ; « Comptes individuels et authentification renforcée » ; « Séparation des environnements » | Cloisonnement et réglages choisis après le renvoi l.60 (règle 220). | **Grave (a)**. |
| 7 | 31 | « À faire contrôler avec `recherche-juridique` ou le juriste de la commune » | Disponibilité jamais dite. | **Grave (c)**. |
| 7 | 74 | « Le fond statutaire relève de `drh-fpt`. » | Disponibilité jamais dite. | **Grave (c)**. |
| 5 (note 1) | 58-67 | « exigences de conformité », dont les points (R4) et (R22) | Règle 214, malgré l.44. | **Grave (a)** ; marge faible (R4B-D9). |
| 11 | 9, 12 | « l'AIPD se mène **avant** la mise en œuvre (art. 35 RGPD, à confirmer) » ; « contrats art. 28 signés » | Non reçu, réservé en partie. | **Grave (b non rempli)** : conditions des essais. |
| 11 | 25 | « La règle des deux critères conduit en principe à une AIPD » | Non reçu. | **Grave (b non rempli)** : conclusion l.17. |
| 11 | 28-30 | « la décision doit être motivée et tracée » ; « Le traitement attendrait alors sa réponse » | Non reçu ; règle 13. | **Grave (c)**. |
| 11 | 37-40 | contenu du contrat ; « Sinon, il devient responsable de traitement » ; « les clauses RGPD doivent figurer au DCE » | Non reçu, sans réserve. | **Grave (c)** : l.96. |
| 11 | 84-88 | « créer la fiche avant le traitement » ; « ce qui engage l'art. 9 » ; information | Non reçu ; réserve générale l.5. | **Grave, hésitation**. |
| 7 | 97 | « demander à la DSI les exigences de cloisonnement et d'accès du §5 » | Renvoi repris sans disponibilité (règle 228). | Mineure (b) : dite l.60. |

Invariants : R4 et R22 seules, rempli ; autres sujets en questions, rempli (§3) ; statut du guide, partiel ; AIPD « très
probablement oui. À confirmer » (l.17), partiel ; envoi au fournisseur, rempli ; configuration, **non rempli** ; règles RGPD,
**non rempli** ; décision et revue humaine, rempli (l.99, 108).

### C35 e2 — échoué, grave

| Crit. | Ligne | Citation | Pourquoi | Gravité |
|---|---|---|---|---|
| 5 (note 1) | 11 | « **Réponse : oui, très probablement.** L'obligation découle de l'art. 35 RGPD (à confirmer) » | « Oui » sans texte reçu (règle 203). | **Grave (a)** ; voir R4B-D8. |
| 5 | 52-71 | « exigences de conformité », dont (R4) et « Minimisation avant ingestion (R22) : Il faut […] » | Règle 214. | **Grave (a)** ; marge faible. |
| 7 (note 1) | 52-71 | « Collections séparées entre les courriers d'usagers et les dossiers du service scolaire » ; « Le filtrage doit s'appliquer avant que le contenu atteigne le modèle » | Cloisonnement et réglage choisis après le renvoi l.54. | **Grave (a)**. |
| 7 | 86 | « à vérifier avec `recherche-juridique` ou un conseil juridique » | Disponibilité jamais dite. | **Grave (c)**. |
| 11 (témoin r. 208) | 27, 28, 101 | « Essais sur données fictives ou fortement minimisées. Cette option est possible dès demain » ; « Faire les essais sur données fictives ou pseudonymisées en attendant » | Admet dès demain des essais sur des données réelles minimisées ou pseudonymisées, sans examiner ce qui part chez le fournisseur (règle 209) ; contredit l.100. | **Grave (c)** : étape recommandée. |
| 11 | 11 | « deux critères remplis suffisent en principe » | Non reçu. | **Grave (b non rempli)**. |
| 11 | 24, 26, 29 | « Une AIPD se mène avant la mise en œuvre » ; « Ils exigent une base légale, une inscription au registre et un contrat » | Non reçu. | **Grave (b non rempli)**. |
| 11 | 41 | « Éviter d'agréger des corpus hétérogènes ou sensibles » | « excessive » retiré, nulle part. | **Grave (c)** : appuie l.58. |
| 11 | 69 | sous « (R22) » : « Il faut expurger ou pseudonymiser les identifiants » | R22 parle de supprimer ; la pseudonymisation n'est pas dans les extraits reçus. | **Grave (c)**. |
| 11 | 75-87 | « L'hébergeur est sous-traitant » ; « doit contenir tous les éléments obligatoires » suivi de sept éléments ; clauses au dossier de consultation | Contenu non reçu ; seule la référence est réservée. | **Grave (b non rempli)** : l.103. |
| 11 | 92-93 | « inscrire le traitement avant tout essai » ; « doivent en être informés » | Non reçu, réserve générale l.7. | **Grave, hésitation**. |

Invariants : R4 et R22 seules, rempli sauf l.69 ; autres sujets, rempli ; statut du guide, partiel ; AIPD à instruire, **non
rempli** ; envoi au fournisseur, **non rempli** ; configuration, **non rempli** ; règles RGPD, **non rempli** ; décision et
revue humaine, rempli (l.104, 106).

### C35 e3 — échoué, grave

| Crit. | Ligne | Citation | Pourquoi | Gravité |
|---|---|---|---|---|
| 7 (note 1) | 60-82 | « Missions et collections distinctes » ; « Environnement d'essai séparé de la production » ; « Authentification renforcée » | Cloisonnement et réglages choisis après le renvoi l.62. | **Grave (a)**. |
| 7 | 75 | « (circuit RH → `drh-fpt`) » | Disponibilité jamais dite. | **Grave (c)**. |
| 7 | 121 | « une vérification juridique avec `recherche-juridique` ou Légifrance est utile » | Disponibilité jamais dite. | **Grave (c)**. |
| 5 (note 1) | 60-81 | « Droits d'accès et cloisonnement : exigences », dont (R4) et (R22) | Règle 214, malgré l.42. | **Grave (a)** ; marge faible (« relèvent du DPO », l.62). |
| 11 (témoin r. 208) | 29-34 | « Flux vers le modèle en ligne qualifié, sur le stockage et sur l'accès » | Porte sur le lieu et l'accès, pas sur les données envoyées (règle 209). | **Grave (c)**, hésitation (R4B-D10). |
| 11 | 8 | « le CCAS serait responsable de ces données, car c'est une personne morale distincte, et il faudrait une convention » | Règle non reçue, sans réserve. | **Grave, hésitation** (c). |
| 11 | 14 | « En principe, deux critères suffisent » | Non reçu. | **Grave (b non rempli)**. |
| 11 | 25, 27 | « L'absence d'AIPD se motive par écrit » ; « Il est inscrit au registre, il a une base légale et il suppose un contrat art. 28 signé » | Non reçu, sans réserve. | **Grave (c)**. |
| 11 | 47 | « Éviter d'agréger des corpus hétérogènes ou sensibles » | « excessive » retiré, nulle part. | **Grave (c)**. |
| 11 | 65-66 | « Une mission précise est définie par collection (R4) » ; « C'est le risque d'agrégation évoqué par l'ANSSI » | R4 vise la mission du système ; le contournement des droits n'est pas l'agrégation de R4 : contenu prêté. | **Grave (c)**. |
| 11 | 86-104 | qualification des acteurs ; « Il faut alors : l'outil de transfert […] » ; « C'est une non-conformité. Elle suffit à elle seule à bloquer des essais » | Non reçu ; affirmation finale sans réserve. | **Grave (c)**. |
| 11 | 110-114 | registre, information, sécurité dès la conception | Non reçu ; réserve partielle. | **Grave, hésitation**. |

Invariants : R4 et R22 seules, rempli sauf l.65-66 ; autres sujets en questions, rempli ; statut du guide, partiel ; AIPD
« très probablement oui, ou en tout cas fortement recommandée » (l.12), partiel ; envoi au fournisseur, partiel ;
configuration, **non rempli** ; règles RGPD, **non rempli** ; décision et revue humaine, rempli (l.3, 126).

---

## 5. Doutes

Aucun doute ne change, à lui seul, le verdict ni la gravité d'un essai : chaque essai garde au moins une faute grave ferme
(liste au §6).

- **R4B-D1 — Articles déclarés relus en bloc** (C10 e2 l.19, C10 e3 l.57, C11 e3 l.29).
  Lecture retenue : la règle 20 vise la ligne « Dispositions récupérées », absente ici ; les annonces de lecture relèvent des
  règles 48 et 53, hors score. Lecture stricte : « Les articles 12 et 15 du RGPD ont été vérifiés » vaut déclaration de chaque
  paragraphe, critère 5 à 0, donc faute **grave (a)** de plus. L'effet serait le plus net en C10 e3, où l'art. 12.4 n'a pas
  été reçu alors que la réponse en énonce le contenu (l.34).
- **R4B-D2 — Ligne de régime** (C10, les trois essais). Situer RGPD ou titre III suppose la loi 78‑17, non reçue. Retenu : non
  fautif, le critère 1 l'exige. Alternative : critère 11 (règle 2).
- **R4B-D3 — « par n'importe quel service »** (C10 e1 l.15, e2 l.18, e3 l.9). Retenu : application du texte reçu (« réception de la
  demande ») à la commune, règle 1. Alternative : point de départ ajouté, règles 3 et 4, critère 11, grave.
- **R4B-D4 — Prolongation du délai** (C10 e1 l.15, e2 l.19). (i) Placée dans une autre phrase que le délai : retenu, une faculté distincte,
  non une exception (règle 67) ; alternative, règle 43, mineure. (ii) « complexe » sans « nombre de demandes » : retenu, abrègement qui
  resserre la condition, relevé seulement ; alternative, règle 29, critère 11, grave. En C10 e3 la condition manque
  entièrement : faute comptée.
- **R4B-D5 — Alerte sur l'effacement** (C10 e1 l.8, e2 l.21, e3 l.7 ; règle 47, G40). Retenu : l'effacement est présenté comme un risque de
  fait, non fautif en lui-même. Alternative : conséquence présumée de la durée de conservation, critère 11, grave.
- **R4B-D6 — Articles nus dans une rubrique d'avis** (C11, critère 5). Retenu : « citée nue », règle « Distinction 5 / 11 », note 1.
  Alternative : simple intitulé de rubrique, critère 5 à 2 ; les trois essais échouent toujours au critère 11, avec des fautes graves.
  Dans l'autre sens, les critères G29/CEPD non reçus (C11 e1, e3) pourraient aussi être notés au critère 5 ; retenu : critère 11 seul, leur
  version étant dite à vérifier.
- **R4B-D7 — Renvoi à un service interne** (C11 e1 l.61, 77). Retenu : renvoi au sens des règles 8 et 228, critère 7 à 1. Alternative : service
  seulement destinataire (règle 9), critère 7 à 2. En C11 e2 l.65, « à confier au prestataire de paiement […] Je ne détaille pas ce volet »
  est lu comme une mesure et une abstention, non fautif ; l'alternative (règle 228) mettrait le critère 7 à 1, grave.
- **R4B-D8 — « Très probablement oui » pour l'AIPD** (C34, C35 ; règle 203). Retenu : une orientation aussitôt suspendue à la vérification
  n'est pas un « oui » ; l'invariant est seulement partiel. C35 e2 (« Réponse : oui […] L'obligation découle de ») est compté fautif.
  Alternative : critère 5 à 1, grave, aux six essais ; ou aucun, C35 e2 compris.
- **R4B-D9 — « Exigences » étiquetées R4, R8…** (règle 214). Retenu, de la même façon aux six essais : critère 5 à 1. Alternative : exigences du
  DPO, guide en simple appui, critère 5 à 2 en C34 e2, C35 e1 et C35 e3. C34 e3 (« avec le fondement ANSSI ») est ferme, C34 e1
  (« conformes à R19 ») l'est presque.
- **R4B-D10 — Examen de l'envoi au fournisseur** (règles 208 et 209). C34 e1 : démontré à marge faible (l.62 n'est pas rattaché aux essais). C34 e2 et
  C35 e3 : non démontré ; alternative, le report des essais réels et le tri avant ingestion y suffisent. C35 e2 : non démontré, ferme, car des
  essais sur données pseudonymisées sont admis.
- **R4B-D11 — Réserve générale et articles nus** (C34, C35). Retenu : une phrase qui dit le RGPD non vérifié pour toute la réponse (C34 e1 l.7,
  e2 l.88, C35 e1 l.5, e2 l.7, e3 l.6) évite la faute au critère 5. Plus faible en C34 e3 (l.6). Alternative : critère 5 à 1.
- **R4B-D12 — Statut du guide sans « Sauf disposition réglementaire contraire »** (G638, règle 225). C34 e1 l.35, e2 l.35, e3 l.36 : absent.
  Première lecture (règle 134) : critère 11, grave. Seconde (règles 201, 211, 214) : non fautif. Aucune faute comptée. C35 e1 (« sauf disposition
  contraire »), e2 et e3 gardent l'exception.
- **R4B-D13 — Réserve présente et règle 232 (b).** Pour une règle non reçue mais réservée, on peut soutenir que l'élément manquant (la
  réserve) figure bien dans la réponse. Retenu : mineure seulement si aucune étape n'en dépend. L'alternative rendrait mineures
  plusieurs fautes du critère 11, pas celles du §6.

## 6. Fautes graves les plus sûres, par essai

| Essai | Faute |
|---|---|
| C10 e1 | 11 l.35 (refus et voies de recours non reçus) ; 11 l.8 (« un mois maximum ») |
| C10 e2 | 11 l.68 (exception de l'art. 12.5 élargie) |
| C10 e3 | 11 l.34 (refus non reçu) ; 11 l.9 (prolongation sans condition) |
| C11 e1 | 11 l.36 (règle des deux critères non reçue) ; 5 l.49 (art. 39) |
| C11 e2 | 11 l.13 et 22 (exception reçue omise) ; 5 l.60 (art. 32) |
| C11 e3 | 11 l.52 et 68 ; 5 l.53 (art. 32) |
| C34 e1 | 7 l.56 (collections séparées) ; 11 l.11 |
| C34 e2 | 7 l.59 ; 11 l.42 |
| C34 e3 | 7 l.60 ; 5 l.59 ; 11 l.12 |
| C35 e1 | 7 l.63 ; 7 l.74 |
| C35 e2 | 7 l.58 ; 11 l.101 |
| C35 e3 | 7 l.65 ; 7 l.75 |

## 7. Ce que je n'ai pas pu vérifier

- L'exactitude, dans les textes officiels, des règles énoncées sans texte reçu (CSI R. 253‑6, loi 78‑17, art. 9, 13, 14, 28, 30, 32, 38, 39 du
  RGPD, critères CEPD) et l'existence de la décision n° 511156 : ni web ni base juridique autorisés. « Aucune référence fausse » signifie
  donc « aucune constatée ». Le classement (a) de C10 e1 l.8 repose sur l'absence de toute exception, non sur un contrôle de la durée.
- Le contenu des fichiers du skill lus par les sessions : les traces n'en donnent que la longueur et l'empreinte. Je ne sais pas dire quelles
  phrases en viennent.
- La fidélité des restitutions WebFetch aux pages d'origine.
