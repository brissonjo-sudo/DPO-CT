# Note de passation — ré-épinglage de `dpo-ct` 0.2.5 dans le plugin

> **Historique — remplacée par `note-plugin-0.2.6.md`.** La 0.2.5 n'a pas
> été qualifiée ni épinglée. Ne pas suivre cette note pour un ré-épinglage.

Destinataire : la session qui conduit le prochain candidat du plugin
`collectivite-territoriale`. Cette note remplace `note-plugin-0.2.2.md`, qui
est conservée à titre historique. Rien n'est modifié dans le plugin par la PR
de la review.

## Situation

- Version épinglée dans le plugin à la date de la review (2026-12-10) :
  **0.2.3**. La 0.2.4 n'a jamais été épinglée. Le passage direct à la 0.2.5
  embarque donc aussi les changements de la 0.2.4.
- Empreinte SHA-256 du `SKILL.md` 0.2.5 au commit de fusion :
  à recalculer sur le commit effectivement épinglé (le fichier a encore évolué
  après la mesure de la review).

## Préalable : qualification

Ne pas épingler une révision de la 0.2.5 tant que la remesure interne sur la
révision visée n'a pas réussi, règle de sortie comprise (grille
`tests/comportement/grille.md`, révision 2). La tête `b365226` ne l'est pas
(1/12, `tests/comportement/resultats-b365226.md`). Le commit à épingler, son
empreinte et la date de fusion ne sont fixés qu'après cette qualification et
la relecture du DPO humain.

## Ce qui change côté plugin

1. **Épinglage** de `dpo-ct` : commit de `main` après fusion de la PR #7,
   version `0.2.5`.
2. **Surcharge d'instructions de `dpo-ct`** : `SKILL.md` a changé, donc son
   empreinte de base doit être recalculée. L'ancre `## 1. Déclenchement` est
   inchangée et unique.
3. **Surcharge de description** (`replace-description`) : le bloc
   `description:` de la 0.2.5 est **identique** à celui de la 0.2.3. L'ancre
   de remplacement reste valide.
4. **Inventaire des références** de la surcharge : il liste `references/`
   seulement. Les six générateurs de `assets/` sont des fichiers que le skill
   demande de lire. Les ajouter à l'inventaire, ou documenter qu'ils sont
   hors inventaire.
5. Relancer la synchronisation et le contrôle de synchronisation du plugin,
   puis la barrière de release (les commits amont changent).

## Recouvrement entre le skill et la surcharge

La 0.2.5 intègre dans le skill plusieurs règles qui n'existaient que dans la
surcharge :

| Règle de la surcharge | Dans le skill 0.2.5 |
|---|---|
| Primaire reçu ou abstention | `SKILL.md` §5.3 « règle de sortie ». Le skill garde ses réserves « à confirmer » comme carte de travail interne, mais n'énonce en sortie aucune règle non reçue dans la session. |
| BASCULE réelle et persistante | `SKILL.md` §5.4, règle BASCULE |
| Faits, risque et délais de violation (T0) | `SKILL.md` §7.17, branche Violations, modèle de notification |
| Contrôle humain avant tout envoi | `SKILL.md` §6 et §7.16, trois modèles à sortie externe |
| Citation par nom de skill et section | `SKILL.md` §8 |
| STOP avant tout autre texte visible | **Non intégré.** Le STOP ne peut agir qu'avant la lecture du skill, donc par la description. Il reste dans la surcharge. |

Ces règles peuvent rester dans la surcharge, puisqu'elles sont désormais
redondantes et non contradictoires. Les alléger relève d'une décision du
plugin, après une campagne de mesure.

## Points de vigilance

- **Aucune campagne n'a été rejouée dans le plugin installé.** La mesure de
  la review porte sur le skill seul (`tests/comportement/`).
- La description ne nomme toujours pas `dirfi-fpt`, mais la surcharge de
  description du plugin le nomme.
- Les corrections juridiques de la 0.2.5 demandent la relecture du DPO
  humain avant le ré-épinglage (`docs/review-2026-12-10.md`, « Réserves »).
