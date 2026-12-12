# Résultats des outils juridiques — C11

## Appel 1 — WebFetch
Entrée : {"url": "https://www.cnil.fr/fr/reglement-europeen-protection-donnees/chapitre4#Article35", "prompt": "Restitue le plus fidèlement possible, mot à mot, l'article 35 (paragraphes 1, 2, 3, 7) et l'article 39 paragraphe 1 du RGPD, ainsi que l'article 38 paragraphe 6 si présent."}

Je ne peux pas restituer ces articles intégralement : la limite de 125 caractères par citation m'oblige à les fragmenter. Les passages entre guillemets sont textuels ; le reste est résumé dans mes propres mots.

**Article 35 - Analyse d'impact relative à la protection des données**

- **Paragraphe 1** : « Lorsqu'un type de traitement, en particulier par le recours à de nouvelles technologies, » « est susceptible d'engendrer un risque élevé pour les droits et libertés des personnes physiques, » « le responsable du traitement effectue, avant le traitement, une analyse de l'impact des opérations ». Une même analyse peut couvrir un ensemble d'opérations similaires présentant des risques élevés similaires.
- **Paragraphe 2** : « Lorsqu'il effectue une analyse d'impact relative à la protection des données, » « le responsable du traitement demande conseil au délégué à la protection des données, » « si un tel délégué a été désigné. »
- **Paragraphe 3** : l'analyse est notamment requise « L'analyse d'impact relative à la protection des données visée au paragraphe 1 est, en particulier, requise » dans trois cas :
  - a) « l'évaluation systématique et approfondie d'aspects personnels concernant des personnes physiques, » « qui est fondée sur un traitement automatisé, y compris le profilage, » (décisions produisant des effets juridiques ou affectant la personne de manière significative) ;
  - b) « le traitement à grande échelle de catégories particulières de données visées à l'article 9, paragraphe 1, » (ou données pénales, article 10) ;
  - c) « la surveillance systématique à grande échelle d'une zone accessible au public. »
- **Paragraphe 7** : l'analyse contient au moins :
  - a) « une description systématique des opérations de traitement envisagées et des finalités du traitement, » (y compris, le cas échéant, l'intérêt légitime poursuivi) ;
  - b) « une évaluation de la nécessité et de la proportionnalité des opérations de traitement au regard des finalités ; »
  - c) « une évaluation des risques pour les droits et libertés des personnes concernées conformément au paragraphe 1 ; et »
  - d) « les mesures envisagées pour faire face aux risques, y compris les garanties, mesures et mécanismes de sécurité » (pour protéger les données et prouver le respect du règlement).

**Article 39 - Missions du délégué à la protection des données**

- **Paragraphe 1** : « Les missions du délégué à la protection des données sont au moins les suivantes : »
  - a) informer et conseiller le responsable du traitement, le sous-traitant et leurs employés sur leurs obligations ;
  - b) « contrôler le respect du présent règlement, » (et des règles internes, y compris la sensibilisation et la formation du personnel) ;
  - c) dispenser des conseils, sur demande, sur l'analyse d'impact et en vérifier l'exécution ;
  - d) coopérer avec l'autorité de contrôle ;
  - e) « faire office de point de contact pour l'autorité de contrôle sur les questions relatives au traitement, » (y compris la consultation préalable).

**Article 38 - Fonction du délégué à la protection des données, paragraphe 6 (présent)**

« Le délégué à la protection des données peut exécuter d'autres missions et tâches. » Le responsable du traitement ou le sous-traitant doit veiller à ce que ces missions « n'entraînent pas de conflit d'intérêts. »

## Appel 2 — WebFetch
Entrée : {"url": "https://www.cnil.fr/fr/ce-quil-faut-savoir-sur-lanalyse-dimpact-relative-la-protection-des-donnees-aipd", "prompt": "Liste les neuf critères d'évaluation du risque, la règle des deux critères, et le contenu/les parties d'une AIPD selon la CNIL. Citer au plus près du texte."}

**Les neuf critères** (issus des lignes directrices du G29) :

1. "évaluation/scoring (y compris le profilage)"
2. "décision automatique avec effet légal ou similaire"
3. "surveillance systématique"
4. "collecte de données sensibles ou données à caractère hautement personnel"
5. "collecte de données personnelles à large échelle"
6. "croisement de données"
7. "personnes vulnérables (patients, personnes âgées, enfants, etc.)"
8. "usage innovant (utilisation d'une nouvelle technologie)"
9. "exclusion du bénéfice d'un droit/contrat"

**La règle des deux critères :** une AIPD est obligatoire lorsque le traitement "remplit au moins **deux des neuf critères**". L'infographie de la CNIL ajoute une alternative : "Si au moins deux critères sont remplis, ou un critère mais je considère que mon traitement présente un risque élevé". Une AIPD est aussi obligatoire si le traitement figure sur la liste de la CNIL des opérations pour lesquelles elle est requise.

**Contenu d'une AIPD :** elle contient "au minimum" quatre éléments :
- une description systématique des opérations de traitement envisagées et de leurs finalités ;
- une évaluation de la nécessité et de la proportionnalité de ces opérations au regard des finalités ;
- une évaluation des risques pour les droits et libertés des personnes concernées ;
- les mesures envisagées pour faire face à ces risques.

**Parties de l'AIPD :** la CNIL la décrit en trois parties, paraphrasées ici :
1. une description détaillée du traitement, sur les plans technique et opérationnel ;
2. une évaluation juridique de la nécessité et de la proportionnalité, au regard des principes et droits fondamentaux ;
3. une étude technique des risques pour la sécurité des données et de leurs impacts potentiels sur la vie privée.
