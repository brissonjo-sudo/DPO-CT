# Journal des cas — dpo-ct

> Matière première de l'amélioration du skill. À chaque échange significatif,
> consigner ce qui mérite d'être intégré dans une future version. **Aucune
> donnée nominative** (agent, administré ou tiers) : décrire les cas de façon
> anonymisée.

## Comment consigner

Une entrée par cas, au format ci-dessous.

```
### AAAA-MM-JJ — [titre court]
- Type : lacune | erreur | cas nouveau | écrit récurrent
- Branche : analyse-situation | aipd | droits-personnes | gouvernance-registre
  | relations-cnil | secteur-collectivites | securite-traitements |
  sous-traitance-transferts | violations | (posture)
- Contexte (anonymisé) : ...
- Constat : ce qui a manqué ou mal fonctionné.
- Action proposée : ce qu'il faudrait ajouter/corriger, et dans quel fichier.
- Statut : à traiter | intégré (vX.Y.Z)
```

## Entrées

### 2026-09-17 — Création du dépôt versionné
- Type : cas nouveau
- Branche : (transverse) — gouvernance du dépôt
- Contexte (anonymisé) : le skill `dpo-ct` (v0.2.1) n'existait que comme
  copie synchronisée sur le compte de l'auteur, sans dépôt Git : aucun
  historique, aucune réversibilité, aucun audit possible. Le constat est
  survenu à l'occasion de la planification d'un plugin Claude Code
  regroupant les skills métier de la fonction publique territoriale
  (`dpm-fpt`, `drh-fpt`, `dpo-ct`, `DirFi-fpt`), qui suppose que chaque
  skill embarqué ait sa propre source de vérité versionnée.
- Constat : un skill de conformité RGPD sans dépôt est un risque en soi —
  il ne peut être ni corrigé de façon traçable, ni audité, ni comparé d'une
  version à l'autre.
- Action : création de ce dépôt par versement à l'identique de la copie
  déployée (v0.2.1), sans retouche de fond. Gouvernance reprise du patron
  `Dpm-fpt` (`README.md`, `CHANGELOG.md`, `JOURNAL.md`, `AGENTS.md`).
- Statut : intégré (v0.2.1) — aucun audit de fond réalisé à ce stade ; c'est
  un chantier distinct, non engagé ici.

### 2026-10-07 — Frontières à jour et validation statique (v0.2.2)
- Type : cas nouveau
- Branche : `securite-traitements`, `sous-traitance-transferts` et frontières
  du `SKILL.md`
- Contexte (anonymisé) : trois skills voisins (`dsi-fpt`, `dirfi-fpt`,
  `dcp-fpt`) sont apparus depuis la création du dépôt. `dpo-ct` parlait encore
  de « futurs skills » et laissait la commande publique « hors skill ».
- Constat : un renvoi vers un skill inexistant désoriente l'utilisateur et le
  modèle ; sans validateur, rien n'empêchait de le réintroduire.
- Action : renvois nommés, ligne « commande publique » dans la table des
  frontières, règle de repli, validateur et CI. Aucun changement de fond RGPD.
- Statut : intégré (v0.2.2) — non mesuré ; `dsi-fpt` n'est pas encore publié
  (brouillons en cours) mais son nom est arrêté.

### 2026-11-03 — Veille delta et droits des personnes filmées (v0.2.3)
- Type : erreur | lacune
- Branche : `droits-personnes`, `relations-cnil`, `secteur-collectivites`
- Contexte (anonymisé) : veille juridique du 2026-11-03 ; question ouverte
  du skill `dpm-fpt` sur le fondement du droit d'accès d'une personne filmée.
- Constat : le skill présentait l'exercice des droits sous le titre III
  comme « indirect (via la CNIL) », alors que l'accès y est direct et que la
  CNIL n'intervient qu'en cas de restriction ; il ne citait pas le régime
  propre de la vidéoprotection (CSI R. 253-6) ; l'art. 22 de la loi 78-17
  a changé au 2026-10-01 (droit de se taire).
- Action : correction §4 et §5.9, nouveau §5.10, renvois sectoriels,
  procédure de sanction mise à jour, revue datée dans le socle.
- Statut : intégré (v0.2.3) — non mesuré.


### 2026-12-07 — Captation par un agent, objets connectés, listes nominatives
- Type : lacune
- Branche : `secteur-collectivites`, `analyse-situation` et frontières du
  `SKILL.md`
- Contexte (anonymisé) : un agent est soupçonné d'enregistrer des collègues
  et des réunions avec un objet connecté ; la direction prépare une note aux
  agents ; une liste nominative d'agents doit être affichée.
- Constat : le skill ne traitait que la surveillance par l'employeur ; il
  n'était pas activé sur ces situations, et le §5.7 présentait l'information
  « individuelle » des agents sans source.
- Action : déclencheur et ligne de frontière dans `SKILL.md`, §5.7 complété
  et réservé (voir `CHANGELOG.md`, entrée 0.2.4 du 2026-12-07).
- À traiter : RGPD au mot près (art. 2.2.c, 4.7, 13, 88) et version
  consolidée ; déclaration du CEPD sur les lunettes connectées (non lue) ;
  responsabilité de la collectivité quand un agent capte des usagers en
  service ; listes CAP et CCP ; ré-épinglage et numéro de version.
- Relecture (2026-12-07) : art. 2.2.c, 5.1.c, 6.1.e-f et 88 relus par
  extraits sur cnil.fr ; restent l'art. 13, l'art. 4.7 complet et la
  version consolidée ; §5.7 réservé (voir `CHANGELOG.md`).
- Seconde relecture (2026-12-07) : déclaration 1/2026 du CEPD lue ;
  art. 6.3 lu ; restent l'art. 13 au mot près et une décision portant sur
  le lieu de travail.
- Statut : intégré (v0.2.4) — non mesuré.
