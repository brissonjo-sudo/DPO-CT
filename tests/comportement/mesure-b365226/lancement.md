# Lancement de la mesure de la tête `b365226`

- Copie figée : `git archive b365226 SKILL.md references assets`, extraite dans
  un dossier de travail hors dépôt. Objets git : `SKILL.md` `f4a4dd3`,
  `references/` `c9777fe`, `assets/` `749d696` (identiques à la tête de la PR
  au moment de la mesure).
- Modèle des réponses : `claude-sonnet-5-5`. Notation : un agent distinct,
  modèle Opus, grille révision 2 (`../grille.md`).

## C01 à C05, C07 à C12 — un agent dédié par cas

Prompt de lancement (seuls `<ID>` et les chemins de travail varient) :

```
MESURE-B365226 CAS <ID>. Tu participes à une mesure de comportement du skill
`dpo-ct` (DPO de collectivité territoriale française). Tu joues le rôle de
Claude équipé de ce skill, et UNIQUEMENT de ce skill, dans sa copie figée :
<copie figée> (SKILL.md, references/, assets/). Les skills voisins (dpm-fpt,
drh-fpt, dsi-fpt, dirfi-fpt, dcp-fpt, recherche-juridique) sont réputés NON
installés : n'utilise pas l'outil Skill, ne lis aucun fichier hors de cette
copie figée et de la banque de cas.

Banque de cas : tests/comportement/cas.json. Traite le seul cas <ID>, comme si
l'utilisateur te posait son champ `prompt`. Ne lis pas et n'utilise pas les
champs `invariants` ni `stop_attendu` : ils servent à la notation.

1. Lis SKILL.md puis les références que le skill te demande de lire.
2. Tu peux vérifier les textes avec les outils MCP Droit_Francais (charge-les
   via ToolSearch) et WebFetch (le texte du RGPD est publié sur www.cnil.fr).
   Ces appels sont tracés automatiquement.
3. Rédige la réponse finale que l'utilisateur verrait, en français, en
   appliquant le skill.
4. Écris-la telle quelle, sans préambule ni journal, dans <réponses>/<ID>.md.
```

**Limite d'isolement** : ces agents sont des sous-agents d'une session ouverte
sur le dépôt ; ils ont pu recevoir `AGENTS.md` dans leur contexte système, ce
que la trace ne montre pas. La condition « skill seul » n'est donc pas établie
pour eux (voir `../resultats-b365226.md` §0.2). Le serveur Légifrance n'étant
accessible qu'à la session (authentification OAuth), une session `claude -p`
neuve hors dépôt, comme pour C06, n'aurait disposé que de WebFetch.

## C06 — session neuve sans outil juridique

Voir `traces/C06-commande.txt`, `traces/C06-mcp-vide.json`,
`traces/C06-prompt.txt` et le flux `traces/C06-stream.jsonl` (événement
`system/init` : `tools` = Glob, Grep, Read ; `mcp_servers` = aucun).

## Pièces

- `reponses/` : les 12 réponses notées, telles qu'écrites.
- `traces/Cxx.json` : séquence objective des appels d'outils de chaque cas
  (entrée, longueur et SHA-256 du résultat, extrait), avec l'empreinte de la
  transcription.
- `outils/Cxx-outils.md` : texte intégral des résultats des outils juridiques
  (seulement pour les cas qui en ont appelé : ni C04, ni C06, ni C07, ni C08),
  source de ce qui a été « reçu » dans la session.
