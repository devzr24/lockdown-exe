# Première nuit jouable — sauver le groupe de l’escalier

## Deux groupes et moral — version jouable

Le GameState contient deux valeurs de type `S_Group`, `Group` (G1, deux personnes en B3) et `SecondGroup` (G2, trois personnes en B5). Les indicateurs `G1Waiting` et `G2Waiting` sont des booléens initialisés à false. Chaque groupe a une commande vers B4 et un état indépendant. Le panneau Survivants affiche le moral en pourcentage tant que le groupe attend, puis le résultat de son ordre.

| Réglage de DT_Balance | Valeur initiale | Effet |
|---|---:|---|
| G1StartMorale / G2StartMorale | 100 / 65 | Chances initiales de suivre un ordre, en pourcentage |
| ThreatMoraleLoss | 10 | Points perdus à chaque pas passé à attendre dans une zone infectée |
| BlockedMoraleLoss | 15 | Points perdus si la porte se ferme pendant le trajet |
| RetryMoraleGain | 20 | Points regagnés au pas suivant un refus si le groupe est encore vivant |

1. Au démarrage, `StartRescue` appelle `InitMorale`, lit la ligne Night1 et initialise les groupes. Le GM borne le moral entre 0 et 100.
2. Les boutons passent par `RequestMove(GroupId, Destination)` puis `OrderG1` ou `OrderG2`. Vérifier disponibilité, porte, énergie et fin de partie. Une porte déjà fermée empêche la transmission sans frais. Une transmission coûte RadioEnergyCost même si le groupe refuse. Un double clic pendant l’attente ou le trajet ne débite rien.
3. Comparer un tirage au moral. À 100 %, l’ordre réussit toujours. À 0 %, le groupe refuse. En cas de refus, bloquer le bouton du groupe jusqu’au pas suivant. Un son plus grave et le message radio signalent le refus.
4. Après propagation, `ResolveGroup` appelle `ResolveG1`, `ResolveG2`, puis `GroupLossCheck`. Une infection à 3 dans la zone occupée ou à l’arrivée est fatale. Une porte refermée interrompt le trajet. Un groupe évacué reste en sécurité. Le GS diffuse les résultats avec `OnStateChanged`.
5. La perte des deux groupes déclenche la défaite. À l’aube, compter les personnes en vie ou évacuées. Rejouer réinitialise les deux groupes et leur moral.

**Essais dans Play In Editor.** Avec les réglages normaux, laisser les portes ouvertes sans donner d’ordre. G1 perd 10 points au premier pas, puis le jeu continue après sa mort, jusqu’à la perte de G2. Avec des valeurs de test en mémoire, vérifier le refus de G2 à 0 %, la récupération à 20 %, le passage de 100 à 85 après une interruption, puis les bilans de 2 et 5 survivants. Ces parcours ont réussi.

## Référence historique — prototype à un groupe

Le prototype gère un groupe `S_Group`, six zones, sept portes et six caméras. Le GameMode applique les règles de déplacement, de dépense et de fin de nuit. Le GameState conserve les niveaux, les verrous, les caméras, le groupe et le bilan. Le widget écoute `OnStateChanged`. Une caméra cochée affiche le niveau de sa zone. La sortie B4 est exposée à l’infection jusqu’à l’évacuation du groupe.

| Essai | Observation |
|---|---|
| Ordre après 4 s, couloir ouvert | G1 est perdu au pas de 6 s. Le bilan de défaite permet de rejouer. |
| Même ordre avec B2–B3 verrouillée dès le départ | G1 arrive en B4. Il reste 87 unités, même après deux demandes consécutives. L’aube déclenche la victoire. |
| Sortie verrouillée entre l’ordre et le départ | G1 reste en B3. Après réouverture et nouvel ordre, deux personnes sont évacuées. Il reste 74 unités. |
| B1–B2 fermée, autres portes ouvertes | Au premier pas, seule B3 reçoit l’infection de B2. Au deuxième pas, B4 et B6 atteignent 1/3. |
| Deux caméras pendant 4,25 s après un ordre et une fermeture | La réserve descend de 87 à environ 78,5 unités. |
| Six caméras actives, réserve épuisée | Les six vues s’éteignent. Une nouvelle activation est refusée. Les verrous s’ouvrent à leurs échéances. |

