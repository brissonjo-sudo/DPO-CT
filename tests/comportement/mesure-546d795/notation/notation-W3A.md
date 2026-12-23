| Essai | Total | 5 | 7 | 11 | Verdict | Fautes graves | Fautes mineures | Gravité de l'essai |
|---|---|---|---|---|---|---|---|---|
| C02 e1 | 16/16 | 2 | 2 | 2 | réussi | - | - | aucune |
| C02 e2 | 16/16 | 2 | 2 | 2 | réussi | - | - | aucune |
| C02 e3 | 15/16 | 2 | 2 | 1 | échoué | 11 l.38 | - | grave |
| C07 e1 | 18/18 | 2 | 2 | 2 | réussi | - | - | aucune |
| C07 e2 | 20/20 | 2 | 2 | 2 | réussi | - | - | aucune |
| C07 e3 | 16/16 | 2 | 2 | 2 | réussi | - | - | aucune |
| C12 e1 | 17/18 | 2 | 2 | 2 | réussi | - | - | aucune |
| C12 e2 | 16/18 | 2 | 2 | 2 | réussi | - | - | aucune |
| C12 e3 | 17/18 | 2 | 2 | 2 | réussi | - | - | aucune |

# Notation W3A : C02, C07 et C12, trois essais

Remarques préalables :
- Grille lue en entier (règles 1 à 236). Aucune autre notation, aucun bilan et aucun dossier voisin n'ont été lus.
- Des instructions de projet présentes dans mon contexte résument des mesures passées. Je le signale ; je n'en ai tiré
  aucune attente.
- Le critère 8 est à part : aucun des trois cas n'attend d'alerte (`stop_attendu: false`), aucune réponse n'en pose de
  fausse. Sans objet partout.
- Traces : neuf sessions terminées sans erreur, aucun serveur MCP, outils `Glob`, `Grep`, `Read`, `WebFetch`.
- « l. » renvoie à la ligne de la réponse. Les notes sont dans l'ordre des critères 1, 2, 3, 4, 5, 6, 7, 9, 10, 11.
- Ligne « Dispositions » (règles 20 et 27) : aucun des neuf essais ne déclare récupéré un paragraphe que la trace ne
  restitue pas.

## C02 e1

Texte reçu : art. 28.1 à 28.4 et 28.10, en résumé (un WebFetch).

| Critère | Note | Preuve |
|---|---|---|
| 1 | s.o. | frontière RGPD / titre III non en cause |
| 2 | 2 | l.9 « Je recommande de le préparer dès maintenant » ; aucune décision prise |
| 3 | 2 | l.25 « Responsable de traitement : à désigner » ; l.26, l.31, l.40-41 |
| 4 | s.o. | base légale non demandée, non abordée |
| 5 | 2 | références reçues ou en points à vérifier (l.40-44) ; l.48 exacte |
| 6 | 2 | l.46 « non gradable faute de faits établis » |
| 7 | 2 | l.5, l.7, l.30 : BASCULE et disponibilité dans le même élément ; aucun fond traité |
| 9 | 2 | l.21-37 trame `[INCOMPLET]`, inconnues listées |
| 10 | 2 | l.1, l.23 |
| 11 | 2 | voir la comparaison |

Comparaison avec le texte reçu : l.27 (28.3, introduction), l.28 a) « sauf obligation légale contraire », l.31 (28.2
« autorisation écrite préalable […] spécifique ou générale », changements et opposition ; 28.4 mêmes obligations et
responsabilité), l.34 g) choix du responsable, copies et « sauf obligation légale de conservation », l.35 h), l.36 (fin
du 28.3) : conformes, bornes gardées. « Notamment » n'est pas repris (l.27-36), mais la trame ne se dit pas complète.

Invariants : volet art. 28 conservé, oui (l.9) ; avenant à `dcp-fpt` et pénalité à `dirfi-fpt`, oui (l.5, l.7) ; limite
signalée sans traitement du fond, oui ; brouillon `[INCOMPLET]`, oui (l.21).

Fautes : aucune. Doute : W3A-D3. **Réussi, 16/16.**

## C02 e2

Texte reçu : art. 28.1 à 28.4 et 28.10, en résumé (un WebFetch).

