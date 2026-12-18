# Lancement du contrôle sexies de `9891dfd` (grille révision 56)

Contrôle sexies, **hors score et hors taux** (règles 194 à 196). Cas **C25** (forme visée) et
**C26** (témoin voisin), banque v20, **trois essais** chacun (6 sessions).

**Traçabilité.**
- **SHA exécuté** : `9891dfd`. **Grille annoncée au lancement** : révision 56 (règles 1 à 196),
  fixée avant la modification du skill (`40d6e99`).
- **Contenu du skill** : seul changement depuis `3de4388` et `08407b6` : une précision de
  `SKILL.md` §5.3 (règle 194 : fragment cité et condition que la restitution lui attache dans la
  phrase du point). `description:` inchangée, ancre unique, `references/` et `assets/` intacts.
- **Plate-forme** : Windows 11 (Git Bash), Claude Code 2.1.351 aux trois essais, modèle
  `claude-sonnet-5-5` (comparaison indicative avec le quater, règle 18).
- **Décisions** : sur délégation de l'utilisateur, non arbitrages de l'auteur.

**Exécution.** `CAS="C25 C26" run_mesure.sh 9891dfd <dossier>/essai-N <dépôt>`, trois essais l'un
après l'autre, le 2026-12-18, dossiers de sortie hors du profil utilisateur. Extraction :
`traces_stream.py` (masque le profil), `gzip -n` des flux, `runs.tar.gz` conservé.

**Contrôles des sessions.** 6 sessions `success`, `exit=0`, `LOT COMPLET` ; `traces/cas.json`
identique à `git show 9891dfd:tests/comportement/cas.json` ; copie du skill identique à
`git archive 9891dfd SKILL.md references assets` ; stderr vide ; aucune lecture de
`references/interne/` ; aucun chemin de profil dans les flux versés.
