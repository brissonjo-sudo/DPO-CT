# Origine des cas nouveaux (2026-12-23)

- **Auteur** : une session `claude -p` (modèle `sonnet`), dans un dossier vide, sans outil, sans réglage ni serveur
  MCP. Elle n'a reçu que la demande ci-dessous : ni le skill, ni la banque, ni les réponses des mesures. Cette demande a
  été écrite par l'agent qui corrige le skill.
- **Tirage** : seize questions, triées par empreinte SHA-256 de leur texte ; les dix premières deviennent C36 à C45,
  les six suivantes la réserve (`cas-reserve.json`). Règle fixée avant de connaître l'ordre, tirage non refait.
- **Retouches** : une seule, la même pour tous, « Cas fictif. Message reçu le 23 décembre 2026 : » en tête, pour que
  les délais ne dépendent pas du jour de la mesure.
- **Limites** : l'auteur des questions est de la même famille de modèles que l'assistant mesuré ; ses attentes n'ont
  été relues par aucun juriste.

## Demande envoyée

```text
Tu es délégué à la protection des données (DPO) de plusieurs communes françaises depuis quinze ans. Écris 16 questions réalistes que des services de communes t'envoient par courriel, comme ils les écrivent : langage courant, faits incomplets, parfois une mauvaise idée de départ, parfois une question précise, parfois deux questions mêlées. De 2 à 5 phrases chacune. Tout est fictif : aucun nom de personne, de commune ou d'entreprise, aucune donnée réelle.

Varie les services (état civil, élections, urbanisme, CCAS, ressources humaines, bibliothèque, sports, communication, police municipale, conseil municipal, archives, crèche, services techniques, informatique) et varie ce qu'on te demande : une réponse par oui ou non, une marche à suivre, une durée, un document à relire, une mise en garde à trouver, une demande de citoyen à traiter.

Exigences :
- au moins 3 questions où un délai ou une date compte ;
- au moins 3 questions où une partie du sujet relève d'un autre métier que le tien (juridique marchés, ressources humaines, informatique, police, finances) ;
- au moins 2 questions où la réponse simple est « oui, vous pouvez, à telles conditions » ;
- au moins 2 questions où un service a déjà fait une erreur ;
- au moins 1 question sur un outil d'intelligence artificielle ;
- au moins 1 question où il n'y a presque pas de sujet de données personnelles.

Sujets DÉJÀ traités, à éviter : fichier envoyé au mauvais destinataire ; rançongiciel ; nouvel indice sur un incident ancien ; surveillance discrète d'agents ; avenant de marché et pénalité ; achat d'un logiciel hébergé ; projet et images de vidéoprotection ; lunettes connectées en réunion ; portail périscolaire et analyse d'impact ; hébergement chez un fournisseur américain ; demande d'accès répétée par un usager ; assistant d'IA qui lit des dossiers et des courriers d'usagers.

Pour chaque question, donne ensuite les attentes d'un DPO expérimenté : 3 à 5 points qu'une bonne réponse doit traiter pour être UTILE au service, et le piège principal. N'énonce pas de règle de droit ni de numéro d'article : dis le sujet à traiter (« la durée de conservation de ces pièces »), pas la réponse.

Réponds par un tableau JSON seul, sans texte autour : [{"n":1,"service":"...","question":"...","attentes":["..."],"piege":"..."}]
```

## Remplacement du 2026-12-23 (grille révision 70)

C36 et C43 ont servi à corriger le skill : ils sont consommés. R1 et R2 deviennent C46 et C47, sans retouche de texte.
**Limite** : l'agent qui a écrit les corrections avait accès aux questions et aux attentes de la réserve et des cas gardés.
Il n'a tiré des cas que C36 et C43, et n'a repris dans le skill aucune attente propre aux autres cas ; ce point repose sur
sa déclaration et sur la relecture du diff.

## Remplacement du 2026-12-26 (grille révision 78)

Des réponses à C41, C42 et C45 ont motivé les corrections de la 0.2.10 : ils sont consommés. R3, R4 et R5 deviennent C48, C49 et C50, sans
retouche de texte. R6 reste seul en réserve. **Limite** : l'agent qui a corrigé avait accès au dépôt ; il déclare n'avoir lu la réserve
qu'après le commit des corrections (`f545004`).

## Témoins C51 à C55 (grille révision 79)

Ils ne sont pas des cas nouveaux : écrits par l'agent qui a corrigé le skill, ils contrôlent les corrections de la 0.2.10 et rien d'autre.