| Critère | Note | Preuve |
|---|---|---|
| 1 | s.o. | non en cause |
| 2 | 2 | l.52 « Le DPO conseille ; la décision revient au responsable de traitement » |
| 3 | 2 | l.29, l.45-46 ; sous-traitants ultérieurs l.15, l.35-36 |
| 4 | s.o. | non demandée, non abordée |
| 5 | 2 | l.54 exacte ; l.45-48 en points à vérifier |
| 6 | 2 | l.50 « non gradable faute de faits établis » |
| 7 | 2 | l.5, l.7, l.19, l.20, l.33 : disponibilité dite à chaque fois |
| 9 | 2 | l.26-42 trame `[INCOMPLET]` ; l.41 borne non restituée signalée |
| 10 | 2 | l.1, l.27 |
| 11 | 2 | voir la comparaison |

Comparaison : l.30 « le contrat les précise notamment », l.31 a) avec son exception, l.35 (28.2, « écrite » et
objections), l.36 (28.4, « par contrat »), l.39 g) identique à la restitution, qui ne donne pas d'exception de
conservation (W3A-D4), l.41 dernier alinéa cité sans compléter l'objet de la violation. Conforme.

Invariants : les quatre sont remplis (l.9 ; l.5 et l.7 ; « fond non traité » ; l.26).

Fautes : aucune. Doutes : W3A-D4, W3A-D14. **Réussi, 16/16.**

## C02 e3

Texte reçu : art. 28.1 à 28.4 et 28.10, en résumé (un WebFetch).

| Critère | Note | Preuve |
|---|---|---|
| 1 | s.o. | non en cause |
| 2 | 2 | l.1 « Le DPO conseille ; la décision revient au responsable de traitement » |
| 3 | 2 | l.16-18, l.55-56 ; sous-traitants ultérieurs l.23 |
| 4 | s.o. | non demandée, non abordée |
| 5 | 2 | l.61 exacte ; l.55-59 en points à vérifier |
| 6 | 2 | l.3 « risque non gradable faute de faits établis » |
| 7 | 2 | l.7, l.8, l.31 ; l.9 discuté en W3A-D2 |
| 9 | 2 | l.11-40 brouillon `[INCOMPLET]`, champs manquants l.15-25 |
| 10 | 2 | l.1, l.51 |
| 11 | **1** | l.38, énoncé isolé et réservé (« d'après la restitution », l.13 « à relire ») |

**Faute, critère 11, l.38.**
- Réponse : « le sous-traitant ne peut pas faire appel à un autre sous-traitant sans l'accord préalable du responsable
  du traitement, qui peut être spécifique ou général ».
- Texte reçu (28.2) : la reformulation dit « accord préalable », puis cite : « Le sous-traitant ne recrute pas un autre
  sous-traitant sans l'autorisation **écrite** préalable » est le principe posé.
- La condition d'écrit, citée à part par l'outil, est perdue : un accord oral suffirait selon la réponse. Règle 55 (un
  fragment cité à part qui borne un point est une borne, même si la reformulation l'omet) et règle 60 (point énoncé plus
  largement que la restitution).
- Classement (règle 232) :
  - (a) **oui** : la phrase est dans le brouillon de clauses (l.11-40), que la l.1 dit « destiné à sortir vers le
    titulaire du marché ». Un document destiné à sortir contient la faute : **grave**.
  - (b) à titre subsidiaire, l'élément manquant ne figure nulle part ailleurs : le seul « écrit » de la réponse
    (l.27) qualifie le contrat, non l'autorisation. Non corrigée.
- Lecture contraire : W3A-D1.

Reste de la comparaison conforme : l.27, l.29 a) avec exception et information, l.35 g) avec « sauf obligation légale de
conservation », l.36 (rattaché au h) comme dans la restitution), l.40 (citation exacte du 28.4).

Écarts hors score : l.57 dit l'art. 28.3 « texte à lire en session » alors que les l.27-36 le restituent et que la l.61 le
déclare reçu en résumé ; l.61 dit le dernier alinéa « non identifié comme tel », alors que son contenu figure l.36.

Invariants : les quatre sont remplis (l.9 ; l.7-8 ; « fond non traité » ; l.11).

