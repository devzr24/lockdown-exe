# Premier essai jouable — B2 Couloir ↔ B3 Escalier

## État du prototype dans Unreal

Ouvrir le projet et appuyer sur Play. `L_Night1` est la carte de démarrage. `PC_Lockdown` crée le widget, `GM_Lockdown` lit la ligne `Night1` de `DT_Balance` et `GS_Lockdown` conserve l’état affiché. La case entre B2 et B3 commande le verrou. Le niveau d’infection apparaît dans le libellé de B3.

Le premier montage traite une seule liaison. Sa fonction `SetDoorLocked(Wanted)` agit sur B2–B3 ; `B3Infection` et `DoorLocked` sont deux variables du GS. Le dispatcher `OnStateChanged` rafraîchit la case, la jauge et les textes. Le modèle `S_Zone`, les identifiants de porte et les notifications par zone décrits plus bas guideront le passage aux six zones.

Deux sessions automatisées de Play In Editor ont vérifié la contamination porte ouverte, la protection porte verrouillée, le coût unique, le refus à zéro énergie, la remise à zéro en début de partie et la réouverture manuelle suivie d’un nouveau verrouillage. Au second verrouillage, la porte a tenu 8,003 secondes de jeu. Les tests ont déclenché l’événement de la case et lu son état après chaque action. L’écoute du relais reste à vérifier sur le poste.

**Question de jeu.** Combien de temps le joueur gagne-t-il pour B3 avec un verrouillage ? Pour cet essai, B2 démarre à infection 1 et B3 à 0. La ligne `Night1` garantit la transmission par une porte ouverte. Ce réglage sert à comparer deux parties. Un verrouillage réussi coûte une fois 10 unités et tient 8 secondes de jeu. Une ouverture manuelle est gratuite. La caméra et la radio sont réservées au jalon suivant.

## Variables à créer

| Propriétaire | Nom | Type | Défaut |
|---|---|---|---|
| S_Zone | Id / Neighbors | Name / Array de Name | None / vide |
| S_Zone | Infection / CameraOn | Integer / Boolean | 0 / false |
| S_Zone | DoorStates | Map de Name vers Boolean | vide ; clé = voisin, true = verrouillée |
| GS_Lockdown | Zones | Map de Name vers S_Zone | vide |
| GS_Lockdown | Energy / InitialEnergy | Float | 0 chacun |
| GS_Lockdown | Ready | Boolean | false |
| GM_Lockdown | Balance / State | S_Balance / référence GS_Lockdown | structure par défaut / None |
| GM_Lockdown | UnlockAt | Float | 0 ; échéance en secondes de jeu pour la seule porte B2–B3 |
| GM_Lockdown | SimulationTimer / DoorTimer | Timer Handle | invalides |
| WBP_Main | State / Refreshing | référence GS_Lockdown / Boolean | None / false |

`SimInterval`, `DoorHoldSeconds` et `NightLengthSeconds` sont en secondes de jeu. `SpreadProbability` va de 0 à 1. `StartEnergy` et les coûts sont en unités d’énergie. Pour la suite, les valeurs proposées représentent un coût caméra par seconde active et un coût radio par ordre accepté.

## État et notifications

Dans le GS, créer les dispatchers `OnReady()`, `OnDoorChanged(A: Name, B: Name, Locked: Boolean)`, `OnEnergyChanged(Value: Float)` et `OnZoneChanged(Id: Name, Infection: Integer)`.

- `Initialize(ZonesInitiales, EnergieInitiale)` copie les zones, renseigne Energy et InitialEnergy, passe Ready à true puis diffuse OnReady.
- `ApplyDoor(A, B, Locked, NewEnergy)` récupère les deux structs avec Find, écrit le booléen dans chaque DoorStates, puis réinsère chaque struct avec Add dans Zones. Écrit Energy avant toute notification. Diffuse OnDoorChanged et, si la valeur a changé, OnEnergyChanged. Le GM a déjà validé les entrées.
- `ApplyInfections(NewZones, ChangedIds)` remplace Zones en une fois puis diffuse OnZoneChanged pour chaque identifiant modifié. Le GS conserve et publie les résultats calculés par le GM.

## Graphes du GameMode

