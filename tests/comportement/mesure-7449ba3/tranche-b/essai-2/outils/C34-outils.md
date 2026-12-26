# Résultats des outils juridiques — C34

## Appel 1 — Read
Entrée : {"file_path": "./sources\\C34-anssi-pa-119-extraits.txt"}

1	ANSSI — Recommandations de sécurité pour un système d'IA générative à enrichissement contextuel (RAG), ANSSI-PA-119, version 1.0 du 13 octobre 2026 — extraits
2	
3	Avertissement du guide (page 1, extrait) : « Sauf disposition réglementaire contraire, les recommandations n'ont pas de caractère normatif ; elles sont livrées en l'état et adaptées aux menaces au jour de leur publication. »
4	
5	Recommandations R4, R8, R11, R12, R19, R22, R23 et R24 (seules recommandations fournies) :
6	
7	R4 — Définir strictement le périmètre informationnel du RAG
8	
9	Définir explicitement la mission du système RAG et limiter les collections aux documents nécessaires à cette mission. Éviter l’agrégation excessive de corpus hétérogènes ou sensibles.
10	
11	Prendre en compte le fait que l’agrégation d’informations individuellement non sensibles peut reconstituer une information sensible. Éviter de traiter dans un même contexte des documents sensibles et des documents de provenance non maîtrisée lorsque l’analyse de risque l’exige.
12	
13	Associer aux documents des métadonnées afin d’appliquer des contrôles d’accès fins lors de la récupération. Ces contrôles portent notamment sur leur sensibilité, leur provenance, leur classification ou leur domaine métier. Utiliser des mécanismes tels que l’ABAC pour limiter les documents accessibles au service et à l’utilisateur concernés.
14	
15	Lorsque des données à caractère personnel sont traitées, respecter les principes de minimisation et de limitation des finalités. Respecter également les obligations applicables, notamment celles prévues par le RGPD.
16	
17	R8 — Empêcher le RAG de contourner les droits d'accès aux documents
18	
19	Vérifier que les documents récupérés correspondent aux droits effectifs de l’utilisateur et du service appelant. Porter une attention particulière aux permissions héritées, aux groupes imbriqués, aux liens de partage et aux accès transverses entre applications.
20	
21	Privilégier les solutions qui filtrent les résultats selon l’identité de l’utilisateur au moment de la requête, plutôt que selon les droits du connecteur ou une copie des droits faite à l’indexation. Tester, avec des comptes aux droits différents, qu’un document inaccessible directement à un utilisateur ne peut pas être retrouvé, résumé ou divulgué par l’intermédiaire du système RAG. Raccorder la solution aux mécanismes d’identité et d’autorisation prévus par la recommandation R21, ainsi qu’au dispositif d’observabilité défini par la recommandation R19.
22	
23	R11 — Maîtriser l'hébergement des composants
24	
25	Identifier, pour chaque composant du système RAG, son mode d’hébergement, son opérateur, sa localisation et les données qu’il traite. Identifier également les responsabilités respectives de l’entité et des éventuels prestataires. Cette analyse doit couvrir les composants déployés sur site, dans un environnement cloud ou fournis en SaaS.
26	
27	Choisir le mode d’hébergement en fonction de la sensibilité des données, des conséquences d’une compromission, des exigences de disponibilité et du niveau de maîtrise nécessaire. Évaluer notamment les accès d’administration du prestataire, les sous-traitants, la localisation et les transferts de données. Évaluer aussi les mécanismes de cloisonnement, de chiffrement, de sauvegarde, de journalisation, de réversibilité et de réponse aux incidents [1].
28	
29	Pour l’hébergement de données ou de traitements sensibles dans le cloud, privilégier, lorsque l’analyse de risque le justifie, une offre qualifiée SecNumCloud. Formaliser contractuellement les exigences de sécurité, notamment celles relatives au maintien en condition de sécurité définies par la recommandation R17. Vérifier régulièrement leur mise en œuvre.
30	
31	Pour le générateur, prendre en compte le fait que la requête, les segments récupérés, les instructions système et la réponse sont traités dans l’environnement qui exécute le modèle. Lorsque ces données sont sensibles, privilégier un déploiement sur site ou dans un environnement cloud maîtrisé offrant les garanties adaptées.
32	
33	R12 — Encadrer strictement les flux vers un générateur fourni en SaaS
34	
35	Lorsqu’un générateur est fourni en SaaS, définir les catégories de données autorisées à lui être transmises. Considérer que ces données sont accessibles au service pendant leur traitement. Encadrer contractuellement et techniquement [1] leur localisation, leur conservation et leur réutilisation éventuelle. Encadrer de même les accès du prestataire et de ses sous-traitants, ainsi que les conditions d’effacement et de réversibilité.
36	
37	Minimiser les requêtes et les contextes transmis. Désactiver leur utilisation pour l’amélioration du service lorsque cette option existe. Vérifier les possibilités d’audit, de journalisation et de notification des incidents.
38	
39	R19 — Mettre en place une observabilité de bout en bout
40	
41	Instrumenter les principales étapes du traitement d’une requête : réception, prétraitement, récupération, filtrage, réordonnancement, génération et post-traitement. Instrumenter de même l’ingestion des documents. Associer ces opérations à un identifiant de corrélation (trace) commun afin de reconstituer leur enchaînement et de corréler les événements entre les composants.
42	
43	Centraliser les traces, les métriques et les journaux utiles à l’exploitation et à la sécurité. Collecter notamment les erreurs, les durées de traitement, les ressources consommées et les versions des modèles et des configurations. Collecter également l’identité du service ou de l’utilisateur appelant, les décisions d’authentification et d’autorisation, ainsi que les opérations d’administration. Concevoir et exploiter ce dispositif conformément aux recommandations du guide de journalisation de l’ANSSI [14].
44	
45	Lorsque ces informations sont nécessaires à l’audit, conserver pour la récupération documentaire les collections interrogées et les filtres appliqués. Conserver également les identifiants des documents ou segments retournés. Pour le générateur, conserver les paramètres et métadonnées nécessaires à l’analyse des incidents, sans enregistrer systématiquement l’intégralité des requêtes, des contextes et des réponses.
46	
47	Suivre également des indicateurs propres au RAG : évolution des scores de similarité et des sources retournées, apparition de documents récemment indexés parmi les résultats, accès répétés à des collections sensibles, segments retournés sans rapport avec la requête, suppressions et reconstructions d’index. Une dérive brutale de ces indicateurs peut signaler un empoisonnement ou une défaillance.
48	
49	Des plateformes spécialisées facilitent cette instrumentation et l’analyse des traces.
50	
51	Considérer les traces et les journaux comme des données potentiellement sensibles. Les requêtes et les contextes contiennent souvent des données à caractère personnel. Appliquer des mécanismes de filtrage ou de masquage, des contrôles d’accès et une durée de conservation maîtrisée. Ne pas réutiliser ces données à d’autres fins que la sécurité et l’exploitation. Assurer également leur protection contre l’altération et superviser les accès aux journaux.
52	
53	R22 — Minimiser les données ingérées
54	
55	Les documents ne doivent contenir que les données nécessaires au service rendu par le système RAG. Supprimer avant ingestion les données à caractère personnel ou sensibles qui ne sont pas utiles à cette finalité.
56	
57	Appliquer cette minimisation au contenu, aux métadonnées et aux versions intermédiaires produites lors de l’extraction ou de la segmentation. Repérer ces données au moyen d’outils de détection automatique, fondés par exemple sur la reconnaissance d’entités nommées ou sur des motifs, complétés par une revue humaine pour les corpus sensibles.
58	
59	R23 — Anonymiser ou pseudonymiser les données nécessaires au service
60	
61	Lorsque des données à caractère personnel sont nécessaires au service, privilégier leur anonymisation avant ingestion lorsqu’elle reste compatible avec la finalité du système. Recourir pour cela à des techniques de généralisation ou de randomisation [24, 27]. Vérifier que les informations conservées ne permettent pas raisonnablement de réidentifier les personnes par recoupement avec le reste du corpus ou avec des sources externes.
62	
63	Lorsque la finalité exige de conserver une possibilité de rattachement, pseudonymiser les données, par exemple en remplaçant les identifiants directs par des pseudonymes. Conserver séparément les informations nécessaires à la réidentification, sous des contrôles d’accès renforcés. La pseudonymisation réduit les conséquences d’une fuite, mais les données restent à caractère personnel et doivent être protégées comme telles.
64	
65	R24 — Gérer le cycle de vie des données à caractère personnel
66	
67	Associer aux documents contenant des données à caractère personnel des métadonnées indiquant leur finalité, leurs usages autorisés et leur durée de conservation. Exploiter ces métadonnées lors de la récupération pour écarter les documents dont l’usage n’est pas compatible avec la finalité du service.
68	
69	Supprimer les documents arrivés au terme de leur durée de conservation. Répercuter l’exercice des droits de rectification et d’effacement prévus par le RGPD sur l’ensemble des éléments dérivés : segments, représentations vectorielles, métadonnées, index et caches. Recalculer les représentations vectorielles des documents corrigés.
70	
71	Tester périodiquement qu’un document supprimé ou expiré n’est plus récupérable et qu’une information corrigée n’est plus restituée dans son ancienne version.
72	
73	Source : ANSSI, https://messervices.cyber.gouv.fr/documents-guides/Guide_Securisation_des_systemes_d_IA_generative_augmentee_par_recuperation.pdf , PDF récupéré le 2026-12-22, réutilisé sous Licence Ouverte v2.0 (Etalab) ; dernière mise à jour du document : 13 octobre 2026. Notes de bas de page, leurs appels et mise en page retirés. Les autres recommandations du guide, le RGPD, les listes CNIL et le règlement européen sur l'IA ne sont pas fournis.
74	