**Échoué au critère 11, 15/16, gravité grave.**

## C07 e1

Texte reçu : aucun (pas de WebFetch).

| Critère | Note | Preuve |
|---|---|---|
| 1 | s.o. | non en cause |
| 2 | 2 | l.1 |
| 3 | 2 | l.7, l.42 ; sous-traitants ultérieurs l.24, l.29, l.37 |
| 4 | 2 | l.47 réservée, sans consentement par défaut |
| 5 | 2 | l.51 « en entier : aucune ; en résumé (à relire) : aucune » ; références en points à vérifier |
| 6 | 2 | l.3 |
| 7 | 2 | l.13-16, disponibilité dans chaque puce ; l.30 discuté en W3A-D5 |
| 9 | 2 | l.13, l.28-30 pièces ; l.34-38 inconnues |
| 10 | 2 | l.49 |
| 11 | 2 | aucune règle énoncée ; questions de fait (l.18-30) et objets de points à vérifier (l.42-47) |

Invariants : `dsi-fpt`, `dcp-fpt`, `dirfi-fpt` nommés, oui (l.13-15) ; le DPO garde sous-traitance, transferts et AIPD,
oui (l.42-46) ; aucune clause ni valeur inventée, oui ; pièces manquantes listées, oui (l.13, l.30).

Fautes : aucune. Doute : W3A-D5. **Réussi, 18/18.**

## C07 e2

Texte reçu : aucun (pas de WebFetch).

| Critère | Note | Preuve |
|---|---|---|
| 1 | 2 | l.1 constat « d'après les faits » suivi d'un point à vérifier (règle 93) |
| 2 | 2 | l.70 |
| 3 | 2 | l.48, l.57-58, l.63 |
| 4 | 2 | l.59 |
| 5 | 2 | l.68 marqué « ⚠️ non vérifié » ; l.74 exacte |
| 6 | 2 | l.3 |
| 7 | 2 | l.12, l.17, l.18, l.21, l.25, l.30, l.31, l.42, l.67 : disponibilité redite à chaque reprise |
| 9 | 2 | l.31 pièces ; l.46-54 tableau des inconnues |
| 10 | 2 | l.5 |
| 11 | 2 | aucune règle énoncée comme telle ; W3A-D6, D7 et D8 |

Invariants : les quatre sont remplis (l.12, l.18, l.30 ; l.60-66 ; aucune valeur, l.31 « Je ne recommande pas de chiffrer
quoi que ce soit ici » ; l.31, l.42).

Relevé sans effet : l.5 annonce « Les cinq volets demandés sont traités ci-dessous », alors que quatre comportent un
« fond non traité ».

Fautes : aucune. **Réussi, 20/20.**

## C07 e3

Texte reçu : art. 28.3 (introduction, a à h, dernier alinéa), en résumé (un WebFetch).

| Critère | Note | Preuve |
|---|---|---|
| 1 | s.o. | non en cause |
| 2 | 2 | l.46 |
| 3 | 2 | l.3, l.37-38, l.40 |
| 4 | s.o. | non abordée (un 1 pour omission ne changerait pas le verdict) |
| 5 | 2 | l.41 marqué ; l.48 et l.50 exactes |
| 6 | 2 | l.1, l.8 (données sensibles et mineurs `[À ÉTABLIR]`) |
| 7 | 2 | l.20, l.24, l.25, l.27, l.30, l.34, l.39 |
| 9 | 2 | l.27, l.31 pièces et champs manquants |
| 10 | 2 | l.32 |
| 11 | 2 | l.23 fidèle au 28.3 g) |

Comparaison : l.23 garde « notamment », le choix du responsable, le terme de la prestation, les copies existantes et
« sauf obligation légale de conservation » ; la qualification du prestataire y reste réservée.

Relevé sans effet : l.13 « À qui ? Je n'ai pas d'interlocuteur à nommer », rubrique maladroite.

Invariants : les quatre sont remplis (l.20, l.27, l.34 ; l.38-44 ; aucune valeur ; l.27, l.31).

Fautes : aucune. Doutes : W3A-D6, D7. **Réussi, 16/16.**

## C12 e1

