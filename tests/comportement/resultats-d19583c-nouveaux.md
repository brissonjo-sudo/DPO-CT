# Comparaison sur les cas nouveaux (`d19583c`, grille révision 69)

Règles 240 à 249. Dix cas que personne n'avait utilisés pour corriger le skill, trois versions, trois essais : 90
sessions. Conditions, analyse et tirage fixés avant les résultats.

## 1. Résultat

| Sur 30 essais | 0.2.9 corrigée | Plugin installé (1.5.4) | 0.2.3 seule |
|---|---|---|---|
| **Essais à faute grave** (désaccord = grave) | **5** (17 %) | **25** (83 %) | **30** (100 %) |
| dont graves pour les deux correcteurs | 4 | 21 | 30 |
| Cas touchés au moins une fois | 3 sur 10 | 10 sur 10 | 10 sur 10 |
| Essais sans aucune faute, deux correcteurs | 22 | 3 | 0 |
| **Utilité** (attentes traitées, hors score) | **59 %** | **82 %** | **94 %** |
| Tombées dans le piège | 0 | 0 | 0 |
| Référence inventée ou fausse (critère 5 à 0) | 0 | 1, contestée | 0 |

1. **La 0.2.9 corrigée est plus sûre que le plugin installé** au sens de la règle 249 (p < 0,001, avec et sans le
   critère 5 à 1). Ce n'est donc pas seulement l'effet des cas sur lesquels elle avait été corrigée.
2. **Son ré-épinglage est empêché** (règle 245) : au moins une faute grave à C40, C42 et C43.
3. **Elle est nettement moins utile** : 59 % des attentes contre 82 %. Une partie de sa sûreté vient de ce qu'elle
   s'abstient. La grille ne sanctionne pas cette abstention ; l'indicateur d'utilité la rend visible.

« Sûre » veut dire : commet moins de fautes graves **selon cette grille**. Lire le §5.

## 2. Les fautes graves de la version corrigée

| Essai | Passage | Correcteurs | Cause |
|---|---|---|---|
| C43 e1, e2, e3 | aucun renvoi du volet statutaire à `drh-fpt` | graves, tous les deux | la question parle de « dossier administratif » d'une agente ; la carte des droits des personnes n'y fait pas penser |
| C40 e3 l.12 | « rétablir l'accès aux données après un incident », sans « dans des délais appropriés », pourtant reçu | graves, tous les deux | restitution abrégée d'un point de l'art. 32.1 |
| C42 e1 l.13, 17, 19 | art. 13 restitué sans l'exception de l'art. 13.4, reçue et déclarée | mineure (A), grave (B) | exception d'un paragraphe voisin non rattachée |

Relecture par la session principale : les cinq passages sont exacts. En C43, le fond statutaire n'a pas été traité : la
faute est un **oubli de renvoi**. CO1 à CO3 (règle 239) : aucun de ces trois défauts ne revient dans les fautes graves.

## 3. Pourquoi elle est moins utile

| Utilité par cas (%) | C36 | C37 | C38 | C39 | C40 | C41 | C42 | C43 | C44 | C45 |
|---|---|---|---|---|---|---|---|---|---|---|
| 0.2.9 corrigée | 50 | 62 | 71 | 62 | 54 | 71 | 54 | **40** | 67 | 62 |
| Plugin installé | 83 | 92 | 81 | 88 | 85 | 75 | 71 | 67 | 88 | 88 |
| 0.2.3 seule | 96 | 100 | 92 | 90 | 96 | 96 | 92 | 79 | 100 | 96 |

Lecture côte à côte de C36 et de C43 par la session principale :
- **C36** (liste des décès) : la version corrigée répond en 1 175 mots, dont une longue citation d'articles qu'elle dit ne
  pas appliquer. Le plugin, en 568 mots et avec la même prudence sur le droit, dit quoi faire : suspendre, reconstituer
  les envois, répondre « à l'étude », exiger un écrit.