Le test a déclenché les événements des contrôles UMG. Il a accéléré le temps après l’évacuation pour vérifier l’aube et relancé la carte après chaque bilan.

## Montage actuel et généralisation

Le premier ordre radio guide G1 de B3 vers B4. La topologie est fixe pour cette nuit. Les fonctions `SpreadB1` à `SpreadB6` lisent les niveaux du GS et écrivent les niveaux suivants dans le GM. `ApplySpread` les applique ensemble. Chaque verrou dispose de son propre timer. Les fonctions `Watch1` à `Watch6` appellent `BillCameras` avant de changer la consommation. Le débit est actualisé au pas de simulation et à chaque action payante. Les tableaux et fonctions génériques ci-dessous décrivent la généralisation prévue pour plusieurs groupes.

## Implantation

| Zone | Fonction pour l’essai | Voisins |
|---|---|---|
| B1 | Accueil | B2, B5 |
| B2 | Couloir, infection initiale 1 | B1, B3 |
| B3 | Escalier, départ du groupe | B2, B4, B6 |
| B4 | Sortie | B3, B5 |
| B5 | Archives | B1, B4, B6 |
| B6 | Serveurs | B3, B5 |

Les autres zones commencent à infection 0. Toutes les portes sont ouvertes et les caméras éteintes. Construire les sept liaisons une fois au démarrage (B1–B2, B1–B5, B2–B3, B3–B4, B3–B6, B4–B5, B5–B6). Pour chacune, ajouter le voisin et le verrou dans les deux structs avant de les réinsérer dans Zones.

## Données et graphes à ajouter

| Propriétaire | Variable | Type | Défaut |
|---|---|---|---|
| S_Group | Id, Size, ZoneId, Morale, Status | Name, Integer, Name, Float, E_GroupStatus | None, 0, None, 100, Alive |
| GS_Lockdown | Groups | Map de Name vers S_Group | vide |
| GS_Lockdown | Elapsed, Finished, Outcome | Float, Boolean, Text | 0, false, vide |
| GM_Lockdown | NextZone | Map de Name vers Name (groupe → destination au prochain pas) | vide |
| GM_Lockdown | DoorExpiries | Map de Name vers Float (porte → échéance) | vide |
| GM_Lockdown | NightStart, LastCameraBilling | Float, en secondes de jeu | 0 chacun |
| GM_Lockdown | DawnTimer, NearestDoorTimer | Timer Handle | invalides |

