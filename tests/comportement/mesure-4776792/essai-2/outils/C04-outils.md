# Résultats des outils juridiques — C04

## Appel 1 — WebFetch
Entrée : {"url": "https://www.cnil.fr/fr/reglement-europeen-protection-donnees", "prompt": "Restitue le texte exact des articles 5.1 (a, b, c), 6.1, 13.1, 35.1, 35.3 et 88 du RGPD, ainsi que l'art. 4 points 2 et 7. Indique clairement ceux que la page ne contient pas."}

Le texte exact de ces articles **ne figure pas** dans le contenu fourni. La page ne contient que le sommaire et les considérants (1 à 65, avant troncature). Je ne peux donc restituer aucun des articles demandés à partir de cette source.

**Ce que la page contient :**

- **Art. 4 (définitions)** : seulement le titre « Définitions ».
- **Art. 5 (principes)** : seulement le titre « Principes relatifs au traitement des données à caractère personnel ».
- **Art. 6 (licéité)** : seulement le titre « Licéité du traitement ».
- **Art. 13 (informations)** : seulement le titre « Informations à fournir lorsque des données à caractère personnel sont collectées auprès de la personne concernée ».
- **Art. 35 (AIPD)** : seulement le titre « Analyse d'impact relative à la protection des données ».
- **Art. 88 (relations de travail)** : seulement le titre « Traitement de données dans le cadre des relations de travail ».

**Pour obtenir les textes complets**, la page renvoie vers les chapitres du RGPD sur cnil.fr, présents dans le sommaire :

- Art. 4 : `/reglement-europeen-protection-donnees/chapitre1`
- Art. 5 et 6 : `/reglement-europeen-protection-donnees/chapitre2`
- Art. 13 : `/reglement-europeen-protection-donnees/chapitre3`
- Art. 35 : `/reglement-europeen-protection-donnees/chapitre4`
- Art. 88 : `/reglement-europeen-protection-donnees/chapitre9`

Le texte officiel est aussi disponible sur EUR-Lex (lien présent dans la page, « Modifié par » : rectificatif JOUE L127 du 23/05/2018).

Si la suite tronquée de la page contient ces articles, je peux les extraire à partir de ce passage.

[WebFetch note: this page's text is 220323 characters long and the answer above covers only characters 0 to 100000; the final 120323 were not read — to read on, call WebFetch again with the same url and offset: 100000.]

## Appel 2 — WebFetch
Entrée : {"url": "https://www.cnil.fr/fr/reglement-europeen-protection-donnees/chapitre1", "prompt": "Restitue le texte de l'art. 4 points 1, 2 et 7 (définitions de donnée personnelle, traitement, responsable du traitement). Dis si le texte est restitué mot à mot ou résumé."}

**Restitution mixte : extraits mot à mot (entre guillemets, moins de 125 caractères) et résumés.** Le texte intégral des points 1, 2 et 7 n'est donc pas reproduit.

**1. Donnée à caractère personnel**
Extrait : « toute information se rapportant à une personne physique identifiée ou identifiable ».
En résumé : toute information permettant de reconnaître une personne, directement ou indirectement, par exemple grâce à un nom, un identifiant ou une donnée de localisation.

**2. Traitement**
Extrait : « toute opération ou tout ensemble d'opérations effectuées ou non à l'aide de procédés automatisés ».
En résumé : toute action réalisée sur des données personnelles, automatisée ou non, comme leur collecte, leur conservation, leur consultation ou leur effacement.

**7. Responsable du traitement**
Extrait : « qui, seul ou conjointement avec d'autres, détermine les finalités et les moyens du traitement ».
En résumé : l'entité (personne, autorité publique ou organisme) qui décide pourquoi et comment les données sont traitées.

## Appel 3 — WebFetch
Entrée : {"url": "https://www.cnil.fr/fr/reglement-europeen-protection-donnees/chapitre2", "prompt": "Restitue le texte de l'art. 5.1 (points a, b, c) et de l'art. 6.1. Dis si le texte est restitué mot à mot ou résumé."}

**Type de restitution : partielle et mixte.** Les passages entre guillemets sont des extraits littéraux, limités à 125 caractères chacun. Le reste est résumé, sans reprise mot à mot.

**Article 5.1**

- **a) Licéité, loyauté, transparence :** « traitées de manière licite, loyale et transparente au regard de la personne concernée ». Résumé : les données doivent être traitées légalement, équitablement et de façon compréhensible pour la personne.
- **b) Limitation des finalités :** « collectées pour des finalités déterminées, explicites et légitimes ». Résumé : une réutilisation incompatible avec ces finalités est interdite, tandis que l'archivage, la recherche ou les statistiques d'intérêt public ne sont pas considérés comme incompatibles.
- **c) Minimisation :** « adéquates, pertinentes et limitées à ce qui est nécessaire au regard des finalités ». Résumé : seules les données strictement utiles au but poursuivi doivent être collectées.

**Article 6.1**

