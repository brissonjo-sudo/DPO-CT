# Note de passation — `dpo-ct` 0.2.9 dans le plugin

Destinataire : la session qui conduit le prochain candidat du plugin `collectivite-territoriale`. Remplace `note-plugin-0.2.6.md`, conservée à
titre historique.

> **Version non qualifiée, retenue par exception de l'auteur** (2026-12-24, grille, règles 275, 280 et 282). Toute note de publication doit le dire,
> avec les chiffres ci-dessous. Intégration préparée en brouillon : ni fusion, ni publication, ni installation.

## Ce qui est épinglé

- Version `0.2.9`, au **commit des deux retouches de forme** (celui qui ajoute la révision 77 de la grille), en remplacement de la 0.2.3
  (`5b33862`) publiée ; `SKILL.md`, `references/` et `assets/` seulement. Le plugin fait foi pour l'identifiant exact (`upstream.json`).
- Écart avec la copie mesurée `7449ba3` : deux lignes, contrôlées par `git diff 7449ba3 <commit> -- SKILL.md references assets`.
- Les deux surcharges du plugin s'appliquent sans changement ; seules leurs empreintes de base sont recalculées. Inventaire des références inchangé.
- **Contrôle, avant les retouches** : le plugin préparé sur `7449ba3` avait le même contenu que la copie qui a passé les essais (224 fichiers, corps des sept `SKILL.md` compris).
  Seule l'écriture de l'en-tête change, sur une ou plusieurs lignes ; lu en YAML, celui de `dpo-ct` est identique.
- Ce commit doit rester accessible : fusionner la PR n° 12 par un **commit de fusion**, sans l'écraser en un seul commit.

## Ce que disent les mesures

| Trente essais sur dix cas nouveaux | 0.2.9 seule | 0.2.9 dans le plugin | Plugin 1.5.4 |
|---|---|---|---|
| Essais à faute grave | 4 | 0 (brut : 1) | 28 |
| Attentes traitées | 65 % | 63 % | 87 % |

La 0.2.9 est plus sûre et moins utile. Le zéro dépend des lectures retenues. Correcteurs issus de modèles d'IA, aucun juriste, aucune
relecture par un DPO humain. Détail et doutes : `tests/comportement/resultats-7449ba3-verifications.md`.

## Deux points de forme, réglés

Trouvés en jouant les tests du plugin. Ils n'apparaissaient pas dans les essais, qui n'emploient pas ces outils.

| Fichier | Problème | Retouche appliquée |
|---|---|---|
| `SKILL.md`, ligne `statut:` | 9 518 octets sur une ligne ; le lanceur de campagne du plugin refuse toute ligne de plus de 6 000 octets | Historique remplacé par une phrase courte |
| `references/socle-sources-verification.md` | 255 lignes, multiple de 85 : cas refusé par le contrôle de lecture du plugin | Une ligne vide de plus entre deux paragraphes |

L'auteur les a autorisées le 2026-12-24, en gardant l'exception (règle 282). Aucune consigne ni règle n'est touchée ; **leur effet sur les
réponses n'est pas mesuré** (règle 283). Les tests du plugin ne sont ni assouplis ni contournés ; le validateur de ce dépôt contrôle désormais
les deux contraintes.

## Place dans les versions du plugin

Décision de l'auteur du 2026-12-24 : la 0.2.9 remplace la 0.2.4 dans le candidat 1.5.5, jamais mesuré, avec un nouveau commit de mesure et sans
lancer la campagne.

Les essais ci-dessus valent pour le plugin 1.5.4 : la 1.5.5 change aussi les six autres skills, donc sa campagne reste nécessaire.

## Reste à l'auteur

Relecture par un DPO humain (`docs/relecture-dpo/`), fusion de la PR n° 12, campagne du plugin, publication et installation.
