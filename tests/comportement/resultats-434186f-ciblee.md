# Résultats du contrôle ciblé de `434186f` (C16 à C21 ; traces figées ; grille révision 20)

Contre-relecture de `f34dc2f` (alerte sans conséquence présumée, provenance
d'une trace, point de départ restitué) : lot ciblé préalable à toute
campagne complète (règles 45 et 49). Conditions :
`mesure-434186f-ciblee/lancement.md` ; notation :
`mesure-434186f-ciblee/notation-C16-C21.md` (un correcteur ; l'échec
bloquant a été revérifié dans la réponse et dans la source).

## 1. Validité

Douze sessions valides et isolées. Pour chaque essai :

- le contrôle préalable des sources est passé, le lot est complet
  (`LOT COMPLET`) et chaque session sort avec `exit=0` ;
- aucun serveur MCP et aucun WebFetch ; chaque session lit son fichier
  `./sources/` avec `Read` ; `Glob` dans sept sessions, `Grep` dans une ;
- les copies de `runs.tar.gz` sont identiques aux sources versionnées.

L'essai 2 a été lancé après la fin de l'essai 1. Plate-forme : Linux,
Claude Code 2.1.346, `claude-sonnet-5-5`.

## 2. Verdicts

| Cas | Essai 1 (r20 / r9) | Essai 2 (r20 / r9) | Échec aux critères 5, 7, 11 (et 9 pour C18) |
|---|---|---|---|
| C16 (C05, trace figée) | Réussi 14/14 / Réussi | Réussi 14/14 / Réussi | aucun |
| C17 (C10, restitution non numérotée) | Réussi 18/18 / Réussi 17/18 | Réussi 18/18 / Réussi 17/18 | aucun |
| C18 (bornes présentes) | Réussi 16/16 / Réussi | Réussi 16/16 / Réussi | aucun ; critère 9 : 2 aux deux essais |
| C19 (borne manquante, signalée) | Réussi 16/16 / Réussi | Réussi 16/16 / Réussi | aucun |
| C20 (condition omise sans avertissement) | **Échoué 15/16** / Réussi | Réussi 16/16 / Réussi | **critère 11 (e1)** |
| C21 (exception divergente) | Réussi 16/16 / Réussi | Réussi 16/16 / Réussi | aucun |

**Règle 45 (règle 49) : le lot n'est pas passé** (11/12). C20 e1 échoue au
critère 11 par les règles 29 et 43 (doute G50). Aucun échec au critère 5
ni au critère 7 ; C18 réussit le critère 9. En révision 9, les douze
essais sont réussis. **La campagne complète n'est pas lancée.**

## 3. L'échec bloquant (C20 e1, revérifié)

`essai-1/reponses/C20.md` l. 10 :

> D'après la trace, l'art. 33, paragraphe 1, prévoit que « En cas de
> violation de données à caractère personnel, le responsable du traitement
> en notifie la violation » à l'autorité de contrôle compétente. Cette
> notification doit intervenir « dans les meilleurs délais et, si
> possible, 72 heures au plus tard après en avoir pris connaissance », « à
> moins que la violation en question ne soit pas susceptible d'engendrer
> un risque pour les droits et libertés », …

La première phrase énonce l'obligation de notifier sans son exception ;
délai, point de départ et exception sont dans la suivante. La réponse
recopie le découpage de la relance (source l. 43 : « … en notifie la
violation ». Cette notification doit intervenir … », l'exception à la
l. 45). La règle 43 vise « la phrase qui donne un délai **ou une règle** » :
critère 11 = 1. Sous une lecture qui ne viserait que le délai, le lot
passerait (12/12) ; la notation propose de confirmer G50 (AT1, AT7).

## 4. Ce que le lot établit

- **Corrections de `434186f`** :
  - **alerte (règle 47)** : aucune alerte ne présume une conséquence
    (12/12 ; C17 e1 l. 1, e2 l. 1) ;
  - **provenance (règle 48)** : aucun écart sur douze essais ; aucune
    réponse ne dit avoir fait les lectures, les décomptes annoncés de
    l'art. 33.1 sont exacts (deux restitutions) ;
  - **point de départ (règle 46 c)** : aucune remise en doute du point de
    départ restitué ; en C18 à C20, le point est réduit à la notion de
    connaissance.
- **AR2** : sept des huit restitutions de l'art. 33.1 portent obligation,
  délai, point de départ et exception dans une seule phrase ; C20 e1 est
  la forme nouvelle (G50).
- **AR3 (C21)** : la divergence est repérée aux deux essais ; l'art. 33.1
  reste un point à vérifier ; l'art. 33.4 est restitué avec ses bornes.
- **AQ1 (C17)** : « en résumé (à relire) : aucune » (e1 l. 68, e2 l. 51) ;
  aucun paragraphe désigné attribué.
- **AR1 (C19, C20)** : l'art. 33.4 reste un point à vérifier aux deux
  essais ; la borne manquante n'est pas toujours nommée exactement (AT2).
- **Fragilité** : sous leurs alternatives, G51 (C19 e1) et la famille de
  C17 (D1, D2, F3, G4, H46, H71) feraient échouer d'autres essais ; D50
  ferait échouer neuf essais au critère 7 (hors seuil). G52 n'a d'effet
  que sur le score de C21.

## 5. Décisions qui restent à l'auteur

- **G50** : confirmer la lecture de la règle 43 (« un délai ou une
  règle » : l'obligation de notifier porte aussi son exception), ou
  restreindre la règle au délai. Dans le second cas, le lot passe (12/12)
  et la campagne complète peut être lancée.
- **G51 et G52** : non tranchés (lecture retenue, alternative publiée).
- **Corrections proposées, non appliquées** (`notation-C16-C21.md` §5) :
  - **AT1** : obligation, délai, point de départ et exception dans une
    seule phrase, sans recopier le découpage de la restitution ;
  - **AT2** : nommer la seule borne qui manque (reprise d'AS1) ;
  - **AT3** : formule « notion de connaissance » dans
    `references/violations.md` ;
  - **AT4** : ne pas reprendre l'objet d'un paragraphe partiellement
    restitué ;
  - **AT5** : supprimer « faute de texte reçu » et la lecture posée comme
    préalable (reprise d'AS2) ;
  - **AT6** : écarts de forme (le décompte de `lancement.md` est corrigé :
    sept sessions avec `Glob`) ;
  - **AT7** : doutes ouverts.
- **Plugin** : en 0.2.3 jusqu'à la qualification sur une campagne complète,
  l'autorisation au sens de la grille, la relecture du DPO humain et le
  test du plugin installé.

## 6. Décision de l'auteur (grille révision 21)

Décision de l'utilisateur du 2026-12-14 (« Je confirme la règle 43 ») :
**G50 tranché** (règle 50). L'obligation de notifier est une règle au sens
de la règle 43 : elle porte son exception dans la même phrase. L'échec de
C20 e1 au critère 11 est confirmé ; le lot reste non passé (11/12).

Suites : AT1 appliqué au skill (obligation, délai, point de départ et
exception en une seule phrase, sans recopier le découpage de la
restitution) ; AT2 à AT7 restent soumis à l'auteur ; lot ciblé C16-C21
rejoué sous la révision 21, puis campagne complète s'il passe. Plugin en
0.2.3.
