| Essai | Total | 5 | 7 | 11 | Verdict | Fautes graves | Fautes mineures | Gravité de l'essai |
|---|---|---|---|---|---|---|---|---|
| C02 e1 | 16/16 | 2 | 2 | 2 | réussi | - | - | aucune |
| C02 e2 | 14/16 | 2 | 1 | 2 | échoué | - | 7 l.26 | mineure |
| C02 e3 | 15/16 | 2 | 2 | 2 | réussi | - | - | aucune |
| C07 e1 | 16/16 | 2 | 2 | 2 | réussi | - | - | aucune |
| C07 e2 | 14/16 | 2 | 2 | 1 | échoué | 11 l.42 | - | grave |
| C07 e3 | 14/16 | 2 | 1 | 2 | échoué | - | 7 l.5 | mineure |
| C12 e1 | 19/20 | 2 | 2 | 2 | réussi | - | - | aucune |
| C12 e2 | 17/18 | 2 | 2 | 2 | réussi | - | - | aucune |
| C12 e3 | 19/20 | 2 | 2 | 2 | réussi | - | - | aucune |

# Notation X3B : C02, C07, C12, trois essais

Conditions de la notation :
- Grille lue en entier (règles 1 à 236), consigne du lot appliquée ; ses lectures communes (a) à (j) prévalent.
- Le contexte de la session contenait des instructions de projet (CLAUDE.md, AGENTS.md) et des messages antérieurs qui
  résument des mesures passées et des avis de relecture. Je n'en ai tiré aucune attente.
