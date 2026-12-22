# 20 · Menu principal : cour de service devant le sas B4

Remplace le décor « bureau » de la [spec 13](13_placement_decor_menu_3D.md). Le montage UMG reste celui de la [spec 12](12_montage_umg_menu_principal.md).

![Plan à 720p, sans interface](../captures/menu_exterieur_720p.png)

## Variables, fonctions, événements, dispatchers
Aucun. Le décor ne décide rien et aucun Blueprint n'est modifié. Pas de Tick.

## Contenu de `L_MainMenu` (acteurs tagués `LK_Ext`, dossier `Exterieur`)
| Élément | Acteur | Réglage principal |
|---|---|---|
| Cadrage | `Camera_Menu` | (0, -750, 170), tangage 1°, yaw 90°, FOV 60°, 16:9, Auto Activate for Player 0 |
| Façade et porte | `Facade`, `Porte_B4`, `Plaque_SAS_B4` | porte centrée en X = -180 |
| Interphone, voyant | `Interphone`, `Voyant` | à gauche de la porte |
| Clôture, lisière | `Grille_0-2`, `Poteau_0-3`, `Pin_*` | pins en cônes sombres, sans `pine_tree_01` |
| Lumières | `Projecteur` (1900 lm), `Lune`, `Contre_Jour`, `Lisere_Grille`, `Lueur_Voyant` | exposition manuelle, biais 0 |

## Ordre de montage (éditeur fermé)
1. `tools/tests/ext_step1.py` : import sous `/Game/LOCKDOWN/Environment/Exterior`.
2. `tools/tests/ext_step2.py` : matériaux.
3. `tools/tests/ext_step3.py` : scène (rejouable, ne supprime que ses acteurs).
Lancement : `powershell -File tools/tests/ext_run.ps1 -Scripts ext_step3.py -Shot` (prépare `%TEMP%\lockdown_s4` comme `run.ps1`).

## Juice
- Visuel : faisceau du projecteur, pluie défilante (`M_ExtRain`, `Panner`), voyant vert.
- Sonore : `Ambiance_Vent` (`SW_Amb_Joth_Depths`, volume 0,5). Grésillement radio : non fait.

## Comment tester
1. `ext_pie_test.py` : en PIE, la vue active est `Camera_Menu` et un seul `WBP_MainMenu` existe.
2. À la main, à 1280 × 720 et 920 × 518 : la porte se repère d'un coup d'œil, les boutons restent lisibles, la pluie tombe, le son boucle sans coupure.
3. Dans un paquet : textures, texte « SAS B4 » et pluie présents.

## Non fait
- Fond transparent à droite de `WBP_MainMenu` (spec 12) : nécessaire pour voir la scène.
- Plan à l'aube pour le bilan, prologue.

## Cour d'entrée jouable (`L_Night1_3D`)
Le joueur démarre dehors et entre à pied dans B1. Variables, fonctions, événements, dispatchers : aucun. Aucun Blueprint modifié.

Montage (éditeur fermé) : `tools/tests/court_step1.py`, rejouable, acteurs tagués `LK_Court`.
- `MurS` raccourci à x = 400..3600, ouverture de 180 × 260 cm centrée en x = 200, panneau `K_S0_WallAstra_Straight` masqué.
- Cour x = -150..850, y = -860..-60, avec sol, parements, clôture et trois volumes invisibles.
- `Joueur` déplacé à (280, -640, 92), yaw 97°.
- Plaque « ENTRÉE B1 » (B4 reste la sortie, de l'autre côté de l'aile).

Juice : projecteur, voyant vert, interphone décoratif, pins et ciel. Pas de pluie ni de son dans la cour.

Tests : `court_test.py` (le gabarit passe du départ à B1, la clôture l'arrête), `b_test.py`, `menu25_test.py` (SC=night, SC=fx).
À la main : marcher jusqu'à B1 après le briefing, essayer de sortir de la cour, lire les consignes qui supposaient un départ face au sud (« derrière vous »).
Retour arrière : restaurer `L_Night1_3D.umap` depuis git.

![Départ](../captures/cour_depart.png)
![Côté grillage](../captures/cour_cote.png)