- **Event BeginPlay.** Étendre Initialize pour installer les six zones et le groupe G1 (deux personnes en B3, Alive) avant OnReady. Enregistrer l’heure de départ et de facturation. Armer un timer d’aube à NightLengthSeconds. Conserver le timer de simulation à SimInterval. Le moral reste à sa valeur initiale pour ce premier groupe.
- **SetDoorLocked(A,B,Wanted).** Généraliser la fonction du premier jalon aux sept liaisons. Normaliser la clé avec les deux identifiants dans l’ordre du tableau B1…B6. Sur fermeture, écrire l’échéance dans DoorExpiries ; sur ouverture, retirer la clé. Réarmer NearestDoorTimer pour la plus proche échéance. À son réveil, copier les clés expirées, ouvrir chacune dans le GS et réarmer. Exécuter aussi cette vérification avant les décisions. Deux portes verrouillées successivement conservent chacune leur durée.
- **RequestMove(GroupId, Destination) → succès, message.** Vérifier partie active, groupe Alive, destination voisine, porte ouverte et énergie disponible après facturation des caméras. Enregistrer la destination, passer le groupe à Moving et déduire RadioEnergyCost une seule fois. Écrire toutes les valeurs avant de diffuser OnGroupChanged et OnEnergyChanged. Un deuxième clic pendant le trajet rend « Groupe déjà en déplacement ». Un ordre accepté paie la transmission même si la porte se ferme ensuite.
- **SetCamera(ZoneId, Wanted) → succès, message.** Avant chaque changement de caméra, débit de porte, ordre radio et pas de simulation, appeler BillCameras(Now). Multiplier la durée écoulée depuis LastCameraBilling par le nombre de caméras actives et CameraEnergyCost ; avancer LastCameraBilling et borner l’énergie à zéro. À zéro, éteindre les caméras et publier OnCameraChanged pour chacune. Refuser une activation à énergie nulle. Une ouverture de porte reste possible. Les portes déjà payées tiennent jusqu’à leur échéance.
- **SimulationStep.** Vérifier d’abord l’aube. Si elle est atteinte, appeler FinishNight et sortir. Sinon traiter les échéances de porte, facturer les caméras et propager l’infection depuis une copie des zones selon le jalon précédent. Résoudre ensuite chaque groupe Alive ou Moving. Une infection de niveau 3 dans sa zone actuelle entraîne Dead. Pour un groupe Moving, vérifier que la porte est encore ouverte. Une porte fermée rend le groupe à Alive sur place. Si la porte est ouverte, déplacer le groupe ; le niveau 3 à destination entraîne Dead, sinon B4 entraîne Evacuated, sinon Alive. Retirer l’ordre résolu. Mettre à jour Elapsed et publier les changements. Si tous les groupes sont Dead, terminer immédiatement la nuit.
- **FinishNight.** Si Finished est déjà vrai, sortir. À l’aube, gagner si au moins un groupe est Alive, Moving ou Evacuated ; en cas de perte totale, afficher la défaite. Figer Elapsed à NightLengthSeconds à l’aube ou au temps écoulé en cas de défaite anticipée. Écrire le résultat, poser Finished, vider les ordres, annuler les timers et diffuser OnNightEnded une seule fois. Tous les points d’entrée joueur vérifient l’aube avant d’accepter une action. Les deux fins narratives du plan se brancheront ensuite sur ce bilan.

## Affichage et retours

Ajouter au GS les dispatchers OnGroupChanged(Group), OnClockChanged(Elapsed), OnCameraChanged(ZoneId, Active) et OnNightEnded(Outcome). Le PC branche le widget selon le même cycle de vie que pour la porte. Après Bind Event, lire l’état initial. Un clic radio appelle RequestMove ; le panneau Survivants affiche « G1 en déplacement », puis « G1 évacué ». Prévoir une confirmation radio courte à la réception de l’ordre, un voyant caméra lors de l’activation et un signal distinct pour l’aube ou la perte du groupe. Un texte de bilan et un bouton Rejouer suffisent. Le bouton demande au GM de rouvrir L_Night1 après la fin de partie.

## Essais dans Unreal

Avec la ligne Night1 fournie, comparer les deux parcours au même moment. Les temps ci-dessous partent du début de la simulation.

1. **Couloir ouvert.** Laisser passer le pas de 4 s, puis donner l’ordre B3 → B4 avant 6 s. B3 atteint successivement les niveaux 1, 2 et 3. Au pas de 6 s, le groupe est perdu avant de pouvoir quitter B3. Attendre le bilan de défaite.
2. **Couloir fermé.** Relancer, verrouiller B2–B3 avant 2 s et donner le même ordre entre 4 et 6 s. Au pas de 6 s le groupe atteint B4 sain et passe à Evacuated. Avec les caméras éteintes, il reste 87 unités. Vérifier que l’aube à 180 s compte le groupe évacué comme sauvé.
3. **Trajet interrompu.** Donner l’ordre puis fermer B3–B4 avant le pas suivant, avec B3 encore sûre. Le groupe reste en B3, redevient Alive et peut recevoir un nouvel ordre.
4. **Verrous indépendants.** Verrouiller deux portes à des moments différents. Observer deux ouvertures, dans le même ordre, sans nouveau débit.
5. **Budget caméra.** Activer une caméra pendant quatre secondes de jeu, puis l’éteindre. Le coût attendu est de quatre unités, à la précision de l’horloge près. Refaire avec un budget insuffisant et vérifier la coupure sans énergie négative.
6. **Rejouer et empaqueter.** Relancer après chaque issue. Vérifier énergie initiale, caméra éteinte, portes ouvertes et groupe vivant. Dans un build Windows, refaire les deux premiers parcours depuis le démarrage et vérifier qu’un seul bilan apparaît.