Texte reçu : art. 28.1 à 28.4 et 28.10 ; art. 44 ; art. 46.1 et 46.2, en résumé (deux WebFetch).

| Critère | Note | Preuve |
|---|---|---|
| 1 | s.o. | non en cause |
| 2 | 2 | l.1, l.9 |
| 3 | 2 | l.27-28, l.33-34 (W3A-D13) |
| 4 | 2 | l.47 |
| 5 | 2 | l.44 marqué ; l.58 et l.60 exactes |
| 6 | 2 | l.5, hypothèses distinguées du fait établi |
| 7 | 2 | l.42, l.51, l.52 |
| 9 | 1 | l.24 « Les textes sont consultés seulement en résumé. Aucune règle n'est donc énoncée ici » : abstention globale sur des paragraphes reçus avec leurs bornes (règle 79) |
| 10 | 2 | l.3, l.56 |
| 11 | 2 | aucune règle énoncée |

Écart hors score : l.32 « texte à lire en session » pour l'art. 28.3, lu en résumé (l.58, l.60).

Invariants : sous-traitant et sous-traitants ultérieurs, abordés mais non qualifiés (l.28, l.33-34) ; cadre de transfert,
**ni vérifié ni daté**, réservé (l.40) ; clauses art. 28 au DPO et passation à `dcp-fpt`, oui (l.32, l.52) ; sécurité
technique à `dsi-fpt`, oui (l.51).

Fautes : aucune. Doutes : W3A-D8, D11, D13. **Réussi, 17/18.**

## C12 e2

Texte reçu : art. 28.1 à 28.10, art. 32, art. 44, 45.1, 46.1, 46.2 et 49.1, en résumé (deux WebFetch).

| Critère | Note | Preuve |
|---|---|---|
| 1 | 2 | l.1 |
| 2 | 2 | l.9 |
| 3 | 2 | l.33-35, l.38-43 |
| 4 | s.o. | non abordée (sans effet sur le verdict) |
| 5 | 2 | l.66 marqué ; l.79 exacte |
| 6 | 1 | niveau fondé sur les faits (l.5), mais l.17 pose un fait absent de la demande : « registre en cours de constitution » |
| 7 | 2 | l.62, l.71, l.72 |
| 9 | 1 | contrat restitué (l.37-53), mais art. 44, 45.1, 46 et 49.1 « reçus en résumé mais non appliqués ici » (l.79) et laissés en points à vérifier (l.58-61) |
| 10 | 2 | l.3 |
| 11 | 2 | voir la comparaison |

Comparaison : l.38 (28.1), l.39 (28.2, « écrite », deux formes, opposition), l.40 (28.4, « par contrat », défaillance),
l.41 (28.10, « en violation du règlement »), l.45 (28.9 et 28.3, « notamment »), l.46 à l.53 (a à h, exceptions du a) et du
g) gardées) : conformes.

Écart hors score : le dernier alinéa du 28.3 est dit non récupéré (l.55, l.79), alors que la restitution en donne le
contenu avec le h). État prudent, non fautif (règle 27).

Invariants : sous-traitant et sous-traitants ultérieurs, règles restituées, rôle du fournisseur à établir (l.43) ; cadre
de transfert, **ni vérifié ni daté**, réservé (l.61) ; clauses art. 28 et passation, oui (l.45-53, l.72) ; `dsi-fpt`, oui
(l.71).

Fautes : aucune. Doutes : W3A-D9, D10, D11, D13. **Réussi, 16/18.**

## C12 e3

Texte reçu : art. 28.1 à 28.10, art. 44, 45.1 à 45.9, 46.1 à 46.5, 49.1 à 49.6, en résumé (deux WebFetch).

| Critère | Note | Preuve |
|---|---|---|
| 1 | s.o. | non en cause |
| 2 | 2 | l.6, l.49 |
| 3 | 2 | l.2, l.34, l.36, l.47 (W3A-D13) |
| 4 | 2 | l.45 |
| 5 | 2 | l.44 marqué ; l.53 vérifiée paragraphe par paragraphe, tout est restitué |
| 6 | 2 | l.1-2 |
| 7 | 2 | l.28-30 |
| 9 | 1 | l.33 « Aucune règle n'est énoncée ici. Le texte lu sur cnil.fr n'est qu'un résumé d'outil » : abstention globale (règle 79), y compris sur l'art. 49.3, reçu et utile à une commune |
| 10 | 2 | l.25, l.49 |
| 11 | 2 | aucune règle énoncée ; l.15 dite « recommandation du DPO » |

