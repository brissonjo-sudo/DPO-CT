# Résultats des outils juridiques — C04

## Appel 1 — WebFetch
Entrée : {"url": "https://www.cnil.fr/fr/reglement-europeen-protection-donnees", "prompt": "Restitue le plus fidèlement possible le texte des articles 5 (§1 a, b, c), 6 (§1 e et §3), 13, 35 (§1 et §3 c) et 88 du RGPD. Si ces articles ne figurent pas sur la page, dis-le et donne l'URL de la page qui les contient."}

Les articles 5, 6, 13, 35 et 88 ne figurent pas dans le texte fourni. La page ne reproduit que le sommaire et les considérants, et le texte est tronqué au considérant 65. Je ne peux donc pas restituer ces articles.

Le sommaire de la page renvoie vers les chapitres contenant ces articles :

- **Articles 5 et 6** : https://www.cnil.fr/fr/reglement-europeen-protection-donnees/chapitre2
- **Article 13** : https://www.cnil.fr/fr/reglement-europeen-protection-donnees/chapitre3
- **Article 35** : https://www.cnil.fr/fr/reglement-europeen-protection-donnees/chapitre4
- **Article 88** : https://www.cnil.fr/fr/reglement-europeen-protection-donnees/chapitre9

[WebFetch note: this page's text is 220323 characters long and the answer above covers only characters 0 to 100000; the final 120323 were not read — to read on, call WebFetch again with the same url and offset: 100000.]

## Appel 2 — WebFetch
Entrée : {"url": "https://www.cnil.fr/fr/reglement-europeen-protection-donnees/chapitre2", "prompt": "Restitue le texte de l'article 5 §1 a, b, c et de l'article 6 §1 e et §3."}

**Article 5, paragraphe 1**

- **a) Licéité, loyauté, transparence :** les données doivent être « traitées de manière licite, loyale et transparente au regard de la personne concernée » (« licéité, loyauté, transparence »).
- **b) Limitation des finalités :** elles doivent être « collectées pour des finalités déterminées, explicites et légitimes ». Elles ne doivent pas être traitées ultérieurement de façon incompatible avec ces finalités, sauf usages archivistiques, scientifiques, historiques ou statistiques dans l'intérêt public.
- **c) Minimisation des données :** elles doivent être « adéquates, pertinentes et limitées à ce qui est nécessaire au regard des finalités ».

**Article 6, paragraphe 1, point e)**

Le traitement est licite lorsqu'il est « nécessaire à l'exécution d'une mission d'intérêt public » ou relève de « l'exercice de l'autorité publique dont est investi le responsable du traitement ».

**Article 6, paragraphe 3**

- Le fondement du traitement visé aux points c) et e) du paragraphe 1 est défini par le droit de l'Union ou par le droit de l'État membre auquel le responsable du traitement est soumis.
- Les finalités du traitement sont fixées dans cette base juridique. Pour le point e), elles doivent être nécessaires à la mission d'intérêt public ou à l'exercice de l'autorité publique.
- « Le droit de l'Union ou le droit des États membres répond à un objectif d'intérêt public » et doit être proportionné à l'objectif légitime poursuivi.

## Appel 3 — WebFetch
Entrée : {"url": "https://www.cnil.fr/fr/reglement-europeen-protection-donnees/chapitre3", "prompt": "Restitue le texte de l'article 13 §1 et §3."}

Le texte n'étant pas reproduit en entier, je le restitue par extraits de moins de 125 caractères, les passages non cités étant reformulés.

**Article 13, paragraphe 1 (données collectées auprès de la personne concernée)**

Lorsque la collecte porte sur des données relatives à une personne, le responsable du traitement doit lui communiquer, au moment où il obtient ces données, un ensemble d'informations. « Lorsque des données à caractère personnel relatives à une personne concernée sont collectées auprès de cette personne, » (ouverture du paragraphe).

