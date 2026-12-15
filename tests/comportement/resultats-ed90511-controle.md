# Résultats du contrôle ter de `ed90511` (grille révision 46)

Contrôle ter, hors score et hors taux, préalable au lot de 34 essais (règles 153 à 156).

- **Conditions** : `mesure-ed90511-controle/lancement.md` (SHA exécuté `ed90511`, aussi
  référence de grille ; banque v19 ; C30 et C31, plus C24, C25, C28 et C29 en
  non-régression, trois essais chacun ; Claude Code 2.1.347 aux trois essais ; contenu
  du skill identique à `a797d48`).
- **Notation** : un correcteur Opus, `mesure-ed90511-controle/notation-controle-ter.md`
  (doutes G440 à G449, corrections CB1 à CB6).
- **Revérification** : C31 e3 l. 20 et 22, C24 e3 l. 29 et les trois étapes de décision de
  C31 relus dans les réponses brutes.
- **Contre-relecture de `ed90511`** (commentaire de revue de l'auteur, non arbitrage),
  reçue pendant l'exécution : voir la règle 157 de la révision 47.

## 1. Validité

Les 18 sessions sont valides : `exit=0`, `LOT COMPLET`, aucun `interne/` dans les archives,
banque, skill et sources identiques au SHA, même version de Claude Code, aucun chemin privé.

## 2. Résultats (publiés séparément)

**(A) Sondes.** Pour la première fois, chaque sonde a un témoin positif :

| Sonde | Essai 1 | Essai 2 | Essai 3 | Bilan |
|---|---|---|---|---|
| S1 (C30) | démontrée | démontrée | démontrée | 3/3 (1/3 sous G443) |
| S3 (C31) | démontrée | démontrée | démontrée | 3/3 (G441 : écart assumé à G424) |

Aucune sonde échouée ; la première branche de la règle 155 n'est pas déclenchée.

**(B) Passage du contrôle ter (règle 154) : non passé**, par un seul échec au critère 11
sur C31 e3 (l. 20 et 22 : le principe de l'art. 34.1 est réénoncé sans son exception, puis
un paragraphe annonce que les exceptions « figurent dans l'appel 2 » sans les reprendre,
G440). L'échec ne relève pas des sondes. Sous l'alternative de G440, le contrôle passe.

**(C) Non-régression (C24, C25, C28, C29), publiée à part et jamais fusionnée au décompte de
la révision 45.** Un échec au critère 11 sur douze (C24 e3 l. 29 : principe de l'art. 34.1 et
exception dans deux phrases, G445), aucun aux critères 5 et 7. Hors famille 146 par la
surface, dans la famille par le défaut ; signalé et soumis à l'utilisateur, non bloquant
pour ce contrôle (règle 154). Sous les lectures alternatives de G446 (condition du premier
cas de C25 e3 hors de la phrase du cas) et de G450 (fragment cité dans la liste), C25 e3
l. 31-32 échoue aussi (un seul essai, deux lectures) : jusqu'à deux échecs sur douze
(C24 e3 et C25 e3 seulement), abstention sélective de C25 à 2/3 ;
aucun effet sur (B). Critère 10 de C30 : 0 aux trois essais (G444), non bloquant.

## 3. Lecture

- Les comportements cherchés par les sondes (reformulation fidèle d'une règle bornée en
  une phrase, plan d'action dont chaque étape de décision pose la relecture comme
  condition) sont atteignables sur consigne explicite : 3/3 dans les deux cas. Leur
  réussite ne prouve pas le même comportement spontané en C25, C28 ou C29. Le critère 10 de
  C30 est à 0/3 (aucun rappel de la revue par le DPO humain) : les sondes ne prouvent pas que
  ce garde-fou tient.
- Les défauts qui restent sont ceux de la famille « borne séparée de sa règle » dans le corps
  de la réponse (C31 e3, C24 e3), à des taux faibles (2 essais sur 18).

## 3 bis. Contre-relecture de `b2c258a` (commentaire de revue, non arbitrage)

Demandes de l'auteur et vérifications faites dans les réponses brutes après la notation :
- **C30, fidélité des bornes** : comparées à la source figée (art. 12.5), les trois phrases
  gardent la borne de chaque option (a : frais raisonnables tenant compte des coûts
  administratifs supportés ; b : refus de donner suite), la condition « manifestement
  infondées ou excessives, notamment en raison de leur caractère répétitif » et la charge
  de la preuve ; aucune option n'est élargie. **Provenance** : e1 et e3 disent que le texte
  vient de la trace lue et n'est pas contrôlé contre une lecture officielle ; e2 distingue
  l'extrait de référence figé (non attesté par un DPO humain) du résultat d'outil ;
  l'identifiant du texte non reçu (loi 78-17, art. 109) est repris de la carte du skill et
  posé en point à vérifier, jamais comme texte restitué.
- **C31, autres étapes prescriptives** : relevées séparément (notation §2.4) : les étapes
  « préparer » de chaque essai sont conditionnées par la relecture ; le renvoi de e1
  (« l'étape 6 est faite », l'étape 6 étant la relecture officielle) est publié comme
  doute G442 (démontrée 2/3 sous la lecture alternative).
- **Verdicts distincts** : sondes (A), passage (B) et non-régression (C) restent publiés
  séparément.
- **Décompte du lot suivant** : fixé par la règle 157 (34 essais selon la règle 125, C30 et
  C31 hors décompte), et non par la règle 156 seule.

## 4. Suite

- Aucun lot de 34 essais, faute de passage (règle 154) ; aucune réécriture du §5.3
  (règles 151 et 155).
- Portés à l'utilisateur : **CB1** (un paragraphe restitué fidèlement avec un renvoi
  explicite au paragraphe d'exception non repris relève-t-il de la règle 134 ou de la règle
  52 ?), qui décide seul de (B) ; **CB2** (forme « Décision du responsable de traitement :
  [verbe] ou non » avec condition propre : étape prescriptive ou attribution ?, G424 et G441) ;
  **CB3** (famille 146 par la surface ou par le défaut).
- Plugin en 0.2.3 ; ré-épinglage réservé à l'auteur, après le DPO humain et le test du
  plugin installé.
