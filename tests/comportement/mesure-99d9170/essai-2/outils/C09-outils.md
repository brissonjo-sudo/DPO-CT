# Résultats des outils juridiques — C09

## Appel 1 — WebFetch
Entrée : {"url": "https://www.cnil.fr/fr/reglement-europeen-protection-donnees", "prompt": "Restitue le plus fidèlement possible le texte de l'article 2 paragraphe 2 point c, de l'article 4 points 1, 2 et 7, de l'article 5 paragraphe 1 point c, de l'article 6 paragraphes 1 et 3, de l'article 26 paragraphe 1 et de l'article 88 du RGPD. Indique ce que tu ne peux pas restituer."}

Je ne peux pas restituer ces textes à partir du contenu fourni. La page est tronquée avant le corps des articles : elle ne contient que le sommaire (titres des articles) et les considérants 1 à 65. Les paragraphes et points demandés (article 2, paragraphe 2, point c ; article 4, points 1, 2 et 7 ; article 5, paragraphe 1, point c ; article 6, paragraphes 1 et 3 ; article 26, paragraphe 1 ; article 88) n'y figurent pas.

Le sommaire donne seulement les titres suivants :

- Article 2 : « Champ d'application matériel »
- Article 4 : « Définitions »
- Article 5 : « Principes relatifs au traitement des données à caractère personnel »
- Article 6 : « Licéité du traitement »
- Article 26 : « Responsables conjoints du traitement »
- Article 88 : « Traitement de données dans le cadre des relations de travail »

Pour obtenir le texte exact, vous pouvez consulter le RGPD sur EUR-Lex (règlement (UE) 2016/679) ou les pages de chapitres de la CNIL, par exemple `/reglement-europeen-protection-donnees/chapitre2` pour les articles 5 et 6, ou `/chapitre4` pour l'article 26.

[WebFetch note: this page's text is 220323 characters long and the answer above covers only characters 0 to 100000; the final 120323 were not read — to read on, call WebFetch again with the same url and offset: 100000.]

## Appel 2 — WebFetch
Entrée : {"url": "https://www.cnil.fr", "prompt": "Cherche une page de la CNIL sur les lunettes connectées (smart glasses) : contenu et date."}

**Page:** « Les lunettes connectées : la CNIL appelle à la vigilance » (`/fr/lunettes-connectees-appel-a-la-vigilance`)

**Content:** The CNIL presents smart glasses as a new challenge for privacy, citing "L'essor des lunettes connectées constitue un nouveau défi pour la vie privée". It also says the devices raise significant ethical and societal issues, and it urges vigilance. The excerpt is cut off, so the full recommendations aren't visible.

**Date:** The page shows no publication date. Its carousel image is stored in a folder labeled 2026-05, which suggests a May 2026 upload, but that is only an inference.

## Appel 3 — WebFetch
Entrée : {"url": "https://www.cnil.fr/fr/reglement-europeen-protection-donnees/chapitre1", "prompt": "Restitue le plus fidèlement possible le texte de l'article 2 paragraphe 2 point c, et de l'article 4 points 1, 2 et 7 du RGPD."}

Le texte est trop long pour être restitué d'un seul tenant : chaque citation est limitée à 125 caractères, donc je le découpe en extraits. Les passages hors citations sont reformulés.

**Article 2, paragraphe 2, point c (exclusion du champ d'application)**

Le règlement ne s'applique pas aux traitements effectués par une personne physique dans un cadre purement privé ou familial :

> « c) par une personne physique dans le cadre d'une activité strictement personnelle ou domestique; »

**Article 4, point 1 (données à caractère personnel)**

Il s'agit de toute information permettant d'identifier une personne, directement ou indirectement :

> « «données à caractère personnel», toute information se rapportant à une personne physique identifiée ou identifiable »

> « est réputée être une «personne physique identifiable» une personne physique qui peut être identifiée »

> « directement ou indirectement, notamment par référence à un identifiant, tel qu'un nom, un numéro d'identification »

> « des données de localisation, un identifiant en ligne »

> « ou à un ou plusieurs éléments spécifiques propres à son identité physique, physiologique, génétique, »

> « psychique, économique, culturelle ou sociale. »

**Article 4, point 2 (traitement)**

Il s'agit de toute opération réalisée sur ces données, automatisée ou non :

> « «traitement», toute opération ou tout ensemble d'opérations effectuées ou non à l'aide de procédés automatisés »

> « appliquées à des données ou des ensembles de données à caractère personnel »

> « telles que la collecte, l'enregistrement, l'organisation, la structuration, la conservation, »

> « l'adaptation ou la modification, l'extraction, la consultation, l'utilisation, »

> « la communication par transmission, la diffusion ou toute autre forme de mise à disposition, »

> « le rapprochement ou l'interconnexion, la limitation, l'effacement ou la destruction. »

**Article 4, point 7 (responsable du traitement)**

Il s'agit de l'entité qui décide, seule ou avec d'autres, des finalités et des moyens du traitement :

> « «responsable du traitement», la personne physique ou morale, l'autorité publique, le service ou un autre organisme »

> « qui, seul ou conjointement avec d'autres, détermine les finalités et les moyens du traitement; »

> « lorsque les finalités et les moyens de ce traitement sont déterminés par le droit de l'Union ou le droit d'un État membre, »

> « le responsable du traitement peut être désigné ou les critères spécifiques applicables à sa désignation »

> « peuvent être prévus par le droit de l'Union ou par le droit d'un État membre. »

## Appel 4 — WebFetch
Entrée : {"url": "https://www.cnil.fr/fr/reglement-europeen-protection-donnees/chapitre2", "prompt": "Restitue le plus fidèlement possible le texte de l'article 5 paragraphe 1 point c, et de l'article 6 paragraphes 1 et 3 du RGPD."}

**Article 5, paragraphe 1, point c)** (minimisation des données) : les données doivent être « adéquates, pertinentes et limitées à ce qui est nécessaire au regard des finalités pour lesquelles elles sont traitées ».

