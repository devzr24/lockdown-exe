# LOCKDOWN.EXE — Document de conception

Version du 15 décembre 2026. Document court : les règles détaillées sont dans `docs/specs/`, les valeurs dans `data/DT_Balance.csv`.

## 1. Thème

Une installation souterraine est infectée. Le joueur est technicien de nuit dans l'aile : il referme des portes, répartit une réserve d'énergie limitée et guide par radio deux groupes de survivants jusqu'à la sortie. Ton sobre, tension lente, interface qui se dégrade à mesure que l'infection gagne. Une seule nuit, tutoriel intégré (prise de poste guidée ou départ libre).

## 2. Boucle de jeu

1. Prise de poste : consignes et premier courriel, puis lancement de la nuit (180 s, `NightLengthSeconds`).
2. Toutes les 2 s (`SimInterval`), l'infection se propage de zone en zone (`SpreadProbability`).
3. Le joueur verrouille ou ouvre des portes, allume des caméras, donne des ordres radio. Tout coûte de l'énergie (`StartEnergy` = 100).
4. Les groupes obéissent selon leur moral ; une zone au niveau 3 est mortelle.
5. À l'aube, bilan : défaite si aucun groupe n'a survécu, sinon évacuation, ou choix final si assez de signaux ont été relayés.

## 3. Systèmes

| Système | Résumé |
|---|---|
| Zones | Six zones (`S_Zone`), voisines entre elles, infection de 0 à 3, une caméra par zone. Sortie : B4. |
| Portes | Sept portes. Verrouillage temporaire (`DoorHoldSeconds`), coût `DoorEnergyCost`. Une porte fermée interrompt un trajet. |
| Énergie | Budget partagé : portes, caméras (par pas), radio. Réserve de secours et seuil d'énergie basse (`LowEnergyRatio`). |
| Infection | Niveaux 0 à 3 ; se propage par les portes ouvertes. Retour visuel et sonore par zone. |
| Groupes | G1 (2 personnes, B3, moral 100) et G2 (3 personnes, B5, moral 65). `S_Group` : Alive, Moving, Dead, Evacuated. Le moral fixe la chance de suivre un ordre. |
| Radio | Ordres de déplacement (coût `RadioEnergyCost`), appels avec trois réponses (`DT_Events`), signaux à relayer (`RequiredSignals` = 3). |
| Terminal et courriels | Commandes texte qui appellent les mêmes fonctions du GameMode que les boutons ; courriels déverrouillés par minute (`DT_Emails`). |
| Corruption | L'interface se dégrade en trois paliers (`CorruptionStep1` à `3`) via `MPC_Corruption`. Option « réduire les effets ». |
| Fins | Deux fins, si le seuil de signaux est atteint : **préserver le serveur** (preuves conservées, aile isolée) ou **sacrifier B6** (réseau rendu au central, preuves effacées). Le nombre de survivants ne change pas. En dessous du seuil : évacuation simple. Perte totale : « Silence radio ». |

## 4. Architecture

GameMode = règles. GameState = état, sans décision. PlayerController = entrées et interface. Chaque action passe par une fonction du GameMode, qu'elle vienne d'un clic, du terminal ou, en VR, d'un levier. Voir `docs/specs/00_architecture.md`.

## 5. Périmètre 3D (décision du 2026-12-15 : pas de casque VR disponible)

- **Mode A, écran plat (repli)** : `WBP_Main`, jouable à plat. Reste la version de référence.
- **Mode B, 3D à la première personne sur PC (écran plat)** : le joueur est un technicien dans l'aile ; poste de contrôle en salle, leviers de porte visés à la souris, combiné radio. Clavier/souris ou manette. Pawn `BP_FPPawn`.
- **VR (OpenXR)** : optionnelle, jamais testée (aucun casque VR). Le plugin reste activé ; aucune promesse de livraison en VR.
- **Règle** : le pawn et les acteurs de la scène ne décident rien ; ils appellent le GameMode (par exemple `RequestDoorToggle`). Les règles de la nuit ne changent pas.
- Choix du mode : `PC_Lockdown` crée `WBP_Main` (mode A) ou possède `BP_FPPawn` (mode B), selon `ControlMode`.
- Détail : `docs/specs/06_vr_deplacement.md` (nom historique, lire « 3D première personne »), `docs/audit_vr_ui_assets.md`, `docs/plan_vr_sessions.md`.

## 6. Hors périmètre

Autres nuits, multijoueur, Quest autonome, C++.
