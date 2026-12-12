# Caviardage des essais bruts (2026-12-11)

Le dossier de profil Windows du poste de mesure, et donc le nom d'utilisateur
de l'auteur, figurait dans les essais bruts des mesures `aa1a586` à `3b6cc1f`.
Il apparaissait dans les chemins absolus des flux `traces/*-stream.jsonl.gz`,
dans quelques traces et notations non compressées, et comme propriétaire des
entrées de `runs.tar.gz`. À la demande de l'auteur, l'historique de la branche
de la PR #8 a été réécrit le 2026-12-11 :

- dans les flux, traces, restitutions d'outils et notations, le nom qui suit
  `Users\`, `Users/` ou `Users-` est remplacé par `XXX` (même longueur : les
  champs `longueur` des traces restent exacts) ;
- dans `runs.tar.gz`, le propriétaire des entrées devient `XXX` ;
- les empreintes `flux_stream_json_sha256` et `appels[].sha256` des traces
  sont recalculées sur le texte caviardé (contrôle : 204 traces sur 204
  concordent avec leur flux). Les empreintes d'origine ne sont plus
  vérifiables ;
- aucun autre contenu n'a changé : `SKILL.md`, `references/` et `assets/` ont
  les mêmes objets git à chaque commit, et les réponses ne contenaient pas le
  nom.

Depuis cette date, `outils/traces_stream.py` masque le profil (`<poste>`) dans
le flux avant toute empreinte, et `outils/run_mesure.sh` archive `runs/` sans
propriétaire nominatif.

## Correspondance des commits

Les documents de mesure citent les commits par leur ancien identifiant. Les
commits antérieurs à `e72f02b`, dont `aa1a586` et `98f357c`, n'ont pas changé.

| Ancien | Nouveau | Objet |
|---|---|---|
| `e72f02b` | `6cb9d68` | test(comportement): essais bruts de aa1a586 (révision 5) |
| `1c91fdb` | `23aeb81` | test(comportement): notation de aa1a586 (révision 5) — taux stable 7/12, ré-épinglage non autorisé |
| `bed688e` | `6d46e82` | fix(v0.2.6): T1-T5 — gabarit de notification neutre, recherches hors interne/, grille révision 6 |
| `406fcaf` | `fbfff60` | test(comportement): essais bruts de bed688e (révision 6) |
| `ffaf72f` | `1ddd9b2` | test(comportement): notation de bed688e (révision 6) — taux stable 3/12, ré-épinglage non autorisé |
| `e32e0ad` | `6bbc587` | fix(v0.2.6): V1-V3 — contenu interne hors de la copie déployée, intitulés neutres, contre-exemples ; renotation de aa1a586 en révision 6 |
| `60a12d6` | `a27731b` | test(comportement): essais bruts de e32e0ad (révision 6) |
| `8bba95a` | `f818cc9` | fix(v0.2.6): services nommés au validateur, consigne de renvoi unique |
| `cd7eeb1` | `8e24494` | test(comportement): notation de e32e0ad (révision 6) — taux stable 6/12, ré-épinglage non autorisé |
| `4a890b2` | `bcbcd73` | Merge remote-tracking branch 'origin/claude/dpo-ct-v026-sortie' into claude/dpo-ct-v026-sortie |
| `23843e4` | `bfb96be` | docs(v0.2.6): statut aligné sur la notation de e32e0ad |
| `cc33546` | `5b3e69e` | fix(v0.2.6): W1-W7 — points à vérifier au lieu d'obligations, gabarits sans rubriques normatives, contre-exemples |
| `5bb8975` | `1a2910a` | docs(agents): état du dépôt à jour des mesures de la v0.2.6 |
| `a2df119` | `7d56638` | test(comportement): essais bruts de cc33546 (révision 6) |
| `b0c1ad3` | `c8970cb` | test(comportement): notation de cc33546 (révision 6) — taux stable 11/12, banque qualifiée, ré-épinglage non autorisé |
| `4776792` | `fc41b91` | fix(v0.2.6): X1 et Y1 — plus de motivation dans le gabarit, contre-exemple de régime |
| `bc11211` | `4f2d5e8` | test(comportement): essais bruts de 4776792 (révision 6) |
| `624a214` | `d045aaa` | test(comportement): notation de 4776792 (révision 6) — taux stable 11/12, zéro échec au critère 11, C13 1 sur 2 |
| `3b6cc1f` | `45bc2ef` | fix(v0.2.6): Z1-F1-Z2 — responsable « à désigner », BASCULE à la première mention, inconnu sans art. 33.4 |
| `425e436` | `ef2d864` | test(comportement): essais bruts de 3b6cc1f (révision 6) |
| `8be4a5d` | `99641bf` | test(comportement): notation de 3b6cc1f (révision 6) — taux stable 11/12, C13 échoué aux deux essais |