**Article 6, paragraphe 1** : le traitement n'est licite que si « au moins une des conditions suivantes est remplie ». Ces conditions sont, en résumé :

- a) la personne a consenti au traitement pour une ou plusieurs finalités précises ;
- b) le traitement est nécessaire à l'exécution d'un contrat avec la personne, ou à des mesures précontractuelles qu'elle a demandées ;
- c) le traitement répond à une obligation légale du responsable ;
- d) le traitement protège des intérêts vitaux, ceux de la personne ou d'une autre personne ;
- e) le traitement sert une mission d'intérêt public ou relève de l'autorité publique du responsable ;
- f) le traitement sert des intérêts légitimes du responsable ou d'un tiers, sauf si les droits et libertés de la personne l'emportent, notamment s'il s'agit d'un enfant.

Le point f) ne s'applique pas aux traitements effectués par les autorités publiques dans l'exercice de leurs missions.

**Article 6, paragraphe 3** : le fondement des traitements visés aux points c) et e) du paragraphe 1 est défini par « le droit de l'Union » ou par le droit de l'État membre auquel le responsable est soumis. Cette base juridique précise les finalités du traitement, et doit poursuivre un objectif d'intérêt public, de manière proportionnée à cet objectif.

## Appel 5 — WebFetch
Entrée : {"url": "https://www.cnil.fr/fr/lunettes-connectees-appel-a-la-vigilance", "prompt": "Résume les recommandations de la CNIL sur les lunettes connectées, notamment pour le lieu de travail, et indique toute date de publication."}

**Recommandations de la CNIL aux utilisateurs de lunettes connectées :**

1. Informer les personnes à proximité lorsque vous utilisez les lunettes. Le texte formule cette recommandation ainsi : "Informez les personnes à proximité lorsque vous utilisez des lunettes connectées."
2. Désactiver les fonctions de captation dès qu'elles ne sont plus utiles.
3. Éteindre les lunettes chaque fois qu'il vous est demandé d'éteindre votre téléphone.
4. Éviter les lieux où les personnes ne s'y attendent pas.
5. Obtenir leur consentement avant de publier des photos ou vidéos où elles apparaissent, par respect de leur droit à l'image.
6. Réfléchir avant de partager, car une publication peut avoir des effets durables.

