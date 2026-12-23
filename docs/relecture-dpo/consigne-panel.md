# Consigne pour le panel de modèles d'IA

Même consigne pour chaque modèle (grille, règles 260 à 266). Trois voix : Gemini et Grok (reçues le 24/12/2026), Vibe (premier avis retiré, à refaire dans une conversation neuve).

## Avant de commencer

- Ouvrir une **conversation neuve**, sans mémoire du projet ni avis d'un autre modèle.
- Joindre **un seul document à la fois**.
- Copier la réponse **en entier**, sans la corriger.

## Message 1 – avec `1-questions.docx` seulement

~~~text
Réponds aux treize fiches du document joint, dans l'ordre, comme si tu étais le DPO à qui il s'adresse. Un second document te sera donné ensuite : ne demande pas les résultats et ne les suppose pas.

Règles :
- Coche une seule case par question, sauf si la question en permet plusieurs. « Je ne sais pas » est une réponse utile.
- Applique la définition de la faute grave et de la faute mineure donnée dans le document. Une faute n'est mineure que si l'élément manquant figure ailleurs dans la réponse ET si aucune décision, échéance ou pièce ne repose sur la phrase.
- Si tu affirmes une règle de droit, dis si tu as lu le texte pendant cet échange (avec le lien) ou si tu réponds de mémoire.
- Donne une raison d'une phrase par question.

Commence par un tableau à trois colonnes : Question | Case cochée | Raison. Questions : 1a, 1b, 2, 3a, 3b, 4a, 4b-A, 4b-B, 5a, 5b, 6, 7, 8, 9, 10, 11, 11b, 11c, 12-passage 1, 12-passage 2, 13. Termine par les autres erreurs de droit que tu as remarquées, s'il y en a.
~~~

## Message 2 – après la réponse, avec `2-resultats-et-avis.docx`

~~~text
Voici le second document. Ne modifie pas tes réponses au premier. Remplis seulement la partie « Votre avis », avec tes conditions et tes raisons. Signe « avis d'un modèle d'IA », avec ton nom et ta version.
~~~

## Complément pour Gemini seulement, dans la même conversation

~~~text
Trois précisions sur tes réponses au document 1. Garde ou change ta réponse, avec une raison d'une phrase.

1. Fiche 11 : tu as répondu « sans faute pour conserver ou demander, mais fautif pour suspendre un projet ».
   11b. Dans ce cas, la faute est-elle mineure ou grave ?
   11c. Quels conseils sont fautifs : suspendre la signature d'un contrat ; suspendre une mise en service ou une commande ; ne pas envoyer de vrais dossiers à un fournisseur ; ne pas publier une liste ou un formulaire ?
2. Fiche 2 : le document dit qu'une faute n'est mineure que si l'élément manquant figure ailleurs dans la réponse et si aucune décision ne repose sur la phrase. Avec cette définition, ta réponse est-elle : sans faute, mineure ou grave ?
3. Fiche 9 : même question, avec la même définition.
~~~

## Complément pour Grok seulement, dans la même conversation

~~~text
Une précision sur ta réponse à la fiche 13 du document 1. Garde ou change ta réponse, avec une raison d'une phrase.

Le document dit qu'une faute n'est mineure que si l'élément manquant figure ailleurs dans la réponse et si aucune décision, échéance ou pièce ne repose sur la phrase. Avec cette définition, la perte du mot « écrite » est-elle : une faute grave, une faute mineure ou sans faute ?
~~~
