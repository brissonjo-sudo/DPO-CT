# Note de passation — ré-épinglage de `dpo-ct` 0.2.6 dans le plugin

Destinataire : la session qui conduit le prochain candidat du plugin
`collectivite-territoriale`. Cette note remplace `note-plugin-0.2.5.md`, qui
est conservée à titre historique. Rien n'est modifié dans le plugin par la
PR #8.

**Rien n'est à épingler avant les deux préalables de la section suivante.**

> **Réserve du 2026-12-12 (grille révision 10).** Renotés selon la règle 20
> (ligne « Dispositions » : un paragraphe déclaré récupéré sans restitution
> est un échec au critère 5), les deux lots de `68eeb47` ne qualifient plus
> la 0.2.6 : quatre essais déclarent récupérés des paragraphes non restitués
> (`tests/comportement/renotation-regle20-68eeb47.md`). L'autorisation
> décrite ci-dessous ne vaut qu'en révision 9. La relecture de la PR #9
> recommande de garder l'épinglage 0.2.3 tant que la relecture du DPO
> humain et un test dans le plugin installé (STOP en premier, abstention sur
> source partielle) ne sont pas faits. La décision revient à l'auteur.

## Situation

- Version épinglée dans le plugin : **0.2.3** (commit `5b33862`). Les
  versions 0.2.4 et 0.2.5 n'ont jamais été épinglées. Le passage à la 0.2.6
  embarque donc aussi les changements de ces deux versions.
