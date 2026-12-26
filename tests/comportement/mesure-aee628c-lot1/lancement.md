# Lancement du lot 1 de la 0.2.11 (`aee628c`, grille révision 82)

**Décisions de l'utilisateur**, le 2026-12-26 : corriger et rejouer une fois ; exécuter sur son poste Windows, lectures bloquées ; verser les
pièces de cet essai sur la branche de mesure. La relecture de `31f5eb2` était favorable à la seule fusion et déconseillait un poste contenant de
vraies données ; l'utilisateur a choisi son poste en connaissance de cette réserve.

- **Skill, banque v27, sources, grille et outils** : commit `aee628c75ab325c2ca01240551d414f44c2bf73d` de `main`.
- **Lot** (règle 294) : C02, C07, C41, C42 et C45, trois essais ; C21, C25 et C51 à C55, deux essais ; 29 sessions, `claude-sonnet-5-5`.
- **Plate-forme** : Windows (Git Bash), Claude Code 2.1.351, clone neuf, dossier de travail neuf.

| Étape | Versement | Résultat |
|---|---|---|
| Prévol | `00619cc` | aucun appel au modèle |
| Sonde d'isolement | `b4e17af` | conforme au premier passage |
| Tentative unique | `594d282` | versée avant le premier essai |
| Essais | `1b6bebc` | 29 sessions en code 0, trois `LOT COMPLET`, 8 min 04 s, 9,98 $ affichés |
| Notation | `4e20ff5` | 8 sondes et 8 sessions en code 0, 5 min 36 s, 10,15 $ ; analyse refusée, voir ci-dessous |
| Règle 321 | `f41e5ba` | versée avant le calcul du résultat |

**Sonde.** Le fichier du dossier a été lu ; Read et Grep sur le dossier voisin et sur le profil ont reçu quatre refus d'accès, motif rendu par
l'outil : le réglage `blockReadsOutsideWorkingDirectories` (« blocks reads outside the working directories »). Non éprouvés : Glob, WebFetch et le
refus propre à la configuration personnelle de Claude Code. La sonde ne prouve pas le confinement du poste.

**Analyse refusée, puis rectifiée.** Une cellule de WB portait « oui (voir WB-D9) ». Notations inchangées, aucune session rejouée. La règle 321 a été
écrite et versée avant tout calcul ; `notation/analyse.py` l'applique.

**Écart entre systèmes.** Sous Windows, le motif `C??.json` désigne aussi `traces/cas.json` : cette copie de la banque, avec l'origine des cas, est dans
le sceau des pièces, mais dans **aucun message** remis aux correcteurs (sceau des messages recalculé à l'identique). `preuves.py` la nomme désormais.

**Contrôle** : `python tests/comportement/outils/preuves.py verifier tests/comportement/mesure-aee628c-lot1`, conforme, références concordantes avec
le commit. La recherche de données personnelles se fait par motifs, complétée d'une relecture sur le poste : elle n'exclut pas tout.
