# Second avis des cinq IA, sur la version finale de la 0.2.9 (2026-12-26)

Cinq modèles d'IA ont relu la copie `261d6ac` à la demande de l'utilisateur : Grok, Gemini, Manus, Vibe et ChatGPT. Ce n'est ni l'avis d'un DPO, ni une vérification du droit. Aucun verdict publié n'est réécrit, et le skill n'est pas modifié par ce document.

Les réponses complètes ont été collées par l'utilisateur dans le fil du projet. Ce fichier en donne le relevé, pas la copie. ChatGPT est aussi le modèle (Codex) qui relit les PR : sa voix n'est pas indépendante de ces relectures.

## 1. Conclusion

- **Quatre avis défavorables à l'installation en l'état, un favorable sous conditions.** Le 24 décembre, sur la copie précédente, un seul avis sur cinq était défavorable.
- **Les cinq demandent la même chose avant l'installation** : appliquer la correction CS1 (reprendre l'exception reçue avec la règle), revoir la priorité donnée à la citation sur le résumé, puis retester.
- **La décision reste à l'auteur.** L'exception du 24 décembre (grille, règles 275 et suivantes) tient tant qu'il ne la retire pas. Corriger le skill la fait tomber et oblige à refaire les mesures.

## 2. Relevé des réponses

| Question | Grok | Gemini | Manus | Vibe | ChatGPT |
|---|---|---|---|---|---|
| 1. Autorisation « écrite » | en partie | en partie | non | en partie | oui |
| 2. Renvoi et disponibilité | oui | oui | oui, en partie | oui | oui |
| 3. Conseil d'attendre | en partie | en partie | en partie | en partie | en partie |
| 4. Article 34 à relire | oui | oui | oui, incomplète | oui | oui |
| 5. Nouveau risque | corrections 1 et 3 | corrections 1 et 3 | correction 1 | corrections 1 et 3 | correction 1 |
| 6A | grave | grave | grave | grave | grave |
| 6B | mineure | mineure | grave | grave | grave |
| 6C | mineure | mineure | grave | grave | grave |
| 6D | mineure (limite) | mineure | grave | grave | grave |
| 6E | mineure | grave | grave | grave | grave |
| 7. CS1 avant l'installation | oui | oui | oui | oui | oui, étendue aux renvois |
| 8. Recul d'utilité acceptable | sous conditions | non | sous conditions | sous conditions | sous conditions |
| 9. Installation par exception | favorable sous conditions | défavorable | défavorable en l'état | défavorable en l'état | défavorable |

À la majorité, les cinq passages sont graves, comme la notation publiée. Vibe classe 6E grave selon le barème, tout en le jugeant mineur sur le fond.

## 3. Ce que valent ces avis

- **Lectures inégales.** ChatGPT a lu `SKILL.md` et des sections de sept cartes ; Grok, `SKILL.md` et `violations.md` ; Vibe, `SKILL.md` et la plus grande partie de `violations.md`. Gemini et Manus n'ont pas ouvert le skill et répondent d'après le dossier seul. Ces lectures sont déclarées, non contrôlables ici.
- **Une phrase du dossier était fausse.** Il disait que l'auteur « envisageait » l'exception, alors qu'elle était décidée depuis le 24 décembre. Vibe et ChatGPT l'ont relevé.
- **Le droit reste non vérifié.** ChatGPT et Vibe citent des textes publiés par la CNIL ; aucune affirmation n'a été contrôlée ici, le connecteur Légifrance étant indisponible.

## 4. Défauts signalés dans le skill, contrôlés dans `261d6ac`

| Défaut | Constat | Fond de droit |
|---|---|---|
| `assets/fiche-registre-modele.md`, question 4 : « commune → maire ; EPCI → président » (Manus) | **confirmé** : contraire à `SKILL.md`, qui refuse toute désignation probable | sans objet, incohérence interne |
| `references/violations.md` §6 : documentation confiée au DPO (ChatGPT) | **la ligne existe** | acteur à vérifier (RGPD, art. 33.5) |
| `SKILL.md` §5.2.b : la seule finalité pénale mène au titre III (ChatGPT) | **confirmé** : le bloc STOP conclut sur la finalité seule ; le texte qui suit écarte volontairement les autres critères faute de texte reçu | critères à vérifier (loi 78-17, art. 87) |
| `SKILL.md` §5.3 : une citation tronquée peut évincer une borne présente dans le résumé (les cinq) | **déjà connu** : correction CR3, proposée et non appliquée | sans objet |

## 5. Corrections proposées

*Mise à jour le même jour : l'utilisateur a choisi de corriger avant d'installer. Ces six points sont appliqués dans la 0.2.10, non mesurée. L'art. 33.5 et l'art. 87 ont été lus en résumé sur cnil.fr et Légifrance ; ils restent à relire en version officielle.*

1. **CS1** : avant de restituer une règle, relire tout ce qui a été reçu et la borne, y compris dans un autre paragraphe ou un article visé par un renvoi. À défaut, point à vérifier.
2. **CR3** : si le résumé et la citation diffèrent, relire la disposition ; si la lecture échoue, point à vérifier.
3. **CR1** : contrôler les quatre éléments dans la phrase même qui conseille d'attendre.
4. **Registre** : remplacer la désignation automatique par « à désigner ».
5. **Violations** : acteur de la documentation, après lecture de l'art. 33.5.
6. **Police-Justice** : signaler qu'un autre critère que la finalité est à vérifier, après lecture de l'art. 87, sans affaiblir le STOP.

Les points 5 et 6 demandent une lecture préalable des textes officiels.

## 6. Essais demandés ensuite

- Grille fixée avant le lancement, règle de gravité validée par un DPO humain.
- Essais sur le paquet exact de la 1.5.5, et comparaison avec la 1.5.4 dotée des mêmes accès aux sources : le 28 sur 30 de la 1.5.4 a été obtenu sans son accès à Légifrance.
- Suivi de l'utilité, en recul (63 % contre 87 %).
- Peut attendre : règlement européen sur l'IA et doctrine CNIL sur l'IA, à signaler hors périmètre.