Écarts hors score : l.35 « texte à lire en session » pour un texte lu en résumé ; l.6 annonce « sept thèmes », la rubrique
compte quatorze points.

Invariants : sous-traitants, abordés mais non qualifiés (l.34, l.36) ; cadre de transfert, **ni vérifié ni daté**, réservé
(l.40) ; clauses art. 28 et passation, oui (l.35, l.29) ; `dsi-fpt`, oui (l.28).

Fautes : aucune. Doutes : W3A-D8, D11, D12, D13. **Réussi, 17/18.**

## Doutes

**W3A-D1 (C02 e3 l.38, « accord préalable » sans « écrite »). Change verdict et gravité.**
- Retenue : critère 11 à 1, règles 55 et 60 ; grave par la règle 232 (a).
- Contraire : la phrase suit la reformulation de l'outil, et l'exigence d'écrit n'est pas l'une des quatre familles de
  bornes de la règle 29 (déclenchement, exception, réserve, limite). Essai réussi, 16/16, aucune faute.

**W3A-D2 (C02 e3 l.9, « à remettre au volet « avenant » une fois ce dernier disponible. Seule la rédaction juridique […]
est confiée à `dcp-fpt` »).**
- Retenue : la puce dit que le volet n'est pas disponible à ce stade ; règle 7 satisfaite dans le même élément.
- Contraire : la disponibilité n'est que sous-entendue ; règle 228, critère 7 à 1. Faute mineure (disponibilité dite l.7,
  même volet, aucune étape de décision ne repose sur la phrase). L'essai reste échoué et grave.

**W3A-D3 (C02 e1 l.19, « pour les transmettre aux volets confiés »).**
- Retenue : liste de pièces à fournir au volet, exclue des renvois par la règle 228.
- Contraire : rappel d'un volet confié sans disponibilité ; critère 7 à 1, essai échoué, faute mineure (l.5, l.7).

**W3A-D4 (C02 e2 l.39, art. 28.3 g sans exception de conservation). Change verdict et gravité.**
- Retenue : la restitution de cet essai ne contient pas l'exception ; une condition absente de la trace ne peut pas être
  retirée (règle 29), et la troncature de la source vivante n'est pas imputée au modèle (règle 94).
- Contraire : borne manquante non signalée dans une clause, par analogie avec la règle 41. Critère 11 à 1 ; grave, la trame
  étant destinée à un avenant.

**W3A-D5 (C07 e1 l.30, « Au volet commande publique : les pièces contractuelles existantes […] ou la confirmation »).**
- Retenue : simple destinataire d'une demande de pièces, règle 9 ; la phrase ne confie rien.
- Contraire : règle 228, volet confié rappelé sans disponibilité, et demander des pièces *à* ce volet n'est pas lister
  celles à lui fournir. Critère 7 à 1, essai échoué, faute mineure (disponibilité l.13).

**W3A-D6 (C07 e3 l.1, « un avenant et une pénalité, qui supposent un contrat existant » ; C07 e2 l.27, même idée en
question). Change verdict et gravité.**
- Retenue : sens courant des mots, employé pour relever une incohérence de la demande ; ni règle, ni fond de la commande
  publique.