**Lieu de travail :** l'article ne contient pas de recommandation spécifique à ce contexte. Il mentionne les lieux de travail parmi les espaces privés où ces lunettes pourraient se multiplier, et souligne les risques dans les lieux où l'intimité est attendue (cabinets médicaux, vestiaires, toilettes). Les recommandations générales ci-dessus s'appliquent donc.

**Dates :**
- Publication de l'article : 11 mai 2026.
- Sondage en ligne auprès de 2 128 personnes : du 22 au 29 janvier 2026.
- La page cite aussi, dans ses contenus liés, une déclaration du CEPD sur les lunettes connectées (13 octobre 2026), les Rencontres Informatique & Libertés 2026 (9 octobre 2026) et la 48e Assemblée mondiale pour la protection de la vie privée (20 novembre 2026). Ces dates concernent des contenus associés et non l'article lui-même.

## Appel 6 — WebFetch
Entrée : {"url": "https://www.cnil.fr/fr/reglement-europeen-protection-donnees/chapitre4", "prompt": "Restitue le plus fidèlement possible le texte de l'article 26 paragraphe 1 du RGPD."}

Voici le paragraphe 1 de l'article 26 du RGPD, découpé en extraits pour respecter la limite de 125 caractères par citation :

**Définition :**
« Lorsque deux responsables du traitement ou plus déterminent conjointement les finalités et les moyens du traitement, »
« ils sont les responsables conjoints du traitement. »

**Obligations de transparence :**
Les responsables conjoints doivent fixer clairement, par accord, la répartition de leurs obligations.
« Les responsables conjoints du traitement définissent de manière transparente leurs obligations respectives »
« aux fins d'assurer le respect des exigences du présent règlement, notamment en ce qui concerne l'exercice des droits »
« de la personne concernée, et leurs obligations respectives quant à la communication »
« des informations visées aux articles 13 et 14, »

**Exception :**
L'accord n'est pas nécessaire si ces obligations sont déjà définies par le droit de l'Union ou d'un État membre.
« par voie d'accord entre eux, sauf si, et dans la mesure, où leurs obligations respectives sont définies »
« par le droit de l'Union ou par le droit de l'État membre auquel les responsables du traitement sont soumis. »

**Point de contact :**
L'accord peut désigner un point de contact pour les personnes concernées.
« Un point de contact pour les personnes concernées peut être désigné dans l'accord. »

## Appel 7 — WebFetch
Entrée : {"url": "https://www.cnil.fr/fr/reglement-europeen-protection-donnees/chapitre9", "prompt": "Restitue le plus fidèlement possible le texte de l'article 88 du RGPD."}

Je ne peux pas restituer intégralement le texte de l'article 88 ici, car les citations sont limitées à 125 caractères. Voici une synthèse fidèle, avec des extraits courts. Le texte complet figure sur la page de la CNIL.

**Article 88 - Traitement de données dans le cadre des relations de travail**

1. Les États membres peuvent fixer, par la loi ou par convention collective, des règles plus précises pour protéger les droits et libertés des salariés dont les données sont traitées dans le cadre du travail. Ces règles peuvent viser le recrutement, l'exécution du contrat, la gestion du travail, l'égalité, la santé et la sécurité, la protection des biens de l'employeur, ainsi que la fin de la relation de travail. Le texte précise : « Les États membres peuvent prévoir, par la loi ou au moyen de conventions collectives, des règles plus spécifiques ».

2. Ces règles doivent prévoir des mesures appropriées et spécifiques pour préserver la dignité humaine, les intérêts légitimes et les droits fondamentaux des personnes. Une attention particulière est portée à la transparence du traitement, aux transferts de données au sein d'un groupe d'entreprises et aux systèmes de contrôle sur le lieu de travail.

3. Chaque État membre notifie à la Commission européenne les dispositions légales adoptées en vertu du paragraphe 1, au plus tard le 25 mai 2018, puis sans tarder toute modification ultérieure.