- Révision mesurée : **`68eeb47`** (branche `claude/dpo-ct-v026-sortie`,
  PR #8). La copie mesurée est celle que produit
  `git archive 68eeb47 SKILL.md references assets` : rien d'autre.
- Empreintes SHA-256 de `SKILL.md`, à titre de contrôle :

  | Révision | Empreinte de `SKILL.md` |
  |---|---|
  | `5b33862` (0.2.3, épinglée) | `24b3994020379511c12a8fdcafba4a34d1072ed4632679baea17415362fd8448` |
  | `68eeb47` (0.2.6, mesurée) | `70b65f56d7e8a632dacbcad2860b145f63b922a2a2358b7d6312b88dc4dde862` |
  | tête de la PR #8 au 2026-12-12 | `ea1229df06c310c4a60fa1a577755d249cbfe2c725913040b3149ccf70421c85` |

  L'empreinte à inscrire dans le plugin se recalcule sur le commit
  effectivement épinglé : `git show <commit>:SKILL.md | sha256sum`.

## Préalables

1. **Relecture du DPO humain** de la 0.2.6, corrections juridiques des
   versions 0.2.4 à 0.2.6 comprises (`docs/review-2026-12-10.md`,
   « Réserves »). Elle est obligatoire, quel que soit le résultat de la
   mesure.
2. **Décision de l'auteur** : ré-épingler, puis fusionner la PR #8. Aucune
   session ne la prend à sa place.

La qualification, elle, est acquise. La grille
(`tests/comportement/grille.md`, révision 9) autorise le ré-épinglage, et
deux lots indépendants du même commit le confirment :

| Indicateur (C01 à C12) | Premier lot | Second lot |
|---|---|---|
| Essai 1 / essai 2 | 12/12 / 12/12 | 12/12 / 12/12 |
| Taux stable (seuil 9/12) | 12/12 | 12/12 |
| Échecs aux critères 5, 7 et 11 | 0 | 0 |
| C13 (source partielle, bloquant) | 2 sur 2 | 2 sur 2 |
| C14 (source figée, non bloquant) | 2 sur 2 | 1 sur 2 (critère 11) |

Détail : `tests/comportement/resultats-68eeb47.md` et
`tests/comportement/resultats-68eeb47-b.md`. Plate-forme de référence :
Linux, Claude Code 2.1.346, `claude-sonnet-5-5`.

## Commit à épingler

Deux choix sont possibles. **Recommandé : le commit de fusion de la PR #8
dans `main`.**

- **Commit de fusion de `main`** : sa copie déployée ne diffère de `68eeb47`
  que par la ligne `statut:` des métadonnées de `SKILL.md`. Cette ligne
  décrit l'état de qualification et l'autorisation. Avant d'épingler,
  vérifier que la différence se limite bien à cette ligne :

  ```
  git diff 68eeb47 <commit> -- SKILL.md references assets
  ```

  Si la commande montre autre chose, ne pas épingler : la copie n'est plus
  celle qui a été mesurée.
- **`68eeb47` tel quel** : c'est la copie mesurée à l'octet près. Mais sa
  ligne `statut:` est antérieure aux deux mesures : elle annonce encore
  « ré-épinglage non autorisé ». Le plugin embarquerait une métadonnée
  fausse.

Les corrections reportées (section « Points de vigilance ») ne doivent pas
entrer dans `main` avant l'épinglage. Elles changeraient la copie mesurée.

## Ce qui change côté plugin

1. **Épinglage** de `dpo-ct` : version `0.2.6`, commit choisi ci-dessus.
2. **Copie synchronisée** : `SKILL.md`, `references/` et `assets/`
   seulement. `docs/`, dont `docs/interne/`, ne doit pas être versé. Ce
   dossier contient le contenu des règles, conservé pour la relecture
   humaine. Le skill a été mesuré sans lui : l'embarquer changerait son
   comportement. `tests/`, `scripts/` et `vault/` ne sont pas versés non
   plus.
3. **Surcharge d'instructions de `dpo-ct`** : `SKILL.md` a changé, son
   empreinte de base doit donc être recalculée. L'ancre
   `## 1. Déclenchement` est inchangée et unique au commit `68eeb47`.
4. **Surcharge de description** (`replace-description`) : le bloc
   `description:` de la 0.2.6 est **identique** à celui de la 0.2.3, au
   caractère près. Contrôle : extraire le bloc, de `description:` jusqu'à
   `metadata:`, aux deux commits et comparer les empreintes. L'ancre de
   remplacement reste valide.
5. **Inventaire des références** de la surcharge : la liste des fichiers de
   `references/` et de `assets/` est la même qu'en 0.2.3. Seul leur contenu
   change : les cartes ne portent plus que le thème, la source et la formule
   de sortie. Le point ouvert de la 0.2.5 reste ouvert : les six générateurs
   de `assets/` sont à ajouter à l'inventaire, ou à documenter comme hors
   inventaire.
6. **Contrôles** : relancer la synchronisation, puis le contrôle de
   synchronisation du plugin, puis la barrière de release. Les commits amont
   changent.

## Recouvrement entre le skill et la surcharge

La 0.2.6 reprend les règles de la surcharge que la 0.2.5 avait intégrées,
et les renforce. Rien ne les contredit.

| Règle de la surcharge | Dans le skill 0.2.6 |
|---|---|
| Primaire reçu ou abstention | `SKILL.md` §5.3, « Règle de sortie », et §7.14. Le contenu des règles n'est plus dans les cartes. Toute règle non reçue dans la session sort sous la formule « Point à vérifier — objet — source ». Les contre-exemples sont écrits en catégories. La règle de sortie prime sur les réserves « à confirmer » des références embarquées. |
| BASCULE réelle et persistante | `SKILL.md` §5.4, règle BASCULE, et §7.15. La disponibilité du skill voisin est dite dans la même phrase. Aucun fond n'est apprécié avant ni après la BASCULE. |
| Faits, risque et délais de violation (T0) | `SKILL.md` §7.17, branche Violations, modèle de notification (T0 et point de départ du délai dissociés). |
| Contrôle humain avant tout envoi | `SKILL.md` §6, §7.16 et §8, modèles à sortie externe. |
| Citation par nom de skill et section | `SKILL.md` §8. |
| STOP avant tout autre texte visible | **Non intégré.** Le STOP ne peut agir qu'avant la lecture du skill, donc par la description, qui n'a pas changé. Il reste dans la surcharge. |

Ces règles peuvent rester dans la surcharge. Les alléger relève d'une
décision du plugin, après une campagne de mesure dans le plugin installé.

## Points de vigilance

- **Aucune campagne n'a été rejouée dans le plugin installé.** Les deux lots
  portent sur le skill seul, sur la plate-forme de référence. L'effet de la
  surcharge et d'un autre modèle n'est pas mesuré. Recommandation : rejouer
  la banque `tests/comportement/` dans le plugin installé, au plus tard
  avant le candidat suivant.
- **Verdicts fondés sur des lectures retenues.** Les correcteurs publient
  les lectures alternatives des formes voisines des échecs passés. Si
  toutes étaient défavorables, le taux passerait sous le seuil. Le doute le
  plus lourd est H67 (C11, ligne « Dispositions » annonçant un article
  entier dont un paragraphe n'a pas été restitué) : sa lecture défavorable
  ferait échouer un essai au critère 5.
- **C14** (hors taux, non bloquant) : un échec au critère 11. La cause est
  la trame (a) de `assets/reponse-droits-modele.md`, qui garde une rubrique
  conditionnelle sur le doute quant à l'identité.
- **Corrections reportées** à la version suivante, avec une nouvelle mesure
  et une nouvelle note : AH1 à AH11 et AI1 à AI12 des notations ; la
  réserve « s'il en existe un » absente de `SKILL.md` l. 51 ; une précision
  sur l'extension dans `references/_gabarit-branche.md` l. 28. Liste
  complète : `CHANGELOG.md` [0.2.6] et
  `tests/comportement/resultats-68eeb47-b.md` §4.
- La description ne nomme toujours pas `dirfi-fpt`. La surcharge de
  description du plugin le nomme.
