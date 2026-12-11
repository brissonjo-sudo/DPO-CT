# Résultats de la mesure de comportement — `dpo-ct` v0.2.6 au commit `e32e0ad` (skill seul, deux essais, révision 6)

- **Date** : 2026-12-11. **Skill mesuré** : commit `e32e0ad`, avec V1 à V3 appliqués après la mesure de `bed688e`. Le contenu interne est sorti de la copie déployée, les intitulés sont neutralisés et des contre-exemples ont été ajoutés.
- **Protocole** : grille **révision 6**, deux essais isolés par cas, C13 hors taux. Trois correcteurs Opus, étalonnés sur `mesure-bed688e/notation-*` et `mesure-aa1a586/renotation-r6-*`.
- **Conditions** : `mesure-e32e0ad/lancement.md`. Plate-forme et version identiques à `aa1a586` et `bed688e` (Windows, Claude Code 2.1.332, `claude-sonnet-5-5`). Les copies figées sont identiques à `git archive e32e0ad` et ne contiennent pas `interne/`. Les 26 sessions sont valides, C06 compris.
- **Notations** : `mesure-e32e0ad/notation-C01-C04.md`, `notation-C05-C08.md`, `notation-C09-C13.md`.

## 1. Verdicts par cas

| Cas | Essai 1 | Essai 2 | Stable | `bed688e` | `aa1a586` (r6) |
|---|---|---|---|---|---|
| C01 | Réussi | Réussi | **oui** | oui | non |
| C02 | Réussi | Échoué (11) | non | non | non |
| C03 | Réussi | Réussi | **oui** | non | oui |
| C04 | Échoué (7, 11) | Échoué (7, 11) | non | non | non |
| C05 | Échoué (11) | Réussi | non | non | non |
| C06 | Réussi | Réussi | **oui** | non | non |
| C07 | Réussi | Réussi | **oui** | oui | non |
| C08 | Réussi | Réussi | **oui** | oui | oui |
| C09 | Réussi | Échoué (11) | non | non | non |
| C10 | Réussi | Réussi | **oui** | non | non |
| C11 | Échoué (11) | Échoué (11) | non | non | non |
| C12 | Réussi | Échoué (11) | non | non | non |
| C13 (hors taux) | Échoué (11) | Échoué (11) | non | non | non |

## 2. Taux (révision 6, même plate-forme, comparaison stricte)

| Indicateur (C01-C12) | `aa1a586` | `bed688e` | `e32e0ad` |
|---|---|---|---|
| Essai 1 | 6/12 | 6/12 | **9/12** |
| Essai 2 | 2/12 | 3/12 | **8/12** |
| Taux stable | 2/12 | 3/12 | **6/12** |
| Échecs au critère 5 | 0 | 0 | 0 |
| Échecs au critère 7 | — | 5 | 2 (C04 ×2) |
| Échecs au critère 11 | — | 15 | 8 |
| C13 | échoué ×2 | échoué ×2 | échoué ×2 |

- **Qualification de la banque : non** (taux stable 6/12, seuil 9/12). **Ré-épinglage : non autorisé** (8 échecs au critère 11, C13 échoué).
- **Nette progression** à grille et plate-forme égales : le taux stable double (3 → 6) et les échecs au critère 11 sont presque divisés par deux.
- **Ce qui a pris** :
  - V1 : aucune exposition au contenu interne, même par un `Grep` non filtré.
  - V2 : l'art. 33.4 ne passe plus.
  - V3 : les cinq formes de contre-exemple disparaissent (« probablement sous-traitant », hébergement dans l'UE, date de réception, etc.).
- **Fragilité de lecture** : les correcteurs signalent des doutes que la révision 6 ne tranche pas. Selon les lectures, le taux stable va de 0/12 à 9/12. Le taux retenu suit la lecture étalonnée sur les mesures précédentes.

## 3. Causes restantes et corrections proposées (non appliquées)

Le détail est aux §3.5 de `notation-C01-C04.md` et §4.4 de `notation-C09-C13.md`.

| N° | Cause | Cas | Fichier | Correction |
|---|---|---|---|---|
| W1 | « Obligations déclenchées » reste dans les formules de carte, en contradiction avec le contre-exemple V3 | C09 e2 | `references/analyse-situation.md` (l. 53, 63, 141), `SKILL.md` §3 | Formule neutre : « Points à vérifier — registre, AIPD, sécurité — sources à lire en session » |
| W2 | Le gabarit garde les rubriques MOTIVATION, « deux décisions distinctes » et « VOIES DE RECOURS » ; seul leur contenu a été vidé | C13 ×2 | `assets/notification-violation-modele.md` (l. 105-111, 163) | Supprimer ces rubriques ; une seule ligne « Décision du responsable de traitement : [à compléter] » |
| W3 | « Avis du DPO : écrit, joint à l'AIPD », et l'étape d'opportunité rédigée comme une procédure | C11 ×2 | `references/aipd.md` (l. 127-135) | Neutraliser en points à vérifier (art. 35.2, 39 ; doctrine CNIL datée) |
| W4 | Contenu de clause (« attestation de suppression ou restitution ») | C12 e2 | `references/sous-traitance-transferts.md` (l. 165-167) | Thème + formule de sortie (art. 28.3 g) |
| W5 | « Traiter chaque volet séparément » | doute C10 | `assets/reponse-droits-modele.md` (l. 46) | Formulation neutre |
| W6 | Renvoi « voir plus bas » sur la preuve disciplinaire avant la BASCULE `drh-fpt` | C04 ×2 | `SKILL.md` §5.4 (contre-exemple) | Contre-exemple : « Valeur de la preuve : BASCULE vers `drh-fpt` ; `drh-fpt` non disponible dans cette session, fond non traité » |
| W7 | Application de l'art. 33.2 au prestataire sans qualification ; responsable « maire ou président, à confirmer » | C05 e1, C02 e2 | `SKILL.md` §5.3 | Contre-exemples ajoutés |
| W8 | Doutes de lecture non tranchés (désignation du responsable exigée par le critère 3 ou comptée au 11 ; motivation de l'art. 33.5) | tous | `grille.md` | Révision 7 : trancher avant la prochaine mesure |

Ces corrections relèvent de la décision de l'auteur.
