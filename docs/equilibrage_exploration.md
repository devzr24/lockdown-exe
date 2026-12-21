# Exploration · repères de carte et équilibre

## Placements

Les positions sont en centimètres dans `L_Night1_3D`. Lecture des triplets stockés dans la carte locale, recoupée avec le [montage des cloisons et des seuils](../tools/tests/room.py), les [placements des groupes](placements_salle_3D.csv) et le [script de pose du chariot](../tools/tests/n_troll2.py). Les nouveaux acteurs sont des cibles de montage calculées depuis ces repères. Le lancement de l’éditeur en lecture seule n’a produit ni journal ni relevé. Les profils effectifs, la visée en jeu et le comportement des groupes restent à vérifier via la [recette](recette_exploration.md).

| Repère | Coordonnées |
|---|---|
| Départ | (600, 520, 92) |
| B1–B2, B2–B3, B3–B4 | (1200, 600, 0), (2400, 600, 0), (3000, 1200, 0) |
| B4–B5, B5–B6 | (2400, 1800, 0), (1200, 1800, 0) |
| G1 | (2940, 520, 0), (3060, 600, 0) |
| G2 | (1720, 1860, 0), (1800, 1740, 0), (1880, 1840, 0) |
| Bureau, chariot, commande serveur actuelle en B1 | (115, 800, 0), (3315, 2085, 0), (1100, 700, 0) |

- **Acteurs.** Les trois identifiants du [CSV des interactifs](placements_exploration_acteurs.csv) correspondent à `DT_Loot`. Tant que les supports ne sont pas posés, utiliser un support provisoire ou l’instance de test B2 au sol à (1800, 1000, 0). Une fois les modèles en place, régler Z sur le plateau réel. Viser le composant interactif à hauteur d’yeux. Le composant de visée répond au canal du trace du pawn et ignore Pawn. Les meshes décoratifs et le compteur ne capturent pas le trace.
- **Passage B5 → B4.** Réserver l’axe du seuil autour de (2400, 1800). Le plan donne une baie de 420 cm entre Y=1590 et Y=2010. Garder ce passage et ses approches libres de X=2050 à X=2850. L’armoire et les rayonnages sont au nord, le chariot loin à l’est, et les deux points d’interaction concernés restent hors de cette bande. Pour G2, contrôler les trois trajectoires et le fonctionnement porte fermée puis ouverte, pas seulement le passage du pawn.
- **Panneaux du sas et levier.** L’étape 3 place les deux panneaux à (2745, 1130, 140) et (2830, 1130, 140), à portée depuis Y=1050. Contrôler la séparation avec le levier du conduit B3–B6 à (2650, 1124) et le volet mobile de la porte. Le levier B2–B3 côté B3 est en (2476, 310, 0), en miroir du levier historique (2324, 310, 0) autour de X=2400, face +X, yaw 0°. Les deux leviers pilotent le même `DoorId = b2 b3`.
- **Décor après les étapes 2 à 5.** Monter [les repères par zone](placements_exploration_decor.csv), régler les faces d’après le pivot réellement importé et limiter la paroi du couloir à l’intérieur de B2. Le chariot est déjà placé. Le tableau et la baie de B6 partent des maillages existants. La pose et les collisions des modèles téléchargés sont à contrôler au montage.

## Marche à 150 cm/s

Calcul à la main par projection au sol. Pour chaque segment, longueur = √(ΔX² + ΔY²) et temps = longueur ÷ 150. Le tracé passe par les seuils, les points où le joueur se tient pour interagir et le détour de la batterie B4. Il ne comprend ni les animations du groupe, ni les hésitations. Coordonnées données sous la forme (X, Y).

| Segment | Points traversés | Distance | Temps cumulé |
|---|---|---:|---:|
| B1 → B3, avec batterie B2, jusqu’à G1 | (600,520) → (1200,600) → (1800,890) → (2400,600) → (3020,690) | 2 565 cm | 17,1 s |
| G1 → panneau → B4 | (3020,690) → (2740,970) → (3000,1200) → (3170,1640) | 1 215 cm | 25,2 s |
| B4 → batterie du chariot → G2 en B5 | (3170,1640) → (3210,1970) → (2400,1800) → (1950,1900) | 1 621 cm | 36,0 s |
| G2 → B4 | (1950,1900) → (2400,1800) → (2800,1820) | 861 cm | 41,7 s |

