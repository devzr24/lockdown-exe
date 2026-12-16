# VR à la première personne : déplacement dans l'aile

> **Note du 2026-12-15.** Aucun casque VR n'est disponible : cette spec s'applique à une 3D à la première personne sur écran plat (`BP_FPPawn`, clavier/souris ou manette). Lire « pawn VR » comme « pawn première personne », « mains » comme « rayon de visée et touche d'interaction », « téléportation » comme « marche ». Le confort VR (§9) et les essais en casque (§12) sont hors périmètre ; la VR reste une option non testée.

Spec de la couche VR. Le thème et les règles restent ceux de la nuit actuelle : six zones, sept portes, énergie, infection, radio, deux groupes, corruption. Ce qui change : le joueur n'est plus devant un écran plein écran, il est **un technicien dans l'aile** et se déplace en VR (OpenXR, PC). Le mode écran plat actuel (`WBP_Main`) reste le mode de repli.

Décisions du propriétaire : VR à la 1re personne ; le poste de contrôle devient un lieu du jeu (une salle, pas un menu).

## 1. Principe de jeu

| Avant | Maintenant |
|---|---|
| Je clique sur une porte | Je vais à la porte (ou au poste) et je tire le levier |
| Le plan montre tout | La table holographique du poste montre tout, mais seulement dans la salle de contrôle |
| La radio est un panneau | La radio est un combiné que je porte à la ceinture |
| Les groupes sont des nombres | Les groupes sont des personnages à voir, avec un moral lisible (posture, voix) |
| L'infection est un chiffre 0 à 3 | L'infection se voit sur les murs, les lumières et les sons de la zone |

