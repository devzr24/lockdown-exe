# Projet : LOCKDOWN.EXE (Unreal Engine 5.8, Blueprints uniquement)

Jeu de gestion de crise en 3D à la première personne (écran plat, clavier/souris ou manette ; VR optionnelle, non testée faute de casque) : le joueur, technicien dans l'aile, se déplace,
verrouille des portes, gère l'énergie et guide des survivants par radio, dans six zones, une seule nuit.
Le mode A (WBP_Main) reste le mode de repli ; le mode B est la salle 3D jouée à la première personne (BP_FPPawn). Voir docs/specs/06_vr_deplacement.md.
Le GDD est dans docs/GDD.md. Une seule nuit, tutoriel intégré.

## Règles
- Blueprints uniquement. Ne propose jamais de C++.
- Les .uasset peuvent être modifiés par les scripts Python de tools/ (dérogation du propriétaire, 2026-12-21), jamais à la main en binaire. Avant chaque script : éditeur Unreal fermé, copie de sauvegarde du .uasset visé, un seul changement par script, essai `*_test.py` ensuite. Voir tools/README.md. Tu continues d'écrire les spécifications et les CSV.
- Pas d'Event Tick pour l'interface : Event Dispatchers et Bind Event.
- 3D : le pawn (BP_FPPawn, ou BP_VRPawn si la VR est ajoutée) et les acteurs de la scène ne décident rien ; ils appellent le GameMode.
- GameMode = règles. GameState = état, sans décision. PlayerController = entrées et interface.
- Chaque action du joueur passe par une fonction du GameMode ou du GameState,
  que ce soit un clic ou le terminal.
- Préfixes : WBP_, GM_, GS_, PC_, S_ (struct), E_ (enum), DT_ (Data Table), M_ (matériau), MPC_.
- Les valeurs d'équilibrage sont dans DT_Balance, jamais codées en dur.
- Une spec liste : variables (nom, type, défaut), fonctions, événements, dispatchers,
  ordre des nodes principaux, et comment la tester.
- Chaque système a un retour visuel et sonore prévu (juice) dans sa spec.
- Langue : français, ton sobre.

## Données
- S_Zone : Id, Neighbors, Infection (0-3), DoorStates, CameraOn.
- S_Group : Id, Size, ZoneId, Morale (0-100), Status (E_GroupStatus : Alive, Moving, Dead, Evacuated).
- DT_Events : Minute, Type, Text, Choice1-3, Consequence1-3.
- DT_Emails : Sender, Subject, Body, UnlockMinute.
- DT_Balance (une ligne) : SimInterval, SpreadProbability, DoorHoldSeconds, DoorEnergyCost,
  CameraEnergyCost, RadioEnergyCost, NightLengthSeconds, StartEnergy.