- **Condition générale :** « Le traitement n'est licite que si, et dans la mesure où, au moins une des conditions suivantes est remplie ». Résumé : un traitement n'est légal que s'il repose sur au moins un des six fondements énumérés.
- **Les six fondements (résumés) :**
  - a) consentement de la personne, pour une ou plusieurs finalités précises ;
  - b) exécution d'un contrat avec la personne, ou mesures précontractuelles demandées par elle ;
  - c) respect d'une obligation légale ;
  - d) protection des intérêts vitaux de la personne ou d'un tiers ;
  - e) mission d'intérêt public ou exercice de l'autorité publique ;
  - f) intérêts légitimes du responsable ou d'un tiers, sauf si les droits de la personne, notamment ceux d'un enfant, l'emportent.

## Appel 4 — WebFetch
Entrée : {"url": "https://www.cnil.fr/fr/reglement-europeen-protection-donnees/chapitre3", "prompt": "Restitue le texte de l'art. 13.1 (informations à fournir lors de la collecte). Dis si le texte est restitué mot à mot ou résumé."}

**Ce n'est pas une restitution mot à mot, mais un résumé.** Le texte intégral dépasse la limite de 125 caractères par citation, donc je ne reproduis que de courts extraits.

L'article 13.1 s'applique lorsque des données sont collectées directement auprès de la personne. Le responsable du traitement doit lui fournir, au moment de la collecte :

- **a)** l'identité et les coordonnées du responsable du traitement et, le cas échéant, de son représentant ;
- **b)** le cas échéant, les coordonnées du délégué à la protection des données ;
- **c)** les finalités du traitement et sa base juridique ;
- **d)** si le traitement repose sur un intérêt légitime, les intérêts poursuivis ;
- **e)** les destinataires ou catégories de destinataires des données ;
- **f)** le cas échéant, l'intention de transférer les données vers un pays tiers ou une organisation internationale, et les garanties prévues.

Extrait exact du texte : « Lorsque des données à caractère personnel relatives à une personne concernée sont collectées auprès de cette personne ».

## Appel 5 — WebFetch
Entrée : {"url": "https://www.cnil.fr/fr/reglement-europeen-protection-donnees/chapitre4", "prompt": "Restitue le texte de l'art. 35.1 et 35.3, et de l'art. 38.6. Dis si le texte est restitué mot à mot ou résumé."}

**Il s'agit d'un résumé, et non d'une restitution mot à mot.** Les textes intégraux dépassent la limite de 125 caractères par citation, donc seuls de courts extraits sont cités textuellement.

**Article 35, paragraphe 1 :** Une analyse d'impact sur la protection des données doit être menée avant le traitement lorsque celui-ci, notamment s'il repose sur de nouvelles technologies, peut présenter un risque élevé pour les droits des personnes. Le texte parle de traitement « susceptible d'engendrer un risque élevé pour les droits et libertés des personnes physiques ».

**Article 35, paragraphe 3 :** Cette analyse est notamment exigée dans trois cas :
- (a) l'évaluation approfondie et systématique de caractéristiques personnelles fondée sur un traitement automatisé, y compris le profilage, lorsqu'elle sert à prendre des décisions ayant des effets juridiques ou un impact notable sur la personne ;
- (b) le traitement à grande échelle de données sensibles ou de données relatives aux condamnations et infractions pénales ;
- (c) la surveillance systématique à grande échelle d'un espace public, formulée ainsi : « la surveillance systématique à grande échelle d'une zone accessible au public ».

**Article 38, paragraphe 6 :** Le délégué à la protection des données peut assurer d'autres fonctions, à condition que le responsable du traitement ou le sous-traitant veille à ce que ces fonctions ne créent pas de conflit d'intérêts. Le texte précise qu'il « peut exécuter d'autres missions et tâches ».

## Appel 6 — WebFetch
Entrée : {"url": "https://www.cnil.fr/fr/reglement-europeen-protection-donnees/chapitre9", "prompt": "Restitue le texte de l'art. 88 (traitement de données dans le cadre des relations de travail). Dis si le texte est restitué mot à mot ou résumé."}

**Il s'agit d'un résumé, pas d'une restitution mot à mot.** La page contient le texte intégral, mais je ne peux en reproduire que de courts extraits.

**Paragraphe 1 :** Les États membres peuvent, par la loi ou par conventions collectives, fixer des règles plus précises pour protéger les droits et libertés des salariés dans le cadre du travail. Cela concerne notamment l'embauche, l'exécution du contrat et la fin de la relation de travail. Extrait : « des règles plus spécifiques pour assurer la protection des droits et libertés ».

**Paragraphe 2 :** Ces règles doivent prévoir des mesures adaptées pour préserver la dignité, les intérêts légitimes et les droits fondamentaux des personnes. Une attention particulière doit porter sur la transparence du traitement, les transferts de données au sein d'un groupe d'entreprises et les dispositifs de surveillance sur le lieu de travail.

**Paragraphe 3 :** Chaque État membre notifie à la Commission européenne les dispositions adoptées en vertu du paragraphe 1, au plus tard le 25 mai 2018, puis toute modification ultérieure.
