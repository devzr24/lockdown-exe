# LOCKDOWN.EXE – Plan de travail

Base du plan : le GDD (version révisée), le retour de l'enseignant, et les technologies vues en cours (UI et HUD, animations, game feel et game juice, Fab) pour décider quoi utiliser.

## 1. Ce que le plan doit respecter

### Retour de l'enseignant → décisions

| Retour | Décision dans le plan |
|---|---|
| Il manquait une esquisse de l'interface | Maquette de l'écran principal (5 fenêtres) faite, à insérer dans le GDD et à suivre pour construire `WBP_Main` |
| Une seule nuit suffit, deux au maximum | Un tutoriel intégré et une seule nuit. Une variante de la nuit seulement si tout est stable |
| La 3ᵉ personne n'a pas d'intérêt, ne pas y mettre l'accent | Aucune scène 3D jouable, aucun personnage. Le jeu s'ouvre sur l'interface plein écran |
| Une boucle complète fonctionnelle plutôt que des demi-mesures | Première version jouable de bout en bout à la fin de la semaine 2 |
| Bien gérer interactions, effets visuels et sonores | Semaine 4 entière dédiée au juice, plus des retours visuels et sonores dès la semaine 2 |

### Technologies retenues (à partir des cours)

| Sujet du cours | Utilisation dans LOCKDOWN.EXE |
|---|---|
| Blueprints (obligatoires) | Toute la logique |
| `GameMode`, `GameState`, `PlayerController` | Règles de la nuit, état de la partie, création de l'interface et entrées |
| UI et HUD (UMG, Widget Blueprint, Canvas Panel, ancrages, boutons) | Les 5 fenêtres du poste de travail, le menu principal |
| Event Dispatchers au lieu du polling | Mise à jour de l'interface sans `Event Tick` |
| Animations | Animations de widgets UMG (clignotement, apparition, tremblement), animation de matériaux, silhouettes animées dans la vue de zone (voir 4.3). Pas de squelette ni d'Animation Blueprint, car il n'y a pas de personnage jouable |
| Game feel | Réactivité des clics : réponse immédiate, délai court avant la conséquence, anticipation des alertes |
| Game juice | Sons à chaque action avec variation de hauteur, secousse de l'interface ou `Camera Shake`, effets Niagara, flash et pulsation |
| Niagara | Étincelles, parasites, particules de la salle des serveurs |
| Fab | Sons, polices, textures d'interface, effets d'ambiance |

## 2. Contenu du jeu, tiré du GDD

- **Zones :** six zones, état d'infection de 0 à 3, mise à jour toutes les 2 secondes.
- **Portes :** verrouiller et déverrouiller, une porte verrouillée bloque l'infection un temps limité.
- **Énergie :** budget limité réparti entre portes, vues de zones et radio.
- **Horloge :** une nuit jusqu'à l'aube.
- **Survivants :** un puis deux groupes, moral qui influence l'obéissance.
- **Radio et messagerie :** consignes aux survivants, 5 à 8 courriels qui racontent la cause de l'éclosion.
- **Terminal :** `verrouiller`, `deverrouiller`, `etat`.
- **Dégradation de l'interface :** plus l'infection avance, plus les fenêtres se corrompent.
- **Deux fins :** évacuation des survivants, ou reprise du réseau au prix du serveur.
- **Comportements émergents voulus :** porte laissée ouverte comme appât, zone sacrifiée, fonction coupée pour alimenter une autre.

## 3. Répartition avec Codex

Les Blueprints sont des fichiers binaires. Codex ne peut pas les modifier. Il travaille sur du texte, et tu construis dans l'éditeur Unreal.

| Codex | Toi |
|---|---|
| Spécifications précises des Blueprints (variables, fonctions, dispatchers, ordre des nodes) | Création des Blueprints, widgets, matériaux, animations |
| CSV des Data Tables, textes des courriels, de la radio, du tutoriel et des fins | Import des CSV, création des structs |
| Relecture à partir de captures et d'erreurs | Tests, équilibrage, build |
| Journal et checklists | Git, commits |

Fichiers à mettre dans le dépôt : `AGENTS.md`, `docs/GDD.md`, `docs/specs/`, `docs/journal.md`, `data/*.csv`.

