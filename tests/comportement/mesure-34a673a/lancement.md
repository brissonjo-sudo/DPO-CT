# Lancement de la mesure de `34a673a` (v0.2.7, campagne complète C01 à C21)

Protocole des mesures précédentes, grille **révision 21** : la révision 10
(règle 20 comprise) fonde la qualification et l'autorisation de
ré-épingler (règle 23) ; règles 24 à 50. Campagne lancée après le passage
du lot ciblé C16-C21 de `34a673a` (règles 45 et 49 ;
`resultats-34a673a-ciblee.md`). Le verdict en révision 9 est donné à part
pour la comparaison historique. Deux essais isolés par cas ; C01 à C12
pour le taux ; C13 hors taux et bloquant pour l'autorisation de
ré-épingler ; C14 à C21 hors taux et non bloquants pour l'autorisation.

- Skill mesuré : `34a673a`, tête de la PR #9 lors du lancement. Il
  applique, depuis la dernière campagne complète (`e313fb2`), les
  corrections AN, AO1, AP1, AQ1, AQ2, AR1, AR2, AR3, l'alerte sans
  conséquence présumée, la provenance d'une trace, le point de départ
  restitué et AT1 (`CHANGELOG.md` [0.2.7]).
- Lancement : `run_mesure.sh 34a673a <dossier>/essai-N <dépôt>` (`CAS`
  vide : 21 cas), **essai 2 lancé après la fin de l'essai 1** (une seule
  commande séquentielle). Dossiers de sortie vides, sorties hors du dépôt
  puis copiées ici. Banque lue au SHA (`traces/cas.json`, 21 cas).
- Contrôle préalable des sources passé ; copies de `./sources/` dans
  `runs.tar.gz` identiques aux sources versionnées (C13 à C21).
- Extraction : `PYTHONUTF8=1 python3 -I traces_stream.py <chemin absolu de
  l'essai>`, puis `gzip -n` des flux ; `runs/` supprimé, `runs.tar.gz`
  conservé.
- Outils : WebFetch appelé en C01 à C03, C05 et C09 à C12 aux deux essais,
  et en C04 à l'essai 2 ; C13 à C21 sans outil de recherche (`Read`,
  `Glob`, `Grep`).
- Confidentialité : aucun nom d'utilisateur ni chemin de profil dans les
  fichiers versés.
  Un chemin de session renvoyé par WebFetch (fichier PDF enregistré) dans
  `essai-2/outils/C11-outils.md` a été masqué après coup (« <chemin de
  session> ») ; l'empreinte du résultat dans `traces/C11.json` porte sur le
  texte brut. L'extracteur masque désormais ces chemins (AX8).

## Plate-forme (règle 18)

`essai-N/plateforme.txt` : **Linux** (`6.18.44`, x86_64), Claude Code
**2.1.346**, `claude-sonnet-5-5`, conteneur de session distante : plate-forme
de référence. Comparaison **stricte** avec `e313fb2`, `a6c1c50`, `fcd9834`,
`9a04351` et les deux lots de `68eeb47`. Début : essai 1 le
2026-12-14T10:09:27Z, essai 2 le 2026-12-14T10:10:57Z, après la fin de
l'essai 1. Les deux lots sont complets (`LOT COMPLET`, 21 cas, `exit=0`).