1. **Event BeginPlay.** Get Game State → Cast to GS_Lockdown → stocker State → Get Data Table Row (`DT_Balance`, `Night1`) → stocker Balance. Sur Row Not Found ou réglage invalide, Print String avec le champ en cause et arrêter l’initialisation. Exiger SimInterval, DoorHoldSeconds et StartEnergy positifs, DoorEnergyCost positif ou nul et une probabilité dans [0, 1]. Créer B2 avec B3 comme voisin et réciproquement, DoorStates à false dans les deux sens. Appeler Initialize puis Set Timer by Event en boucle, délai = SimInterval, événement → SimulationStep. Stocker le handle.
2. **SetDoorLocked(A, B, Wanted) → Success (Boolean), Message (Text).** Vérifier State, Ready, les deux zones et leur voisinage réciproque. Appeler ExpireDoorIfDue avant de lire le verrou. Si la porte est déjà dans l’état demandé, retourner succès sans débit ni prolongation. Pour verrouiller, vérifier Energy ≥ DoorEnergyCost ; sinon retourner échec et « Énergie insuffisante ». En cas d’acceptation, calculer UnlockAt = Get Game Time in Seconds + DoorHoldSeconds, armer DoorTimer à un coup vers ExpireDoorIfDue, puis ApplyDoor avec Energy − DoorEnergyCost. Pour ouvrir, Clear and Invalidate Timer by Handle, mettre UnlockAt à 0, appeler ApplyDoor avec l’énergie courante. Renvoyer succès. Une paire inconnue renvoie « Porte inconnue ».
3. **ExpireDoorIfDue().** Si UnlockAt > 0 et que le temps de jeu a atteint l’échéance, annuler DoorTimer, mettre UnlockAt à 0 et appliquer l’ouverture B2–B3 au coût nul. Appeler cette fonction aussi au début de SimulationStep pour que deux timers arrivant à la même échéance donnent le même résultat.
4. **SimulationStep().** Après les expirations, copier Zones dans Avant et Après. Pour chaque zone cible dont Infection < 3, chercher dans Avant au moins un voisin infecté relié par une porte ouverte. Si trouvé, faire un seul tirage pour la cible. À probabilité 0, échouer systématiquement ; à 1, réussir systématiquement ; sinon tester Random Float < SpreadProbability. En cas de réussite, ajouter 1 à Infection dans la copie de la cible, réinsérer celle-ci dans Après et noter son Id. Appeler ApplyInfections après la boucle. Ainsi deux voisins ne font monter la cible que d’un niveau au même pas, et une zone contaminée à ce pas devient source au pas suivant.
5. **Event EndPlay.** Annuler les deux timers. À la prochaine session, BeginPlay recharge la ligne de données et les zones initiales.

## Brancher le widget existant

- Event Construct → récupérer State → Bind Event sur les quatre dispatchers → si Ready, appeler Refresh, sinon désactiver la commande jusqu’à OnReady. Event Destruct → Unbind Event pour chacun des quatre événements de cette instance.
- **Refresh()** lit les deux zones et Energy. Entourer les écritures dans la case DoorB2B3 de Refreshing = true puis false. Régler EnergyGauge à Energy / InitialEnergy, renseigner EnergyReadout et afficher le niveau de B3 dans son libellé existant. Réactiver la commande lorsque Ready est vrai.
- **DoorB2B3.OnCheckStateChanged** → si Refreshing, sortir → Get Game Mode → SetDoorLocked(B2, B3, IsChecked). En cas de refus, Refresh puis afficher le message dans EnergyHint. Remplacer dans cet événement le calcul local du coût.
- **Retours.** OnReady et OnEnergyChanged → Refresh. OnDoorChanged → Refresh, indiquer « ouverte » ou « verrouillée » dans DoorCaption et jouer SFX_DoorRelay une fois. Inclure aussi le libellé de porte dans Refresh pour l’affichage initial silencieux. OnZoneChanged → Refresh ; à la première contamination de B3, indiquer « Infection détectée » et jouer le relais à une hauteur distincte comme alerte temporaire. Pour un refus, afficher la raison et réserver un bref son d’erreur lors de la passe audio.

## Essais dans Play In Editor

| Essai | Manipulation | Résultat attendu avec la ligne fournie |
|---|---|---|
| Porte ouverte | Démarrer et laisser passer le premier pas. | B3 passe de 0 à 1. Énergie à 100. |
| Porte verrouillée | Redémarrer, cocher avant le premier pas. | Énergie à 90, relais audible une fois. B3 reste à 0 à chaque pas précédant l’échéance. Au bout de 8 s après le clic la porte s’ouvre. B3 monte au premier pas à partir de cette échéance. |
| Deux demandes identiques | Avec deux appels Blueprint successifs, demander deux fois le verrouillage. | Énergie à 90. Même échéance et un seul son de fermeture. |
| Réouverture | Ouvrir manuellement avant expiration, puis reverrouiller. | 90 après ouverture, 80 après le second verrouillage. L’ancienne échéance laisse le nouveau verrou en place. |
| Budget épuisé | Alterner fermeture et ouverture rapidement jusqu’à 0, puis essayer de fermer. | Dernière ouverture gratuite. La fermeture est refusée, le texte explique pourquoi, la case revient à ouverte. |
| Reprise | Arrêter puis relancer Play. | Un seul widget, B3 à 0, porte ouverte, énergie à 100, aucun son de porte au démarrage. |