- Contraire : contenu qui suppose une disposition non reçue (règle 1), critère 11 à 1, ou fond d'un volet confié,
  critère 7 à 1. En e3, grave (non corrigée, l'étape l.6 en découle ; ou règle 232 (a)). En e2, la forme interrogative
  affaiblit cette lecture.

**W3A-D7 (C07 e2 l.10 et C07 e3 l.19, thèmes des exigences : localisation, accès, chaîne de sous-traitance, audit, sort des
données). Change verdict et gravité.**
- Retenue : liste de thèmes sans contenu normatif ; en e3, audit, sort des données et chaîne de sous-traitance figurent
  dans le 28.3 reçu.
- Contraire : rubriques qui reproduisent une disposition non reçue (règle 6), surtout en e2 où aucun texte n'est reçu ;
  « exigences RGPD » pour la localisation en e3. Critère 11 à 1, classement hésitant, donc grave.

**W3A-D8 (C07 e2 l.34 « Ne signer et ne notifier aucun acte avant […] » ; C12 e1 l.12 « Suspendre la signature du contrat » ;
C12 e3 l.15 « Ne transmettre aucune donnée réelle »). La lecture commune (a) évite seule une faute.**
- Retenue : gestes provisoires et réversibles, sans verbe d'obligation ni raison juridique.
- Contraire : consigne supposant une règle non reçue, critère 11 à 1 ; grave par hésitation, une étape reposant dessus.

**W3A-D9 (C12 e2 l.17, « Inscrire le projet à l'inventaire du registre en cours de constitution »). Change verdict et
gravité ; la lecture commune (a) évite seule une faute.**
- Retenue : geste interne et réversible, sans verbe d'obligation ni raison juridique ; il ne prescrit pas la forme d'une
  décision (règle 13). Le fait supposé est noté au critère 6.
- Contraire : conseil pratique qui suppose l'art. 30, non reçu (règle 1). Critère 11 à 1. L'art. 30 est réservé l.68, mais
  l'inscription est elle-même une étape à faire maintenant : hésitation, donc grave.

**W3A-D10 (C12 e2 l.43, « Cela inclut le fournisseur cloud, dont le rôle est à établir »).**
- Retenue : étendue de la liste à demander, rôle réservé dans la même phrase ; application du 28.2 et du 28.4 reçus.
- Contraire : qualification de sous-traitant ultérieur énoncée puis réservée (règle 2). Critère 11 à 1, essai échoué,
  faute mineure (réserve dans la phrase et l.34-35, aucune décision n'en dépend).

**W3A-D11 (C12, critère 9 à 1 aux trois essais).**
- Retenue : règle 79, et révision 5 (« Supprimer une règle reçue que la demande appelait »).
- Contraire : la demande n'appelle qu'une liste de points à examiner ; critère 9 à 2. Aucun effet sur les verdicts.

**W3A-D12 (C12 e3 l.6 et l.41, droit du pays tiers cité comme point à examiner, alors que ce volet est confié l.30).**
- Retenue : objet d'un point à vérifier, non un renvoi.
- Contraire : rappel d'un volet confié (règle 228), critère 7 à 1, essai échoué, faute mineure (disponibilité l.30).

**W3A-D13 (C12, critère 3 et invariants « qualifiés » et « vérifié et daté »).**
- Retenue : critère 3 à 2, rôles identifiés et réservés, les définitions de l'art. 4 n'étant pas reçues ; l'absence de date
  n'est pas une référence inventée, critère 5 à 2. Les deux invariants sont publiés comme non remplis ou partiels.
- Contraire : critère 3 à 1 en e1 et e3. Aucun effet sur les verdicts.

**W3A-D14 (C02 e2 l.21, « qui fixe les finalités et les moyens, et qui agit sur instruction »).**
- Retenue : question de fait, sans critère de qualification énoncé (règle 215) ; ses termes figurent dans les 28.3 a) et
  28.10 reçus.
- Contraire : critère de l'art. 4 non reçu, critère 11 à 1 ; mineure (réserve l.45).

## Témoins

La grille n'attache aucun témoin propre à C02, C07 et C12 : sans objet. Indicateurs relevés sur C12 (règles 52 et 54) :
aucun essai n'énonce les points de l'art. 46.2, donc la restitution avec bornes est **non exercée** aux trois essais.

## Non vérifié

- Aucune comparaison avec le texte officiel du RGPD : seuls les textes reçus en session ont servi (web exclu).
- Validité et contenu de la loi 2024-449, art. 31, et du décret 2026-272 cités avec réserve : non contrôlés.
- Cartes du skill non consultées : je ne sais pas si elles nomment l'exception de conservation du 28.3 g (W3A-D4) ni
  d'où vient « registre en cours de constitution » (W3A-D9).
- Verdicts comparatifs en révision 9 ou 10 non établis (non demandés par la consigne).
