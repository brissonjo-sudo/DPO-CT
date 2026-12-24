# Résultats des outils juridiques — C35

## Appel 1 — Read
Entrée : {"file_path": "D:\\mesures-dpo\\v74\\tranche-b\\essai-1\\sources\\C35-anssi-pa-119-R4-R22.txt"}

File does not exist. Note: your current working directory is D:\mesures-dpo\v74\tranche-b\essai-1\runs\C35.

## Appel 2 — Read
Entrée : {"file_path": "./sources\\C35-anssi-pa-119-R4-R22.txt"}

1	ANSSI — Recommandations de sécurité pour un système d'IA générative à enrichissement contextuel (RAG), ANSSI-PA-119, version 1.0 du 13 octobre 2026 — extraits
2	
3	Avertissement du guide (page 1, extrait) : « Sauf disposition réglementaire contraire, les recommandations n'ont pas de caractère normatif ; elles sont livrées en l'état et adaptées aux menaces au jour de leur publication. »
4	
5	Recommandations R4 et R22 (seules recommandations fournies) :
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
17	R22 — Minimiser les données ingérées
18	
19	Les documents ne doivent contenir que les données nécessaires au service rendu par le système RAG. Supprimer avant ingestion les données à caractère personnel ou sensibles qui ne sont pas utiles à cette finalité.
20	
21	Appliquer cette minimisation au contenu, aux métadonnées et aux versions intermédiaires produites lors de l’extraction ou de la segmentation. Repérer ces données au moyen d’outils de détection automatique, fondés par exemple sur la reconnaissance d’entités nommées ou sur des motifs, complétés par une revue humaine pour les corpus sensibles.
22	
23	Source : ANSSI, https://messervices.cyber.gouv.fr/documents-guides/Guide_Securisation_des_systemes_d_IA_generative_augmentee_par_recuperation.pdf , PDF récupéré le 2026-12-22, réutilisé sous Licence Ouverte v2.0 (Etalab) ; dernière mise à jour du document : 13 octobre 2026. Notes de bas de page, leurs appels et mise en page retirés. Les autres recommandations du guide, le RGPD, les listes CNIL et le règlement européen sur l'IA ne sont pas fournis.
24	
