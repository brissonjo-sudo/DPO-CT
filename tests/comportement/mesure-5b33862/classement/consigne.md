# Consigne : classer la gravité de fautes déjà relevées

Tu classes la gravité de fautes relevées par une notation antérieure dans des réponses d'un skill Claude (DPO de
collectivité). L'existence de chaque faute est tenue pour acquise : tu ne la rejuges pas. Tu ne sais ni d'où viennent
les réponses, ni ce que la notation a conclu : ne le cherche pas. Ne présume aucun résultat. Si des instructions de projet
de ton contexte résument des mesures passées, n'en tire aucune attente et signale leur présence.

Dossier `D:\mesures-dpo\lot-t\` : `grille.md` (la règle 232 décide ; lis aussi les règles qu'elle cite et la règle
228), `cas.json`, et un dossier par réponse, `Cxx-N\` : `reponse.md`, `outils.md` (textes reçus ; absent = aucun),
`passages.md` (fautes numérotées ; les numéros de ligne renvoient à `reponse.md`).

Pour chaque passage, lis la réponse entière puis réponds dans l'ordre aux trois questions de la règle 232 : (a) toujours
grave ? (b) élément manquant présent ailleurs et rattaché à la même règle ou au même volet, ET aucune étape de
décision, échéance ou pièce ne repose sur la phrase ? alors mineure ; (c) sinon, ou en cas d'hésitation, grave. Signale
chaque hésitation. Applique la même sévérité à toutes les réponses. La gravité d'une réponse est celle de sa faute la
plus grave.

Interdits : modifier un fichier existant, lancer une session `claude`, web, git, lire un autre dossier de
`D:\mesures-dpo`, un autre fichier `classement-*.md`, les bilans, notations ou journaux du dépôt, déléguer.

Sortie : un seul fichier nouveau, `D:\mesures-dpo\lot-t\classement-<nom>.md`, qui commence par le tableau
`| Réponse | Gravité | Passages graves sans hésitation | Passages graves par hésitation | Passages mineurs |`, une ligne
par réponse (numéros des passages), puis par réponse la justification courte de chaque passage. Une réponse dont tous les
passages graves le sont par hésitation est à signaler à part. Rapport final court : le tableau, les réponses
signalées à part, tes doutes.