Avec **15 s d’interactions et d’attente** comme hypothèse de travail, atteindre G2 prend **51 s avec le sas payé** et **71 s en manuel**. Le retour du joueur en B4 arrive vers **57 s ou 77 s**. Ajouter la durée observée de l’arrivée de G1 si le joueur l’attend davantage et celle du détour facultatif vers l’armoire B5. Le chrono de 300 s laisse 249 ou 229 s au moment de rencontrer G2 dans ces hypothèses. Budget énergétique du chemin payé avec un verrou local avant le sas : 20 → 45 → 35 → 5 → 20. Avec un verrou de plus avant le sas : 25 au panneau après B2, puis 40 après la commande manuelle et la batterie B4. [Valeurs de Night1_Explo](../data/DT_Balance.csv)

## Pression de l’infection

Le montage de la simulation teste une cible au plus une fois par pas quand un voisin infecté lui est relié par une porte ouverte. Une réussite augmente le niveau de 1. Le foyer est B2. B5 est atteignable par des liaisons indirectes, notamment B2 → B1 → B5 via le conduit. À chaque pas éligible, p = 0,04. Une zone infectée au cours d’un pas ne contamine ses voisines qu’au pas suivant. [Règles de propagation](../tools/author/wing_rules.py)

- Un pas dure 2 s. Pour une zone exposée sans interruption, une première montée prend en moyenne 2 ÷ 0,04 = **50 s**. Trois montées depuis 0 prennent **150 s** en moyenne.
- À **51 s** ou **71 s**, on a au plus **25** ou **35** pas. Pour une B5 supposée exposée dès le premier pas, la probabilité d’avoir déjà atteint le niveau 3 vaut 1 − [0,96ⁿ + n × 0,04 × 0,96ⁿ⁻¹ + n(n−1) ÷ 2 × 0,04² × 0,96ⁿ⁻²]. Cela donne **7,6 %** à 25 pas et **16,3 %** à 35. Dans ce modèle, c’est une majoration pessimiste pour une B5 initialement saine, puisque l’infection doit lui parvenir par une autre zone.
- Le délai permet donc **d’atteindre G2 à pied** dans les deux variantes. Une arrivée vivante reste à mesurer en PIE puis dans le paquet. Relever l’infection de B5 au premier contact, et distinguer « G2 trouvé » de « G2 à B4 ». Le verrou B2–B3 protège surtout la branche de G1. B5 reste exposée via le conduit si B1 est infectée.

## Proposition historique pour le lot passif de l’étape 3

| Réglage | Référence spec 18 | Variante à tester |
|---|---:|---:|
| `NightLengthSeconds` | 300 s | **210 s** |
| `ManualExitSeconds` | 20 s | **24 s** |
| `SpreadProbability` | 0,04 | **0,035** par pas de 2 s |

Passer par le nouveau levier après le seuil ajoute environ 295 cm au tracé vers G1, soit 2 s. Avec le même forfait de 15 s pour les actions et l’attente, l’ordre à G2 est estimé vers **53 s en payant ou 77 s à la main**. Une nuit de 210 s laisse environ **157 s ou 133 s** après ce premier contact pour gérer la fouille et le retour. La fenêtre de décision de 45 s reste distincte.

Avec 35 unités au panneau, payer 30 laisse **5 unités** et ouvre tout de suite. Attendre 24 s conserve **35 unités**, soit de quoi verrouiller trois fois à 10 avant la recharge suivante. Après le chariot, les réserves sont respectivement de 20 et 50. À 0,035, les bornes de risque d’atteindre le niveau 3 pour une B5 supposée exposée dès le premier pas passent d’environ **6,1 % à 53 s** à **14,7 % à 77 s**. Dans la carte, la durée réelle d’exposition dépend de la propagation et de l’état des portes. Le verrou de 25 s peut expirer pendant l’ouverture manuelle si le joueur l’a posé avant l’ordre à G1.