Nouvelle contrainte voulue : **la distance coûte du temps**. Verrouiller une porte lointaine à la main prend des secondes ; depuis le terminal du poste, c'est immédiat mais coûte plus d'énergie. Cela ajoute un choix (courir ou dépenser de l'énergie) sans nouvelle règle de simulation.

Les trois comportements émergents du plan restent possibles : porte laissée ouverte en appât, zone sacrifiée, fonction coupée pour en alimenter une autre.

## 2. Règles d'architecture

- GM = règles. GS = état, sans décision. PC = entrées. `BP_VRPawn` ne décide de rien : il détecte, puis appelle le GM.
- Aucune règle dans un acteur de la scène : un levier appelle `GM.RequestDoorToggle(DoorId, Source)`, comme le bouton UMG et le terminal.
- Pas d'Event Tick pour l'interface ni pour la logique de jeu. Détection de zone par `Overlap` (volumes) ; mouvement et interaction par les événements natifs.
- Valeurs d'équilibrage dans `DT_Balance`.
- Si `Is Head Mounted Display Enabled` est faux, `PC_Lockdown` crée `WBP_Main` (mode A). Sinon il possède `BP_VRPawn` (mode B).

## 3. Variables

### GS_Lockdown (état)
| Nom | Type | Défaut |
|---|---|---|
| PlayerZoneId | Integer (1 à 6) | 1 (poste de contrôle) |
| PlayerAtConsole | Boolean | true |
| ControlMode | E_ControlMode (FlatScreen, VR) | FlatScreen |

### S_Balance / DT_Balance (nouveaux champs, `Night1`)
| Nom | Type | Valeur initiale à tester |
|---|---|---|
| RemoteDoorCostFactor | Float | 1,5 (le terminal coûte 1,5 fois plus que le levier local) |
| LeverReachSeconds | Float | 0,6 (délai de l'animation du levier avant l'effet) |
| ConsoleRange | Float | 1,5 (mètres autour du poste pour utiliser le terminal) |
| CarryRadioIdle | Boolean | true |

La vitesse de marche, l'angle du virage et la durée de téléportation sont des réglages de confort : variables de `BP_VRPawn`, pas de l'équilibrage.

### BP_VRPawn
| Nom | Type | Défaut |
|---|---|---|
| LocomotionMode | E_VRLocomotion (Teleport, Smooth) | Teleport |
| TurnMode | E_VRTurn (Snap, Smooth) | Snap |
| SnapAngle | Float | 30 |
| WalkSpeed | Float | 160 (cm/s) |
| VignetteStrength | Float | 0,6 |
| SeatedMode | Boolean | false |
| HeightOffset | Float | 0 |
| LeftHandHeld / RightHandHeld | BP_VRInteractable ref | None |

## 4. Fonctions

### GM_Lockdown
- `RequestDoorToggle(DoorId, Source)` : `Source` = Lever, Console, Terminal, Button. Refuse si porte déjà demandée, si énergie insuffisante, ou si `Source = Lever` et `PlayerZoneId` n'est pas adjacent à la porte. Coût = `DoorEnergyCost` (levier) ou `DoorEnergyCost × RemoteDoorCostFactor` (console, terminal, bouton). Appelle ensuite `SetDoorLocked` existant.
- `CanUseConsole()` : vrai si `PlayerAtConsole`. Le terminal, la messagerie, la table et la radio sont réservés à la salle (la radio portative reste utilisable partout ; voir §6).
- `SetPlayerZone(ZoneId)` : met à jour l'état du joueur via le GS et applique les pénalités éventuelles (infection niveau 3 : le joueur est repoussé ou perd du temps, voir §8).

### GS_Lockdown
- `SetPlayerPosition(ZoneId, AtConsole)` : écrit, diffuse `OnPlayerZoneChanged`. Aucune décision.

### BP_VRPawn
- `OnTeleportTarget(Location)` : valide la destination sur le NavMesh, atténue l'image, déplace, remonte (0,25 s au total).
- `UpdateVignette(Intensity)` : activé par un `Set Timer by Event` de 0,05 s seulement pendant le mouvement fluide ; jamais en continu.
- `TryGrab(HandSide)`, `Release(HandSide)`, `Press(HandSide)`.
- `PlayHaptic(HandSide, Effect)`.

## 5. Dispatchers et événements

| Dispatcher | Paramètres | Écouteurs |
|---|---|---|
| OnPlayerZoneChanged | ZoneId, AtConsole | `BP_VRRoomFX`, `WBP_Radio` (option), `BP_VRMapTable` |
| OnDoorChanged | A, B, Locked | `BP_VRDoorLever`, `BP_VRMapTable`, animation de porte |
| OnZoneChanged | Id, Infection | `BP_VRZoneFX` (matériau d'infection, lumières), table |
| OnGroupChanged | Group | `BP_VRSurvivor` |
| OnCorruptionChanged | (relire Corruption, Level) | `BP_VRRoomFX`, écrans, ambiance |
| OnEnergyChanged | Value | disjoncteur, lumières, écrans |

Chaque `BP_VRZoneVolume` (un par zone) diffuse `OnPlayerEnter(ZoneId)` à l'entrée ; le pawn appelle `GM.SetPlayerZone`.

## 6. Blueprints à créer

| Nom | Rôle |
|---|---|
| `BP_VRPawn` | Origine VR, caméra, deux `MotionController`, interaction par rayon (WidgetInteraction), locomotion, vignette |
| `BP_VRZoneVolume` | Volume de zone, diffuse l'entrée du joueur et sert de repère de zone |
| `BP_VRDoorLever` | Levier : tirer = demande de verrouillage. `OnGrab` suit la main, `OnRelease` dépasse un seuil puis appelle `GM.RequestDoorToggle(…, Lever)` |
| `BP_VRDoor` | Porte visible : rotation ou coulissement, verrou lumineux, étincelle |
| `BP_VRConsole` | Poste : table holographique, 6 moniteurs, terminal avec boutons de commandes, énergie |
| `BP_VRRadioHandset` | Combiné saisissable à la ceinture ; porté à l'oreille = écoute, boutons = choix. L'appel entrant vibre et grésille |
| `BP_VRMapTable` | Plan 3D des six zones |
| `BP_VRSurvivor` | Survivant (voir §7) |
| `BP_VRZoneFX` | Lumières, brume, décalcomanies d'infection, selon le niveau 0 à 3 |
| `BP_VRRoomFX` | Effets liés à la corruption globale (clignotement, fumée, écrans) |
| `BP_VRBreaker` | Disjoncteur physique qui reflète l'énergie |
| `BPI_Interactable` | Interface `OnHoverStart/End`, `OnGrab`, `OnRelease`, `OnPress` |

## 7. Personnages

- Joueur : pas de corps complet, deux mains et éventuellement des avant-bras (confort et coût faibles).
- Survivants : `BP_VRSurvivor`, `Skeletal Mesh` (mannequin UE5 ou personnage Fab), `Animation Blueprint` avec locomotion (idle, marche, course, peur, accroupi). Déplacement par `AI Move To` sur NavMesh quand `S_Group.Status = Moving`. Le moral pilote la posture (≥ 70 debout, 40 à 69 tendu, < 40 accroupi). Un groupe de 2 ou 3 = 2 ou 3 instances qui se suivent.
- Aucune décision dans l'Animation Blueprint : il lit l'état du groupe via le GS.

## 8. Conséquences sur les règles et l'équilibrage

- La nuit dure toujours `NightLengthSeconds` (180 s). La marche doit être jouable : aile de six zones de 10 à 15 m, temps de traversée total ≤ 20 s en téléportation.
- Re-tester l'équilibrage : les mesures du journal (relève à 70 s, 20 % de 5/5) supposaient des clics instantanés. Les fonctions de GM restent, mais les mesures sont à refaire avec un temps de déplacement.
- Zone d'infection 3 : le joueur ne peut pas l'entrer sans sa tenue ? Option simple : la porte reste verrouillable de l'extérieur, et y entrer coûte 5 s de ralentissement (écran rouge et vignette).
- Le terminal ne remplace pas la marche : coût 1,5 fois plus élevé (`RemoteDoorCostFactor`).
- Tutoriel : adapter les trois premiers appels à la prise en main (saisir le combiné, tirer un levier, utiliser le poste).

## 9. Confort VR (obligatoire)

- Défaut : téléportation + virage par à-coups de 30°. Mouvement fluide optionnel, avec vignette.
- Aucune secousse de caméra, aucun mouvement de caméra imposé, aucune accélération artificielle.
- Aucun flash plus de 3 fois par seconde (déjà dans `04_juice.md`). Les scanlines et les décalages de couleur s'appliquent aux matériaux des écrans et des surfaces de la salle, pas au post-process de la caméra.
- Mode assis et réglage de hauteur dans le menu.
- Interface : texte ≥ 24 px à la taille de rendu du `WidgetComponent`, écran à 0,7 à 1,2 m, angle ≤ 30° de la ligne de regard.

## 10. Juice prévu (visuel, sonore, haptique)

| Action | Visuel | Son | Haptique |
|---|---|---|---|
| Survol d'un objet | Contour lumineux | `SW_UI_Hover` spatialisé | Impulsion faible |
| Saisie d'un levier | Le levier suit la main | Grincement léger | Vibration continue faible |
| Levier validé | Voyant vert/rouge, porte qui se verrouille | Relais (`SFX_DoorRelay`) + `SW_UI_Click`, tonalité plus grave au verrouillage | Impulsion forte |
| Refus | Voyant ambre, levier qui revient | `SW_UI_Denied` | Deux impulsions |
| Appel radio | Voyant du combiné | Bip + bruit proportionnel à la corruption | Pulsation |
| Infection d'une zone | Lumières ambre puis rouges, décalcomanies, brume | `SW_Alarm` (volume bas, dans la zone) | Aucun |
| Perte d'un groupe | Silhouette qui s'effondre, lumières coupées | `SW_Siren`, silence 1 s | Longue impulsion |
| Panne d'énergie | Moniteurs qui s'éteignent un à un, lumières d'urgence | `SW_Sys_PowerOff`, bourdonnement coupé | Une impulsion |
| Aube | Lumière blanche progressive | Silence puis `SW_Sys_PowerUp` | Aucune |

Corruption : niveaux 0 à 3 déjà définis dans `05_corruption.md`. Traduction 3D : 1 = bruit sur les moniteurs, 2 = lignes de balayage et lumières qui vacillent, 3 = écran qui se fige, fausse alerte « SIMULATION », silhouette fugace derrière une vitre (rare).

## 11. Ordre de construction (nodes principaux)

1. `PC_Lockdown.BeginPlay` : lire `Is Head Mounted Display Enabled`, enregistrer `ControlMode` dans le GS, créer `WBP_Main` ou posséder `BP_VRPawn`.
2. `BP_VRPawn` : origine VR, caméra, deux `MotionController`, `WidgetInteraction`.
3. Locomotion par téléportation : arc, validation NavMesh, fondu, déplacement, remontée.
4. `BP_VRZoneVolume` ×6 : `BeginOverlap` → `GM.SetPlayerZone`.
5. `BP_VRDoorLever` : `OnGrab` → suivre la main, `OnRelease` → seuil → `GM.RequestDoorToggle`.
6. `BP_VRConsole` : widgets existants sur `WidgetComponent`, utilisables si `CanUseConsole`.
7. `BP_VRRadioHandset`.
8. `BP_VRSurvivor` et déplacement.
9. Effets liés à `OnZoneChanged` et `OnCorruptionChanged`.

## 12. Essais

1. Mode A : sans casque, le jeu se comporte comme avant (aucune régression).
2. Mode B : démarrage au poste, `PlayerZoneId = 1`, `PlayerAtConsole = true`.
3. Téléportation : destination valide uniquement sur le NavMesh ; aucune secousse ; 0,25 s de fondu.
4. Levier : refusé hors de la zone adjacente, accepté dedans, coût = `DoorEnergyCost`.
5. Même porte depuis le terminal : coût = `DoorEnergyCost × RemoteDoorCostFactor`, résultat identique.
6. Un groupe ordonné vers B4 : les personnages marchent, le moral change la posture.
7. Énergie à 0 : leviers refusés, moniteurs éteints.
8. Corruption : les trois niveaux sont visibles et audibles sans cacher les informations vitales.
9. `Replay` : joueur au poste, portes ouvertes, groupes remis, effets remis à zéro.
10. Confort : 10 minutes de jeu sans malaise, 90 fps stables avec `stat unit` dans le casque.
11. Aucun Event Tick dans les Blueprints de logique et d'interface.
