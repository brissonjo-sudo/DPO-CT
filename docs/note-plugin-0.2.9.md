# Note de passation — `dpo-ct` 0.2.9 dans le plugin

Destinataire : la session qui conduit le prochain candidat du plugin `collectivite-territoriale`. Remplace `note-plugin-0.2.6.md`, conservée à
titre historique.

> **Version non qualifiée, retenue par exception de l'auteur** (2026-12-24, grille, règles 275 et 280). Toute note de publication doit le dire,
> avec les chiffres ci-dessous. Intégration préparée en brouillon : ni fusion, ni publication, ni installation.

## Ce qui est épinglé

- Commit **`7449ba3b673634779d97699eb8ce29b8d3dbe71e`**, version `0.2.9`, en remplacement de la 0.2.3 (`5b33862`) ; `SKILL.md`, `references/` et
  `assets/` seulement. Empreinte SHA-256 de `SKILL.md` : `aac1fb5fdfd4f0a6ef94750122be1c72c72df3fa66cedd4c8dd1fca64731b09e`.
- Les deux surcharges du plugin s'appliquent sans changement ; seules leurs empreintes de base sont recalculées. Inventaire des références inchangé.
- **Contrôle** : le plugin ainsi préparé a le même contenu que la copie qui a passé les essais (224 fichiers, corps des sept `SKILL.md` compris).
  Seule l'écriture de l'en-tête change, sur une ou plusieurs lignes ; lu en YAML, celui de `dpo-ct` est identique.
- Ce commit doit rester accessible : fusionner la PR n° 12 par un **commit de fusion**, sans l'écraser en un seul commit.

## Ce que disent les mesures

| Trente essais sur dix cas nouveaux | 0.2.9 seule | 0.2.9 dans le plugin | Plugin 1.5.4 |
|---|---|---|---|
| Essais à faute grave | 4 | 0 (brut : 1) | 28 |
| Attentes traitées | 65 % | 63 % | 87 % |

La 0.2.9 est plus sûre et moins utile. Le zéro dépend des lectures retenues. Correcteurs issus de modèles d'IA, aucun juriste, aucune
relecture par un DPO humain. Détail et doutes : `tests/comportement/resultats-7449ba3-verifications.md`.

## Deux points de forme à régler avant la campagne du plugin

Trouvés en jouant les tests du plugin. Ils n'apparaissaient pas dans les essais, qui n'emploient pas ces outils.

| Fichier | Problème | Retouche essayée sur une copie jetable |
|---|---|---|
| `SKILL.md`, ligne `statut:` | 9 518 caractères sur une ligne ; le lanceur de campagne du plugin refuse toute ligne de plus de 6 000 octets | Historique remplacé par une phrase courte |
| `references/socle-sources-verification.md` | 255 lignes, multiple de 85 : cas refusé par le contrôle de lecture du plugin | Une ligne vide de plus entre deux paragraphes |

Avec ces deux retouches, il ne reste qu'un échec, normal : la preuve de publication 1.5.4 ne correspond plus au contenu. **Elles ne sont pas
appliquées** : elles changent la copie couverte par l'exception (règle 275), donc l'auteur doit les autoriser. Aucune consigne ni règle n'est
touchée ; leur effet sur les réponses n'est pas mesuré. Les tests du plugin ne sont ni assouplis ni contournés.

## Place dans les versions du plugin

La 1.5.5 en préparation embarque `dpo-ct` 0.2.4, non qualifiée, et n'a pas encore été mesurée. Son commit de mesure est figé et n'a pas été touché.

- **Recommandé : mettre la 0.2.9 dans la 1.5.5 à la place de la 0.2.4**, avec un nouveau commit de mesure et une seule campagne.
- Sinon, une version suivante, avec une seconde campagne.

Les essais ci-dessus valent pour le plugin 1.5.4 : la 1.5.5 change aussi les six autres skills, donc sa campagne reste nécessaire.

## Reste à l'auteur

Relecture par un DPO humain (`docs/relecture-dpo/`), fusion de la PR n° 12, choix de version, campagne du plugin, publication et installation.