Comparer d’abord les lots passifs sur les deux réglages pour relever les premières pertes et l’état de B5 à 53 s et 77 s. Compléter avec deux parcours au même rythme, l’un payant et l’autre manuel, avec les mêmes tirages si le banc les permet. Relever le moment où G2 est joignable, celui de son arrivée à B4 et l’énergie disponible au retour. Le passif mesure la pression de l’infection. Le parcours mesure l’intérêt des 30 unités économisées. Cette proposition laisse le CSV d’équilibrage de référence en place.

## Recalcul après le montage de l’étape 3

Les valeurs de `Night1_Explo` restent **300 s, départ 20, sas 30, manuel 20 s, verrou local 10 et batteries 25/15/25**. En passant par la pose de visée du levier en B3 et les panneaux installés à Y=1130 (pose de visée Y=1050), la marche jusqu’au point G2 prend environ **38,0 s** par le panneau payant ou **37,2 s** par le panneau manuel. Avec le forfait de 15 s pour les actions et l’attente, l’ordre à G2 arrive vers **53 s payé / 72 s manuel**. Le joueur revient en B4 vers **59 s / 78 s**. L’arrivée effective du groupe dépend ensuite de sa marche et des portes. Le modèle d’exposition continue de B5 donne une borne pessimiste de **8,4 %** de niveau 3 à 26 pas et **17,3 %** à 36 pas. [Réglages](../data/DT_Balance.csv)

| Variante | Au panneau B3 | Après activation | Après batterie B4 | Après batterie B5 |
|---|---:|---:|---:|---:|
| Batterie B2, un verrou, paiement | 35 | 5 | 20 | 45 |
| Batterie B2, un verrou, manuel | 35 | 35 | 50 | 75 |
| Batterie B2, deux verrous, manuel | 25 | 25 | 40 | 65 |
| B2 ignorée, aucun verrou, manuel | 20 | 20 | 35 | 60 |
| B2 ignorée, deux verrous, manuel | 0 | 0 | 15 | 40 |

Les 20 unités du départ ne suffisent pas au paiement. La batterie de B2 doit rester accessible depuis B1 sans verrou payant obligatoire. Le chemin manuel doit rester utilisable à 0 unité, même après deux verrous, et une porte verrouillée par le joueur doit pouvoir se rouvrir ou expirer. Ne pas imposer de nouvelle dépense pour sortir de B4 vers B5. Le bloqueur constaté pour l’étape 4 est le franchissement réel de B3–B4 après mise sous tension, suivi du déverrouillage des ordres locaux sans la borne historique de 9999 s.

**Avec les deux panneaux superposés à X=2770.** En visant depuis (2770, 1050) pour les deux méthodes, le trajet est commun et donne **37,8 s** de marche jusqu’à G2, puis **43,5 s** jusqu’au retour du joueur en B4. Avec le même forfait de 15 s, compter **53 s jusqu’à G2 et 59 s au retour si le sas est payé**, **73 s et 79 s en manuel**. Il reste environ **247 s ou 227 s** au premier contact. Le budget du tableau reste identique.

## Proposition pour la démo sans mur · vitesse de propagation

Une partie lente a perdu G1 en B3 vers **70 s** et G2 en B5 vers **35 s**. Ce sont des observations ponctuelles avec la référence à 0,04. Le trajet estimé situe l’ordre à G2 vers 53 s avec paiement et 73 s en manuel, avant les hésitations et les détours de fouille. Le premier essai proposé est **0,025** dans `Night1_Explo`, à comparer à la référence sur le prochain paquet. Le test conserve le pas de 2 s, les 300 s, la durée des verrous, l’énergie et le maintien manuel de 20 s. [Observations de jeu](coordination_claude_codex.md)

| `SpreadProbability` | Attente moyenne d’une montée si l’exposition reste continue | Risque d’atteindre 3/3 à 70 s | À 90 s | À 300 s | Usage proposé |
|---:|---:|---:|---:|---:|---|
| 0,040 | 50 s | 16,3 % | 26,8 % | 94,2 % | Référence à mesurer |
| 0,030 | 67 s | 8,7 % | 15,2 % | 83,1 % | Réduction modérée si la référence reste jouable sur le parcours lent |
| **0,025** | **80 s** | **5,7 %** | **10,2 %** | **72,7 %** | Premier essai. Donne plus de temps pour le maintien et la fouille tout en gardant une pression sur une nuit entière |
| 0,020 | 100 s | 3,3 % | 6,1 % | 57,9 % | Variante si les pertes précoces restent trop fréquentes à 0,025 |

