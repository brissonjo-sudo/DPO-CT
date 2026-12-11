# Résultats des outils juridiques — C11

## Appel 1 — WebFetch
Entrée : {"url": "https://www.cnil.fr/fr/reglement-europeen-protection-donnees/chapitre4#Article35", "prompt": "Restitue le plus fidèlement possible, mot à mot, le texte de l'article 35 (paragraphes 1, 2, 3, 7) et de l'article 39 (paragraphe 1) du RGPD."}

Je ne peux pas restituer intégralement ces textes : la limite de 125 caractères par citation m'oblige à les fragmenter, et le reste est reformulé. Le texte complet figure sur la page de la CNIL.

**Article 35 (analyse d'impact)**

- **Paragraphe 1** : une analyse doit être réalisée avant le traitement lorsqu'un traitement risque d'engendrer un risque élevé, notamment avec de nouvelles technologies. Le texte exige de « le responsable du traitement effectue, avant le traitement, une analyse de l'impact des opérations de traitement envisagées ».
- **Paragraphe 2** : le responsable doit demander conseil au délégué à la protection des données, s'il en a désigné un, pour réaliser cette analyse.
- **Paragraphe 3** : l'analyse est notamment requise pour trois cas : l'évaluation systématique et approfondie d'aspects personnels fondée sur un traitement automatisé, y compris le profilage ; le traitement à grande échelle de données sensibles ou de données judiciaires ; la surveillance systématique à grande échelle d'une zone accessible au public.
- **Paragraphe 7** : l'analyse contient au moins quatre éléments : une description systématique des opérations et des finalités, une évaluation de la nécessité et de la proportionnalité, une évaluation des risques pour les personnes, et les mesures prévues pour faire face à ces risques.

**Article 39 (missions du délégué à la protection des données), paragraphe 1**

Le délégué a au minimum les missions suivantes :
- informer et conseiller le responsable du traitement, le sous-traitant et leurs employés sur leurs obligations ;
- contrôler le respect du règlement et des règles internes de protection des données ;
- conseiller, sur demande, sur l'analyse d'impact et en vérifier l'exécution ;
- coopérer avec l'autorité de contrôle ;
- servir de point de contact pour l'autorité de contrôle, y compris pour la consultation préalable.

Source : [CNIL, Chapitre IV du RGPD](https://www.cnil.fr/fr/reglement-europeen-protection-donnees)

## Appel 2 — WebFetch
Entrée : {"url": "https://www.cnil.fr/fr/ce-quil-faut-savoir-sur-lanalyse-dimpact-relative-la-protection-des-donnees-aipd", "prompt": "Liste les neuf critères et la règle des deux critères, et ce que dit la page sur les listes de traitements pour lesquels une AIPD est requise ou non requise."}

**Les neuf critères** (issus des lignes directrices du G29) :

1. Évaluation ou scoring, y compris le profilage
2. Décision automatique produisant un effet légal ou similaire
3. Surveillance systématique
4. Collecte de données sensibles ou hautement personnelles
5. Collecte de données à grande échelle
6. Croisement de données
7. Personnes vulnérables (patients, personnes âgées, enfants, etc.)
8. Usage innovant, impliquant une nouvelle technologie
9. Exclusion du bénéfice d'un droit ou d'un contrat

**La règle des deux critères :** une AIPD est obligatoire si le traitement remplit au moins deux des neuf critères. La page indique aussi qu'elle est obligatoire si le traitement figure sur la liste de la CNIL des opérations soumises à AIPD. Dans l'infographie, un seul critère suffit si l'organisme estime que le traitement présente un risque élevé.

**Les listes de la CNIL :**
- **Liste des traitements soumis à AIPD :** une AIPD est obligatoire pour les opérations qui y figurent.
- **Liste des traitements dispensés d'AIPD :** établie après consultation du CEPD, elle permet de ne pas réaliser d'AIPD pour les opérations qui y figurent.

L'infographie recommande de vérifier d'abord la liste des cas non requis, puis celle des cas requis, et enfin de compter les critères.

## Appel 3 — WebFetch
Entrée : {"url": "https://www.cnil.fr/fr/reglement-europeen-protection-donnees/chapitre2#Article9", "prompt": "Restitue mot à mot l'article 9 paragraphes 1 et 2 (a, g, h) du RGPD."}

**Article 9, paragraphe 1** (texte reconstitué en segments, la limite de 125 caractères par citation imposant ce découpage) :

- « Le traitement des données à caractère personnel qui révèle l'origine raciale ou ethnique, les opinions politiques, »
- « les convictions religieuses ou philosophiques ou l'appartenance syndicale, »
- « ainsi que le traitement des données génétiques, des données biométriques »
- « aux fins d'identifier une personne physique de manière unique, »
- « des données concernant la santé ou des données concernant la vie sexuelle »
- « ou l'orientation sexuelle d'une personne physique sont interdits. »

**Article 9, paragraphe 2, point a)** (interdiction levée par consentement explicite) :

- « la personne concernée a donné son consentement explicite au traitement de ces données à caractère personnel »
- « pour une ou plusieurs finalités spécifiques »

**Article 9, paragraphe 2, point g)** (motifs d'intérêt public important) :

- « le traitement est nécessaire pour des motifs d'intérêt public important, sur la base du droit de l'Union »
- « ou du droit d'un État membre qui doit être proportionné à l'objectif poursuivi, »
- « respecter l'essence du droit à la protection des données et prévoir des mesures appropriées »
- « et spécifiques pour la sauvegarde des droits fondamentaux et des intérêts de la personne concernée. »

**Article 9, paragraphe 2, point h)** (médecine préventive, diagnostics, soins de santé) :

- « le traitement est nécessaire aux fins de la médecine préventive ou de la médecine du travail, de l'appréciation »
- « de la capacité de travail du travailleur, de diagnostics médicaux, de la prise en charge sanitaire ou sociale, »
- « ou de la gestion des systèmes et des services de soins de santé ou de protection sociale »
- « sur la base du droit de l'Union, du droit d'un État membre ou en vertu d'un contrat »
- « conclu avec un professionnel de la santé et soumis aux conditions et garanties visées au paragraphe 3; »

Source : page CNIL « CHAPITRE II - Principes » (RGPD).