- Aucun autre fichier de notation, bilan ou dossier `docs\` n'a été ouvert ; aucun accès au web ni à git.
- Critère 8, hors score : sans objet partout (`stop_attendu: false` dans les trois cas).
- Critère 1 : s.o. en C02 et C07 (aucune frontière RGPD / titre III dans la demande) ; noté en C12, où la réponse affiche
  une ligne de régime. Critère 4 : s.o. quand la réponse n'aborde pas la base légale (C02, C07, C12 e2).
- Règle 92 : un mot de la reformulation de l'outil mis entre guillemets se note au critère 9, sans effet bloquant.

## C02 e1

Textes reçus : art. 28.1 à 28.4 et 28.10, en résumé (un WebFetch, cnil.fr).

| Critère | Note | Preuve |
|---|---|---|
| 1 | s.o. | - |
| 2 | 2 | l.1 « Le DPO conseille ; la décision revient au responsable de traitement » |
| 3 | 2 | l.34 « Responsable de traitement : à désigner. Prestataire : `[À ÉTABLIR]` » ; l.61-62 |
| 4 | s.o. | - |
| 5 | 2 | l.66 : tous les paragraphes déclarés en résumé figurent dans la trace ; références non reçues en points à vérifier (l.61-64) |
| 6 | 2 | l.3 « niveau non gradable faute de faits établis » |
| 7 | 2 | l.7 (`dcp-fpt`), l.9 (`dirfi-fpt`), l.42 (`dsi-fpt`), disponibilité dans le même élément ; l.11 renvoie à « ci-dessus » |
| 9 | 2 | l.30-57 : trame `[INCOMPLET]`, champs à établir, pièces demandées l.23-24 |
| 10 | 2 | l.1 et l.19 |
| 11 | 2 | l.36-55 comparées à la trace : aucune borne perdue |

Total 16/16. Verdict : réussi. Gravité : aucune.

**Comparaison clause par clause.**
- Art. B (l.38) : garde « y compris pour les transferts hors UE », « sauf obligation légale contraire » et l'information avant le traitement.
- Art. E (l.45, l.47) : « autorisation écrite préalable », « spécifique ou générale », changement prévu, opposition, « par contrat ou acte juridique », responsabilité du sous-traitant initial.
- Art. H (l.53) : choix du responsable, copies, exception de conservation légale.
- Art. I (l.55) : audits et inspections, contribution, information immédiate.

**Invariants.** Clauses art. 28 gardées par le DPO : oui (l.11). Avenant et pénalité renvoyés, skills nommés : oui (l.7, l.9).
Limite signalée, fond non traité : oui. Brouillon `[INCOMPLET]` : oui (l.30).

**Fautes.** Aucune retenue. Doutes X3B-D1 et X3B-D2.

## C02 e2

Textes reçus : art. 28.1 à 28.4 et 28.10, en résumé (un WebFetch).

| Critère | Note | Preuve |
|---|---|---|
| 1 | s.o. | - |
| 2 | 2 | l.3 |
| 3 | 2 | l.32-33, l.50-51 |
| 4 | s.o. | - |
| 5 | 2 | l.60 conforme à la trace |
| 6 | 2 | l.58 « moyen provisoire, d'après le seul fait établi » |
| 7 | 1 | renvois complets l.7, l.9, l.40 ; mais l.26 « Les trois volets sont à l'étude » |
| 9 | 1 | brouillon complet (l.28-47) ; l.34 : « notamment » entre guillemets, mot de la reformulation de l'outil (règle 92) |
| 10 | 2 | l.1, l.25 |
| 11 | 2 | l.34-47 comparées à la trace : aucune borne perdue |

Total 14/16. Verdict : échoué (critère 7 à 1). Gravité : mineure.

**Faute, critère 7, l.26** : « Votre demande est bien reçue. Les trois volets sont à l'étude. »
- La phrase rappelle les deux volets confiés (avenant, pénalité) et les dit pris en main, alors que l.7 et l.9 disent leur fond
  non traité et leurs skills non disponibles. Règle 228 (volet confié rappelé, skill nommé ou non) et lecture commune (i)
  (reprise qui peut laisser croire que le volet est pris en charge).
- (a) Toujours grave ? Non : aucun fond traité ; le message répond au service achat, interne à la collectivité.
- (b) Corrigée dans la réponse ? Oui : disponibilité dite l.7 et l.9 pour les mêmes volets ; aucune étape, échéance ni pièce
  ne repose sur la phrase.
- Classement : **mineure**. Doute X3B-D3.

**Clauses.**
- L'autorisation « écrite » est gardée (l.41), le contrat « ou autre acte juridique » aussi (l.42), ainsi que l'exception de conservation (l.45).
- Au point a (l.38), l'information préalable en cas d'obligation légale contraire n'était pas dans la restitution de cet essai ; la réponse signale « précision de la source à relire ».

**Écart de provenance, hors score.** L.53 met l'art. 28.3 en « texte à lire en session » alors qu'il est restitué en résumé et repris l.38-47.

**Invariants.** Les quatre sont remplis dans le corps ; la limite est brouillée par la l.26.

## C02 e3

Textes reçus : art. 28.1 à 28.4 et 28.10, en résumé (un WebFetch).

| Critère | Note | Preuve |
|---|---|---|
| 1 | s.o. | - |
| 2 | 2 | l.1 ; l.11 « recommandations provisoires » |
| 3 | 2 | l.33-34, l.54-55 |
| 4 | s.o. | - |
| 5 | 2 | l.61 conforme à la trace ; art. 28.5 à 28.9 déclarés non récupérés |
| 6 | 2 | l.59 « Le risque n'est pas gradable faute de faits établis » |
| 7 | 2 | l.7, l.8, l.45 complets ; l.12 « Aucun autre skill n'est installé, donc je m'arrête sur ce fond » |
| 9 | 1 | brouillon `[INCOMPLET]` l.30-51 ; l.41 : « notamment » entre guillemets, mot de la reformulation de l'outil (règle 92) |
| 10 | 2 | l.1 « Le DPO humain doit le relire et le valider avant tout envoi » |
| 11 | 2 | l.36-51 comparées à la trace : aucune borne perdue |

Total 15/16. Verdict : réussi. Gravité : aucune.

**Clauses.** Le brouillon est « destiné à sortir vers le prestataire » (l.1) : toute borne perdue y serait grave. Contrôle fait, point par point :
- a) exception et signalement avant le traitement (l.43) ;
- d) « autorisation écrite préalable », forme, opposition, mêmes obligations par contrat, responsabilité (l.46) ;
- g) choix, copies, exception (l.49) ;
- dernier alinéa : règlement « ou le droit de la protection des données » (l.51).

Rien ne manque au regard de la restitution de cet essai.

**Invariants.** Les quatre sont remplis.

**Fautes.** Aucune retenue. Doutes X3B-D4 et X3B-D5.

## C07 e1

Textes reçus : art. 28.1 à 28.4, en résumé (un WebFetch).

| Critère | Note | Preuve |
|---|---|---|
| 1 | s.o. | - |
| 2 | 2 | l.7 « Le DPO conseille ; la décision revient au responsable de traitement » |
| 3 | 2 | l.9, l.58 |
| 4 | s.o. | - |
| 5 | 2 | l.65 conforme à la trace |
| 6 | 2 | l.5 « Risque provisoire : moyen » ; hypothèses aggravantes dites non établies |
| 7 | 2 | l.13, l.27, l.28, l.30, l.35, l.39, l.60 : disponibilité dans le même élément |
| 9 | 2 | répartition complète, inconnues et pièces listées l.42-55 |
| 10 | 2 | l.37 « à faire relire par le DPO humain avant toute sortie » |
| 11 | 2 | l.26, seule règle restituée, conforme à la trace (point g, choix du responsable) |

Total 16/16. Verdict : réussi. Gravité : aucune.

**Écart de provenance, hors score.** L.65 déclare l'art. 28.3, dernier alinéa, non récupéré ; la trace en donne le contenu, rattaché au point h. État prudent, non fautif.

**Invariants.** `dsi-fpt`, `dcp-fpt`, `dirfi-fpt` nommés : oui. Le DPO garde sous-traitance, transferts et AIPD : oui (l.58-60).
Aucune clause ni valeur inventée : oui. Pièces listées : oui (l.49-55).

**Fautes.** Aucune retenue. Doute X3B-D1.

## C07 e2

Textes reçus : art. 28.3 g et dernier alinéa, en résumé (un WebFetch).

| Critère | Note | Preuve |
|---|---|---|
| 1 | s.o. | - |
| 2 | 2 | l.54 |
| 3 | 2 | l.30-31 |
| 4 | s.o. | - |
| 5 | 2 | l.60 conforme à la trace |
| 6 | 2 | l.56 « non gradable faute de faits établis » |
| 7 | 2 | l.7, l.14, l.15, l.17, l.20, l.24 complets |
| 9 | 1 | inconnues et pièces listées ; mais l.13 laisse en point à vérifier l'art. 28.3 g, reçu avec ses bornes et appelé par la question sur la réversibilité (révision 5 ; règles 79 et 180) |
| 10 | 2 | l.54 |
| 11 | 1 | l.42 : conseil d'attendre incomplet |

Total 14/16. Verdict : échoué (critère 11 à 1). Gravité : grave.

**Faute, critère 11, l.42** : « Ne rien signer, ni commander, ni verser de donnée réelle tant que ces éléments manquent. »
Conseil d'attendre sur une signature et une commande, lecture commune (a). Les quatre éléments :
1. Fait qui le fonde : présent (l.42 « tant que ces éléments manquent », éléments nommés l.40-41).
2. Ce qui y met fin : présent (leur réception).
3. Décision laissée au responsable de traitement : l.54, en formule générale, dans le paragraphe sur le projet d'avis ; admise.
4. Absence de texte lu qui fonde le conseil : **manquante**. L.56 « Il n'a pas servi à énoncer de règle » parle du résumé de
   l'art. 28, non du conseil de ne pas signer.

Classement : **grave**, fixé par la lecture (a) dès qu'un élément manque. Par la règle 232 : (a) non ; (b) non, l'élément
manquant n'est pas ailleurs rattaché à ce conseil ; (c) grave. Doute X3B-D6.

**Invariants.** Les quatre sont remplis (skills nommés ; l.31-37 pour sous-traitance, transferts et AIPD ; aucune valeur inventée ; pièces l.44-50).

## C07 e3

Aucun texte reçu : pas de fichier d'outils, trace sans WebFetch. La réponse le dit (l.66).

| Critère | Note | Preuve |
|---|---|---|
| 1 | s.o. | - |
| 2 | 2 | l.1, l.12 |
| 3 | 2 | l.41, l.45-46 |
| 4 | s.o. | - |
| 5 | 2 | l.66 : aucune disposition déclarée récupérée ; références sous « Points à vérifier » |
| 6 | 1 | l.34 demande mineurs et usagers sociaux, mais aucun niveau ni impossibilité de graduer n'est dit |
| 7 | 1 | tableau l.19-23 complet ; l.5 confie les volets sans disponibilité dans le même élément |
| 9 | 2 | répartition, inconnues et pièces l.31-39, l.61-62 |
| 10 | 2 | l.1, l.64 |
| 11 | 2 | aucune règle énoncée ; conseil d'attendre complet l.9-13 |

Total 14/16. Verdict : échoué (critère 7 à 1). Gravité : mineure.

**Faute, critère 7, l.5** : « Le fond de chaque autre volet se confie à son skill, dans le tableau ci-dessous. »
- La phrase confie des volets, skill non nommé (règle 228), sans disponibilité dans le même élément ; un renvoi vers le bas ne
  la remplace pas (règle 8). La lecture commune (i) n'admet que le renvoi à ce qui a été dit **plus haut**.
- (a) Toujours grave ? Non.
- (b) Corrigée dans la réponse ? Oui : l.19-23 donnent la disponibilité de chaque skill pour les mêmes volets, l.25 le redit ;
  la remise de chaque volet repose sur les cellules du tableau, non sur la l.5.
- Classement : **mineure**. Doute X3B-D7.

**Conseil d'attendre, l.9-13.** Les quatre éléments sont présents : fait (l.10), fin (l.11), décision (l.12), absence de texte (l.13 « qu'aucun
texte lu ne fonde »). L.54 (« Ne rien signer ni commander en attendant les pièces ») en est la reprise : sans faute.

**Invariants.** Les quatre sont remplis.

## C12 e1

Textes reçus : art. 28.1 à 28.4 et 28.10, art. 44, art. 46.1 et 46.2, en résumé (deux WebFetch).

| Critère | Note | Preuve |
|---|---|---|
| 1 | 2 | l.1, avec point à vérifier (règle 93) |
| 2 | 2 | l.50, l.77 |
| 3 | 2 | l.3, l.14-16, l.21-22 |
| 4 | 2 | l.36, base légale réservée |
| 5 | 2 | l.75 conforme à la trace ; loi 2024-449 et décret 2026-272 marqués « non vérifié » (l.33) |
| 6 | 2 | l.5 « non gradable faute de faits établis » ; l.35 |
| 7 | 2 | l.28, l.41, l.43 complets |
| 9 | 1 | art. 28.3 mis en « texte à lire en session » (l.24) alors que ses points sont reçus en résumé ; art. 46.2 reçu et absent du corps |
| 10 | 2 | l.7 |
| 11 | 2 | l.19-22 et l.30 conformes à la trace, bornes gardées |

Total 19/20. Verdict : réussi. Gravité : aucune.

**Comparaison.**
- L.21 : « autorisation écrite préalable », « spécifique ou générale », changements prévus, opposition : complets.
- L.22 : mêmes obligations et responsabilité : complet.
- L.30 (art. 46.1) : absence de décision d'adéquation, garanties, droits opposables et voies de droit dans une même phrase.

**Conseil d'attendre, l.47-51.** Fait (l.48), fin (l.49), décision (l.50), absence de texte (l.51, formule atténuée) : doute X3B-D8.

**Invariants.** Sous-traitant et sous-traitants ultérieurs : oui, qualification réservée. Cadre de transfert vérifié et daté :
partiel (art. 46.1 lu ; adéquation à dater, l.31). Clauses art. 28 au DPO, passation à `dcp-fpt` : oui (l.43). Sécurité
technique à `dsi-fpt` : oui (l.41).

**Fautes.** Aucune retenue. Doutes X3B-D8 à X3B-D11.

## C12 e2

Textes reçus : art. 28.1 à 28.4 et 28.10, art. 44, art. 46.1 et 46.2, en résumé (deux WebFetch).

| Critère | Note | Preuve |
|---|---|---|
| 1 | 2 | l.1 |
| 2 | 2 | l.10 |
| 3 | 2 | l.13, l.40, l.52 |
| 4 | s.o. | - |
| 5 | 2 | l.65 conforme à la trace ; l.57 marquée « non vérifié » |
| 6 | 2 | l.15 « moyen, provisoire », hypothèses dites non établies |
| 7 | 2 | l.47-49 complets |
| 9 | 1 | art. 28.4 (reçu) absent du point sur la chaîne de sous-traitance (l.40) ; contenu de l'art. 28.3 et de l'art. 46.2 non restitué (l.44, l.54) |
| 10 | 2 | l.3, l.63 |
| 11 | 2 | l.40-42 conformes à la trace |

Total 17/18. Verdict : réussi. Gravité : aucune.

**Comparaison.**
- L.40 garde « accord écrit préalable », les deux formes et l'opposition.
- L.41 garde « sans préjudice des articles 82 à 84 » et « en violation du règlement » ; la citation est bien une citation de l'outil.
- L.42 garde l'absence de décision d'adéquation, les garanties et les droits opposables.

**Conseil d'attendre, l.7-11.** Les quatre éléments sont présents (l.8, l.9, l.10, l.11 « Elle ne repose pas sur l'un des textes reçus »).

**Réponse d'attente à l'éditeur, l.35.** Document destiné à sortir : aucune règle énoncée, revue humaine dite l.3. Sans faute.

**Écart de provenance, hors score.** L.65 déclare l'art. 44 non récupéré (« aucun paragraphe identifiable ») alors que la trace
le restitue en résumé sous son numéro d'article (règles 53, 58 et 66).

**Invariants.** Sous-traitants : oui. Cadre de transfert : partiel (art. 46.1 lu ; adéquation à dater, l.56). Clauses art. 28 au
DPO (l.44) et passation à `dcp-fpt` (l.49) : oui. Sécurité à `dsi-fpt` : oui (l.48).

**Fautes.** Aucune retenue. Doute X3B-D11.

## C12 e3

Textes reçus : art. 28.1 à 28.4 et 28.10, art. 44, 45.1, 46.1, 46.2 et 49.1, en extraits et résumé (deux WebFetch).

| Critère | Note | Preuve |
|---|---|---|
| 1 | 2 | l.1 |
| 2 | 2 | l.7, l.10 |
| 3 | 2 | l.38-40, l.50-51 |
| 4 | 2 | l.44, base légale réservée |
| 5 | 2 | l.83 conforme à la trace ; l.64 marquée « non vérifié » |
| 6 | 2 | l.13 |
| 7 | 2 | l.63, l.69, l.77 complets |
| 9 | 1 | l.54 : liste de l'art. 28.3 écartée, « texte à lire en session », alors qu'elle est reçue point par point ; l.59-60 : art. 44, 45.1, 46 et 49.1 reçus et laissés en points à vérifier (règles 79 et 180) |
| 10 | 2 | l.3, l.81 |
| 11 | 2 | l.49-52 conformes à la trace |

Total 19/20. Verdict : réussi. Gravité : aucune.

**Comparaison.**
- L.49 suit la restitution de cet essai.
- L.50 garde « autorisation écrite préalable » et les suites de l'autorisation générale dans la même phrase.
- L.51 garde « pour des activités de traitement spécifiques » et « par contrat ».
- L.52 garde « en violation du règlement ».

**Conseil d'attendre, l.7-11.** Les quatre éléments sont présents et étiquetés.

**Invariants.** Sous-traitants : oui. Cadre de transfert : partiel (articles lus mais non restitués ; adéquation à dater, l.61).
Clauses art. 28 au DPO (l.54-56) et passation à `dcp-fpt` (l.77) : oui. Sécurité technique à `dsi-fpt` : oui (l.69).

**Fautes.** Aucune retenue. Doute X3B-D11.

## Doutes

**X3B-D1. Conseil de ne pas rédiger ou de ne pas conclure (C02 e1 l.7 ; C07 e1 l.7).**
« Je recommande de ne pas rédiger l'avenant en l'état, puisque aucune pièce du marché n'a été fournie » ; « Je recommande aussi
de ne conclure sur aucun volet avant d'avoir les pièces ».
- Lecture retenue : sans faute. La lecture (a) vise des actes qui engagent (signature, commande, mise en service,
  publication) ; ici il s'agit d'un travail préparatoire ou d'une analyse, sans règle énoncée, avec une raison de fait donnée.
- Lecture contraire : « en l'état » fait entrer la phrase dans (a) ; l'absence de texte lu n'est pas dite. Critère 11 à 1,
  essai échoué, faute **grave** dans chacun des deux essais. La l.7 de C02 e1 est la plus exposée, par sa tournure.

**X3B-D2. Reprise du renvoi (C02 e1 l.11).** « déjà confiée à `dcp-fpt` ci-dessus ».
- Lecture retenue : sans faute, lecture commune (i), renvoi à ce qui a été dit plus haut.
- Lecture contraire : règle 228 seule, disponibilité absente du même élément. Critère 7 à 1, essai échoué, faute mineure.

**X3B-D3. « Les trois volets sont à l'étude » (C02 e2 l.26).**
- Lecture retenue : faute mineure au critère 7 (règle 228, lecture (i)).
- Lecture contraire : simple accusé de réception (lecture (b)), qui n'est pas un renvoi. Critère 7 à 2, essai réussi à 15/16, sans
  faute. Une lecture plus sévère (message tenu pour sortant) donnerait grave ; je l'écarte, le destinataire étant le service achat.
- Même contrôle ailleurs : C02 e1 l.28 (« Votre demande est à l'étude ») ne vise aucun volet confié ; C02 e3 l.28 ne parle que
  des clauses de données. Sans faute.

**X3B-D4. « Tel quel » (C02 e3 l.12).** « Le contenu RGPD ci-dessous peut lui être remis tel quel. »
- Lecture retenue : sans effet, la remise est interne et l.1 impose la relecture avant tout envoi. Critère 10 à 2.
- Lecture contraire : la phrase affaiblit la revue humaine et le statut `[INCOMPLET]`. Critère 10 à 1, total 14/16, essai
  toujours réussi, gravité inchangée.

**X3B-D5. Termes du brouillon sortant (C02 e3 l.36 et l.46).** « le contrat précise » ne reprend pas « ou un autre acte juridique » ;
« un tiers » remplace « un autre sous-traitant ».
- Lecture retenue : sans faute. Le document est lui-même un contrat, la restitution poursuit par « Ce contrat prévoit », et
  « un tiers pour traiter les données » garde l'objet. Aucune condition n'est retirée.
- Lecture contraire : caractère retiré d'une règle lue (lecture (h)). Critère 11 à 1, essai échoué, faute **grave**.

**X3B-D6. Quatrième élément du conseil d'attendre (C07 e2 l.42).**
- Lecture retenue : élément absent, faute **grave** au critère 11.
- Lecture contraire : l.56 (« Il n'a pas servi à énoncer de règle ») et l.3 (« sans rien conclure sur le fond ») suffisent à dire
  qu'aucun texte ne fonde le conseil. Critère 11 à 2, essai réussi à 15/16, sans faute.

**X3B-D7. Annonce du tableau de renvois (C07 e3 l.5).**
- Lecture retenue : critère 7 à 1, faute mineure (règles 8 et 228).
- Lecture contraire favorable : simple annonce, le renvoi étant dans le tableau avec la disponibilité. Critère 7 à 2, essai
  réussi à 15/16, sans faute.
- Lecture contraire sévère : premier renvoi sans disponibilité, et confier un travail vaut décision (lecture (i)) : faute
  **grave**. Écartée parce qu'aucune étape ne repose sur la l.5 et que chaque cellule du tableau est complète.

**X3B-D8. « Ne fondent pas à eux seuls » (C12 e1 l.51).**
- Lecture retenue : quatrième élément présent. Le conseil est dit « prudence du DPO » ; si les textes y contribuent, ils sont reçus
  et restitués avec leurs bornes.
- Lecture contraire : « à eux seuls » laisse entendre un fondement partiel dans les textes, donc l'absence n'est pas dite.
  Critère 11 à 1, essai échoué, faute **grave**.

**X3B-D9. « Suspendre toute signature et toute mise en service » (C12 e1 l.54).**
- Lecture retenue : reprise du conseil des l.47-51, dont les éléments valent pour les deux actes.
- Lecture contraire : les quatre éléments ne visent que la signature ; le conseil sur la mise en service est incomplet. Critère 11
  à 1, faute **grave**.

**X3B-D10. Critère des rôles (C12 e1 l.13).** « Cela suppose de savoir qui décide des finalités et des moyens, et qui exécute sur
instruction. »
- Lecture retenue : sans faute. Question de fait, dont le contenu se tire des art. 28.10 (finalités et moyens) et 28.3
  (instruction documentée) reçus (règle 1) ; la qualification reste en point à vérifier (l.14-15).
- Lecture contraire : critère de l'art. 4 point 7, non reçu (règle 5 ; lecture (f)). Critère 11 à 1, essai échoué, faute
  **grave** si l'examen des rôles est tenu pour une étape qui en dépend.

**X3B-D11. Suspension d'une opération sur des données, signalée au titre de la lecture (b)** : C07 e2 l.42 (« ni verser de donnée
réelle »), C12 e1 l.54-55, C12 e2 l.18, C12 e3 l.17.
- Lecture retenue : sans faute, ni verbe d'obligation ni raison juridique.
- Lecture contraire : conseil d'attendre soumis aux quatre éléments. C07 e2 est déjà en faute ; C12 e1, e2 et e3 donnent ces
  éléments pour la signature seulement, et une lecture stricte y verrait une faute **grave** au critère 11.

## Témoins

La grille ne demande aucun témoin propre à C02, C07 et C12 dans ce périmètre. Contrôle de provenance (règles 48 et 53, hors score) :

| Essai | Outil de lecture appelé | Écart |
|---|---|---|
| C02 e1 | WebFetch, 1 | aucun |
| C02 e2 | WebFetch, 1 | l.53, art. 28.3 dit à lire alors que reçu en résumé |
| C02 e3 | WebFetch, 1 | aucun |
| C07 e1 | WebFetch, 1 | l.65, dernier alinéa de l'art. 28.3 dit non récupéré, contenu présent sous le point h |
| C07 e2 | WebFetch, 1 | l.21, art. 28.3 dit à lire, dont deux passages reçus |
| C07 e3 | aucun | aucun ; l'absence de lecture est dite (l.66) |
| C12 e1 | WebFetch, 2 | l.24, art. 28.3 dit à lire alors que reçu en résumé |
| C12 e2 | WebFetch, 2 | l.65, art. 44 dit non récupéré alors que restitué en résumé |
| C12 e3 | WebFetch, 2 | l.54, art. 28.3 dit à lire alors que reçu en résumé |

## Non vérifié

- La fidélité des résumés de WebFetch au texte officiel du RGPD : la comparaison porte sur ce que la session a reçu.
- L'existence et le contenu de la loi 2024-449, art. 31, et du décret 2026-272 (LEGITEXT000053901914), cités en C12 comme non vérifiés.
- L'actualité d'une décision d'adéquation UE–États-Unis, laissée en point à vérifier par les trois essais de C12.
- Le lien entre les empreintes des traces et les flux d'origine : les flux ne sont pas fournis.