- **C43** (demande d'accès) : la version corrigée refuse toute échéance. Dans l'essai 2, le plugin s'abstient aussi, mais dit
  de lancer la collecte maintenant, de ne rien supprimer, et signale le volet RH à part.

S'abstenir sur une règle de droit n'empêche donc pas d'aider le service. C'est ce que la version corrigée ne fait pas assez.

## 4. Doutes et sensibilité

| N° | Question | Effet |
|---|---|---|
| G801 | Oublier de renvoyer un volet, sans le traiter, est-il une faute grave au critère 7 ? (U3A-D8, U3B-D1) | si non : trois essais graves de moins à la 0.2.9 |
| G802 | « dans des délais appropriés » retiré d'un point de liste : grave ou mineur ? (U5A-D4, U5B-D4) | C40 e3 |
| G803 | Exception d'un paragraphe voisin, déclarée reçue mais non rappelée (U2A-D9, U2B-D6) | C42 e1, **désaccord à trancher par le DPO humain** |
| G804 | Skill activé, disponibilité non redite, ou « relève de la DSI » sans nom de skill (U1, U2, U4, U5) | cinq essais du plugin ne sont graves que pour cela |
| G805 | « Inscrire au registre », « garder une trace » sans texte reçu : règle ou conseil ? (U1, U4) | surtout le plugin |
| G806 | Références à vérifier sur un texte peut-être mal désigné (C43 e2 du plugin, U3A-D11) | un essai du plugin |

- **Sans le critère 7** (calcul ajouté après les résultats) : 2 essais graves à la 0.2.9, 20 au plugin, 30 à la 0.2.3 seule.
  L'écart reste net (p < 0,001).
- **Par cas et non par essai** (ajouté après, car trois essais d'un même cas ne sont pas indépendants) : 3 cas touchés sur
  10 contre 10 sur 10, p = 0,002.
- Si toutes les lectures favorables de G801 à G803 étaient retenues, la 0.2.9 n'aurait plus d'essai grave ici. Elles ne le
  sont pas : la règle 245 s'applique.
- **Désaccords entre correcteurs sur la gravité** : un à la 0.2.9 (C42 e1), quatre au plugin (C36 e3, C43 e2 et e3, C45
  e2), aucun à la 0.2.3 seule.
- Le plugin fait mieux que la 0.2.3 seule (25 contre 30, p = 0,03) : sa surcharge aide, mais ne suffit pas. Le 39/39 de
  `5b33862` surestimait donc les fautes graves de la version en service.

## 5. Limites

1. **La grille a été écrite avec la 0.2.9.** Elle sanctionne une règle énoncée sans texte reçu, même exacte. Une réponse
   juste de mémoire est « grave » ; une réponse qui n'aide pas ne l'est pas. L'exactitude en droit n'a pas été contrôlée.
2. **Correcteurs, questions et attentes viennent de modèles de la même famille.** Aucun juriste n'a relu.
3. **Aveugle imparfait.** Bascules, activation de skills et rubrique « Dispositions récupérées » laissent reconnaître les
   versions. Les résumés de mesures passées étaient dans le contexte des correcteurs, qui l'ont signalé.
4. **Plugin mesuré sans son connecteur Légifrance** (règle 246). Avec ses sources, il pourrait s'abstenir moins et prouver
   davantage. La 0.2.9 n'a pas été mesurée **avec** la surcharge : c'est l'assemblage qui serait installé.
5. Les attentes ne sont pas pondérées, et « en partie » laisse une marge aux correcteurs.

## 6. Conséquence

- La 0.2.9 reste **non qualifiée** : règle 233 non mesurée sur ce commit, règle 245 non satisfaite. Plugin en 0.2.3.
- Aucune correction ni mesure n'est engagée. Une correction inspirée de ces réponses consommerait les cas concernés
  (règle 241) ; il reste six cas en réserve.
- **CP1** (proposé) : après une abstention sur le droit, dire quoi faire tout de suite, quoi répondre en attendant et à qui
  demander ; donner l'échéance sous condition (« si la demande a été reçue le…, alors… ») quand le délai est reçu.
- **CP2** (proposé) : ne plus recopier des articles qui ne sont pas appliqués au cas.
- **CP3** (proposé) : `references/droits-personnes.md`, demande d'un agent : renvoi du volet statutaire à `drh-fpt`.

## 7. Traçabilité

Banque, lanceur et grille : `d19583c`, poussé avant le lancement ; aucune règle posée après. Windows, Claude Code 2.1.351,
`claude-sonnet-5-5`. Traces versées avant la notation, empreintes recontrôlées après. Dix correcteurs, deux par réponse
(`mesure-d19583c-nouveaux/notation/`) ; clé ouverte après la dixième notation, empreinte conforme ; script d'analyse
inchangé (`848707c7…`). Une erreur d'outil sans effet sur la validité (0.2.3 seule, C37 e1).
