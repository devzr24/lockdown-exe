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

## Proposition pour le lot passif de l’étape 3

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