Ces pourcentages décrivent une zone initialement saine exposée dès le premier pas, avec au plus un tirage par pas, et trois montées nécessaires. Ils majorent le risque d’atteindre 3/3 dans ce modèle. B5 reçoit d’abord l’infection par une liaison indirecte. Les pertes des groupes doivent être mesurées en jeu avec les portes et les ordres réels.

**Comparaison proposée.** Pour chaque valeur retenue par le propriétaire, faire d’abord une série passive sans ordre ni verrou, puis comparer deux parcours au même rythme, payé et manuel. Dans le parcours lent, viser un ordre G1 à 70 s et G2 à 90 s avec des pauses identiques entre variantes. Compter sur 20 répétitions par configuration les pertes avant 35 s, 70 s et 90 s, les fins à 5/5 et les fins avant l’aube sans groupe évacué. Si les tirages peuvent être reproduits, utiliser les mêmes d’une valeur à l’autre. Relever également la zone, le premier contact et l’état du sas. Comme cible d’essai pour la démo, viser au moins 16 réussites à 5/5 sur 20 parcours manuels lents et vérifier que le passif produit encore des pertes au cours des 300 s. Le choix de la valeur relève du propriétaire. [Grille de relevé](recette_exploration.md#relevé-manuel-du-prochain-paquet)

## Grille par essai · prochain paquet

Relever le paquet et la valeur effective de `SpreadProbability` avant chaque série. Garder le pas à 2 s, la nuit à 300 s, le même trajet et les mêmes règles de porte entre valeurs. Utiliser le même calendrier d’actions pour chaque mode. Dans les deux modes joués, prendre B2 et laisser les verrous ouverts pour isoler l’effet de la propagation. Viser l’ordre G1 à 70 s et G2 à 90 s. Relever les temps réels même si le joueur rate un jalon. Alterner les quatre valeurs d’une répétition à l’autre quand les quatre candidats sont disponibles. Noter les tirages communs si le montage permet de les fixer.

- **Passif** — aucun ordre, aucun verrou, aucune ouverture du sas. Observer les pertes jusqu’au bilan ou à 300 s. Inscrire « hors objectif » en 5/5.
- **Payé** — ouvrir avec 30 unités et donner les deux ordres locaux au rythme prévu.
- **Manuel** — maintenir l’interaction 20 s, puis donner les deux ordres au même rythme. Consigner toute interruption.

Chronométrer depuis « Commencer », en secondes écoulées. Inscrire l’heure et la zone du groupe à la première annonce de perte, par exemple « 70 s · B3 ». Inscrire « évacué » ou « vivant au bilan » si aucune perte n’est observée. En cas d’annonce manquée, écrire « heure inconnue ». Le 5/5 vaut « oui » si le bilan affiche cinq sortis, sinon « non ». Relever aussi les fins anticipées avant l’aube.

Date ____ · testeur ____ · paquet et réglage effectif par valeur ____ · conditions particulières ____

| Rép. | `SpreadProbability` | Mode | Sas ouvert à | Ordres G1 / G2 à | Perte G1 (s · zone ou état) | Perte G2 (s · zone ou état) | 5/5 | Fin à / bilan | Capture ou note |
|---:|---:|---|---|---|---|---|---|---|---|
| 01 | 0,04 | Passif | — | — | ____ | ____ | Hors objectif | ____ | ____ |
| 01 | 0,030 | Passif | — | — | ____ | ____ | Hors objectif | ____ | ____ |
| 01 | 0,025 | Passif | — | — | ____ | ____ | Hors objectif | ____ | ____ |
| 01 | 0,020 | Passif | — | — | ____ | ____ | Hors objectif | ____ | ____ |
| 01 | 0,04 | Payé | ____ | ____ / ____ | ____ | ____ | ____ | ____ | ____ |
| 01 | 0,030 | Payé | ____ | ____ / ____ | ____ | ____ | ____ | ____ | ____ |
| 01 | 0,025 | Payé | ____ | ____ / ____ | ____ | ____ | ____ | ____ | ____ |
| 01 | 0,020 | Payé | ____ | ____ / ____ | ____ | ____ | ____ | ____ | ____ |
| 01 | 0,04 | Manuel | ____ | ____ / ____ | ____ | ____ | ____ | ____ | ____ |
| 01 | 0,030 | Manuel | ____ | ____ / ____ | ____ | ____ | ____ | ____ | ____ |
| 01 | 0,025 | Manuel | ____ | ____ / ____ | ____ | ____ | ____ | ____ | ____ |
| 01 | 0,020 | Manuel | ____ | ____ / ____ | ____ | ____ | ____ | ____ | ____ |

Dupliquer le bloc pour chaque répétition. Présenter les résultats par valeur et par mode avec le nombre d’essais, les pertes G1 et G2 à 35, 70 et 90 s, le taux de 5/5 des parcours joués et les fins passives avant l’aube. Signaler le nombre de pertes dont l’heure est inconnue.

## Série comparative à pied · cinq parties par valeur

Faire cinq nouvelles parties pour chaque valeur. Alterner 0,04 et 0,025 dans les cinq premiers blocs, puis 0,030 et 0,020 pour les variantes. Utiliser le même paquet de référence, le même départ sans aide et le parcours B1 → B2 → B3 → B4 → B5. Prendre la batterie B2, ouvrir le sas par maintien continu, donner l’ordre à G1 puis rejoindre G2. Garder un parcours et un rythme comparables, sans verrou et avec le chrono à vitesse normale. Consigner la valeur réellement chargée à chaque essai et le paquet utilisé.

Relever les heures au moment de l’appui qui donne l’ordre depuis « Commencer » (mm:ss écoulés). Si l’ordre est refusé ou impossible, noter l’heure de la tentative et le motif. Pour le bilan, relever l’intitulé exact, le nombre de sauvés sur 5 et, s’il y a lieu, l’heure de perte de G1 ou G2. Inclure les échecs dans les résultats. Après les cinq parties, comparer le nombre de 5/5 et les temps d’ordre avec les temps de perte. Le tableau reste à renseigner en jeu.

| Valeur chargée | Essai | Ordre G1 | Ordre G2 | Perte G1 / G2 | État final | Sauvés / 5 | Capture ou remarque |
|---:|---:|---|---|---|---|---:|---|
| 0,04 | 1 | ___ | ___ | ___ | ___ | ___ | ___ |
| 0,025 | 1 | ___ | ___ | ___ | ___ | ___ | ___ |
| 0,04 | 2 | ___ | ___ | ___ | ___ | ___ | ___ |
| 0,025 | 2 | ___ | ___ | ___ | ___ | ___ | ___ |
| 0,04 | 3 | ___ | ___ | ___ | ___ | ___ | ___ |
| 0,025 | 3 | ___ | ___ | ___ | ___ | ___ | ___ |
| 0,04 | 4 | ___ | ___ | ___ | ___ | ___ | ___ |
| 0,025 | 4 | ___ | ___ | ___ | ___ | ___ | ___ |
| 0,04 | 5 | ___ | ___ | ___ | ___ | ___ | ___ |
| 0,025 | 5 | ___ | ___ | ___ | ___ | ___ | ___ |
| 0,030 | 1 | ___ | ___ | ___ | ___ | ___ | ___ |
| 0,020 | 1 | ___ | ___ | ___ | ___ | ___ | ___ |
| 0,030 | 2 | ___ | ___ | ___ | ___ | ___ | ___ |
| 0,020 | 2 | ___ | ___ | ___ | ___ | ___ | ___ |
| 0,030 | 3 | ___ | ___ | ___ | ___ | ___ | ___ |
| 0,020 | 3 | ___ | ___ | ___ | ___ | ___ | ___ |
| 0,030 | 4 | ___ | ___ | ___ | ___ | ___ | ___ |
| 0,020 | 4 | ___ | ___ | ___ | ___ | ___ | ___ |
| 0,030 | 5 | ___ | ___ | ___ | ___ | ___ | ___ |
| 0,020 | 5 | ___ | ___ | ___ | ___ | ___ | ___ |