### AGENTS.md à donner à Codex

```
# Projet : LOCKDOWN.EXE (Unreal Engine 5.8, Blueprints uniquement)

Jeu de gestion de crise en interface plein écran : le joueur verrouille des portes, gère
l'énergie et guide des survivants par radio, dans une aile de six zones, une seule nuit.
Le GDD est dans docs/GDD.md. Une seule nuit, tutoriel intégré, aucune scène 3D jouable.

## Règles
- Blueprints uniquement. Ne propose jamais de C++.
- Tu ne peux pas modifier les .uasset. Tu écris des spécifications et des CSV.
- Pas d'Event Tick pour l'interface : Event Dispatchers et Bind Event.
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
```

## 4. Plan semaine par semaine

### Étape 0 : préparation (1 à 2 jours)

1. Demande à ton prof si le plan à une nuit lui convient, et montre-lui la maquette.
2. Dans Epic Games Launcher, lance Unreal Engine 5.8 et crée un projet : Games, modèle Blank, Blueprint, Desktop, sans Starter Content. Nomme-le `LockdownExe`.
3. Initialise Git avec le `.gitignore` d'Unreal, premier commit.
4. Crée les dossiers de contenu : `Blueprints`, `UI`, `Data`, `Materials`, `Audio`, `VFX`, `Maps`.
5. Crée les niveaux `L_MainMenu` et `L_Night1`.
6. Fixe la direction visuelle : palette (fond sombre, vert, ambre, rouge d'urgence), une police monospace, trois références d'écrans.
7. Mets `AGENTS.md` et le GDD dans le dépôt, puis demande à Codex `docs/specs/00_architecture.md`.

### Semaine 1 : simulation et plan (objectif : l'infection se propage et le plan réagit)

Spec `01_simulation.md` (Codex) :
- `GS_Lockdown` : tableau des zones, groupes, énergie, horloge, dispatchers `OnZoneChanged`, `OnEnergyChanged`, `OnClockChanged`.
- Fonction `SimulationStep` appelée par un Timer de 2 secondes : copie de l'état, propagation aux voisins si la porte est ouverte avec une probabilité, application d'un coup.
- Fonction `SetDoorLocked`, avec coût en énergie et durée de tenue de la porte.

Toi :
1. Crée les structs, l'enum, `GM_Lockdown`, `GS_Lockdown`, `PC_Lockdown`.
2. Teste la simulation avec `Print String`, sans interface.
3. Crée `WBP_Main` (Canvas Panel, ancrages) avec le plan : six boutons de zone, sept boutons de porte, couleurs selon l'état.
4. `PC_Lockdown` crée le widget, met l'entrée en mode interface et affiche la souris.
5. Les widgets s'abonnent aux dispatchers avec `Bind Event`.
6. Premier retour sonore : un son de clic avec hauteur aléatoire entre 0,9 et 1,1.

Fin de semaine : tu cliques sur une porte, elle change de couleur avec un son, et l'infection avance.

### Semaine 2 : boucle complète jouable (objectif : une partie du début à l'aube)

Spec `02_boucle.md` (Codex) :
- Horloge de nuit, aube à `NightLengthSeconds`.
- Énergie : coût continu, désactivation de la fonction la moins prioritaire à 0.
- Victoire : aube atteinte avec au moins un groupe en vie. Défaite : tous les groupes perdus.
- `WBP_ZoneView`, `WBP_TopBar` (horloge, énergie, alerte), écrans de victoire et de défaite, `WBP_MainMenu`.
- Game feel : le clic sur une porte répond tout de suite (voyant, son), la conséquence arrive avec un court délai.

Toi : implémente, joue une partie complète, fais un **premier build packagé Windows**.

Fin de semaine : une partie complète est jouable, avec victoire et défaite.

### Semaine 3 : contenu et systèmes de communication (objectif : la nuit complète avec histoire et fins)

Codex produit :
- `data/DT_Events.csv` : 10 à 15 événements radio.
- `data/DT_Emails.csv` : 5 à 8 courriels sur la cause de l'éclosion.
- `data/DT_Balance.csv` : valeurs de départ.
- Textes du tutoriel et des deux fins.

Spec `03_radio_terminal.md` (Codex) :
- `WBP_Radio` : message, trois choix, appel de `ApplyChoice` dans le `GM`.
- Moral : probabilité d'obéir selon le moral du groupe.
- `WBP_Terminal` : `EditableText`, `Parse Into Array`, `Switch on String`, messages d'erreur.
- `WBP_Mail` : liste des courriels débloqués selon l'heure.
- Tutoriel intégré : les premiers événements guident le joueur.

Toi : importe les CSV, crée les widgets, branche les deux fins.

Fin de semaine : la nuit complète se joue avec son histoire, ses deux fins et son tutoriel.

### Semaine 4 : animations, game juice, visuel, son, équilibrage

Spec `04_juice.md` (Codex).

#### 4.1 Dégradation de l'interface (cœur du visuel)
- `MPC_Corruption` (paramètre `Corruption`, 0 à 1) mis à jour par le `GS` selon l'infection moyenne.
- `M_PostCorruption` : bruit, lignes de balayage, décalage des canaux de couleur.
- Si le post-traitement n'affecte pas l'UMG : matériaux d'interface par fenêtre.
- Effets Blueprint : texte brouillé, fenêtre qui se fige, fausse alerte occasionnelle.

#### 4.2 Animations d'interface (UMG)
- Alerte qui clignote, fenêtres qui apparaissent avec un léger dépassement (overshoot), porte qui pulse en changeant d'état, texte de terminal qui s'écrit lettre par lettre.
- Pulsation du voyant d'énergie quand elle est basse.

#### 4.3 Animation dans la vue de zone
- Silhouettes ou formes schématiques animées (statique et défilement en matériau, ou séquence de sprites).
- Optionnel : un personnage animé avec ses animations (pack de Fab) vu dans la caméra de zone, uniquement si le reste est terminé.

#### 4.4 Game juice
- Son : ambiance en couches (bourdonnement des serveurs, alarmes, statique) qui monte avec `Corruption`, voix de la radio filtrées avec bruit, sons de clic, silence avant les gros événements.
- `Camera Shake` ou tremblement de widget aux alertes majeures, avec modération.
- Niagara : étincelles et parasites aux changements d'état importants.
- Flash et pulsation sur les zones qui changent d'état.

#### 4.5 Équilibrage et finition
- Commande de débogage pour accélérer le temps, test de plusieurs parties.
- Ajuste `DT_Balance` jusqu'à ce que sauver tout le monde soit impossible, mais que sauver presque tout le monde soit possible.
- Deux fins vérifiées, build final packagé, vidéo de démonstration.

Fin de semaine : build final stable, interface qui se dégrade visiblement, sons et effets en place.

## 5. Boucle de travail avec Codex

1. Demande une spec courte pour un seul système.
2. Implémente-la dans l'éditeur.
3. Teste immédiatement.
4. En cas de problème, envoie une capture du Blueprint ou l'erreur.
5. Commit et mise à jour de `docs/journal.md`.

Prompts types :
- « Écris docs/specs/01_simulation.md pour la propagation de l'infection. Liste variables, fonctions, dispatchers, ordre des nodes et un test. »
- « Génère data/DT_Events.csv avec 12 événements radio pour la nuit 1. »
- « Voici ma capture et l'erreur. Pourquoi le dispatcher ne se déclenche-t-il pas ? »
- « Relis cette spec : y a-t-il un Event Tick à remplacer par un dispatcher ? »

## 6. Règles pour garder la portée

- Une seule nuit avec tutoriel intégré. La variante de la nuit seulement si tout est stable.
- Pas de scène 3D jouable ni de personnage contrôlé.
- Un build jouable à la fin de chaque semaine.
- Si le retard s'installe, coupe du contenu (événements, courriels, effets optionnels), jamais un système de la boucle principale.

## 7. Critères de réussite

- Une partie se joue du début à l'aube sans erreur.
- Un joueur comprend l'interface en moins de 2 minutes grâce au tutoriel.
- Victoire et défaite sont possibles, avec des résultats qui dépendent des choix.
- Les deux fins sont atteignables.
- L'interface se dégrade visiblement avec l'infection, avec sons et effets associés.
- Le build packagé est stable.