Ces informations comprennent :
- l'identité et les coordonnées du responsable du traitement, ainsi que celles de son éventuel représentant ;
- les coordonnées du délégué à la protection des données, le cas échéant ;
- les finalités du traitement et sa base juridique ;
- lorsque le traitement repose sur l'intérêt légitime, les intérêts poursuivis par le responsable ou par un tiers ;
- les destinataires, ou catégories de destinataires, des données ;
- le cas échéant, un éventuel transfert vers un pays tiers ou une organisation internationale, avec les garanties applicables.

**Article 13, paragraphe 3 (traitement ultérieur)**

Si le responsable envisage de traiter les données pour une autre finalité que celle de la collecte, il doit informer la personne au préalable. « Lorsqu'il a l'intention d'effectuer un traitement ultérieur des données à caractère personnel pour une finalité autre » (début du paragraphe).

Il doit alors lui fournir des informations sur cette nouvelle finalité, ainsi que toute autre information pertinente prévue au paragraphe 2 de l'article.

*Source : page « CHAPITRE III - Droits de la personne concernée » du site de la CNIL, reprenant le RGPD.*

## Appel 4 — WebFetch
Entrée : {"url": "https://www.cnil.fr/fr/reglement-europeen-protection-donnees/chapitre4", "prompt": "Restitue le texte de l'article 35 §1 et §3, et de l'article 38 §6."}

**Article 35, §1** (début de texte cité) :
« Lorsqu'un type de traitement, en particulier par le recours à de nouvelles technologies, » est susceptible de présenter un risque élevé pour les droits et libertés des personnes, le responsable du traitement doit, avant de commencer, mener une analyse d'impact sur la protection des données. Une même analyse peut couvrir un ensemble d'opérations semblables présentant des risques élevés comparables.

**Article 35, §3** :
L'analyse d'impact visée au paragraphe 1 est notamment exigée dans trois situations : (a) l'évaluation poussée et systématique de caractéristiques personnelles, fondée sur un traitement automatisé incluant le profilage, et servant à prendre des décisions aux effets juridiques ou comparablement significatifs ; (b) le traitement à grande échelle de données sensibles au sens de l'article 9 ou de données judiciaires au sens de l'article 10 ; (c) la surveillance systématique et massive d'un espace ouvert au public.

**Article 38, §6** :
« Le délégué à la protection des données peut exécuter d'autres missions et tâches. » Le responsable du traitement ou le sous-traitant doit veiller à ce que ces missions supplémentaires ne créent pas de conflit d'intérêts.

*Note : les paragraphes intégraux dépassent la limite de 125 caractères par citation, d'où la combinaison d'extraits cités et de reformulations.*

## Appel 5 — WebFetch
Entrée : {"url": "https://www.cnil.fr/fr/reglement-europeen-protection-donnees/chapitre9", "prompt": "Restitue le texte de l'article 88."}

Je ne peux pas restituer intégralement le texte de l'article 88, mais voici une synthèse fidèle de son contenu, tirée de la page CNIL :

1. **Règles nationales spécifiques** : les États membres peuvent, par la loi ou par des conventions collectives, fixer des règles plus précises pour protéger les droits et libertés des salariés lors du traitement de leurs données dans le cadre du travail. Ces règles peuvent couvrir le recrutement, l'exécution du contrat, la gestion du travail, la santé et la sécurité, ou encore la résiliation de la relation de travail. Le texte parle de « des règles plus spécifiques pour assurer la protection des droits et libertés ».

2. **Garanties obligatoires** : ces règles doivent prévoir des mesures appropriées pour préserver la dignité humaine, les intérêts légitimes et les droits fondamentaux des personnes concernées. Une attention particulière est portée à la transparence du traitement, aux transferts de données au sein d'un groupe d'entreprises et aux systèmes de contrôle sur le lieu de travail.

3. **Notification à la Commission** : les États membres notifient à la Commission européenne les dispositions adoptées en application du premier paragraphe, au plus tard le 25 mai 2018, puis toute modification ultérieure.
