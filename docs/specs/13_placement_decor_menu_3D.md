# 13 · Placement du poste dans L_MainMenu

[Transforms et lumières à reporter dans Details](../placements_menu_3D.csv) · [Montage UMG](12_montage_umg_menu_principal.md) · [Référence à 720p](../assets_ui/apercu_menu_720p.png) · [Gabarit interactif de cadrage à 720p](../assets_ui/gabarit_cadrage_menu_720p.html)

Ces coordonnées donnent une composition de départ reproductible pour le menu après le gel. Elles utilisent les échelles d’import du projet et un cadrage calculé à 16:9. Le montage, les limites des meshes et l’exposition restent à vérifier dans Unreal.

## 1. Définir le repère

- Poser `Origine_Menu`, acteur vide, à **(0, 0, 0)** dans une zone libre de `L_MainMenu`. Si l’origine est occupée, translater l’ensemble en conservant les transforms relatifs. Unités en centimètres, Z vers le haut, +Y vers le fond. La caméra se trouve côté −Y.
- Dans le panneau Details, affecter les rotations par nom d’axe. Le CSV donne **Pitch, Yaw, Roll**. Dans Unreal, Pitch correspond à Y, Yaw à Z et Roll à X dans les champs de rotation du transform. Utiliser les points cibles du CSV pour contrôler l’orientation de la caméra et des lumières.
- Attacher les acteurs du décor à l’origine en conservant les coordonnées relatives. Le pivot du bureau représente le sol. Placer le plateau et ses accessoires à partir de ce repère.

## 2. Assembler les vrais assets

| Objet | Mesh à rechercher | Position de départ | Rotation et échelle |
|---|---|---|---|
| Bureau | `Table_m_Table_0` | (0, 0, 0) | Rotation zéro, échelle 1 |
| CRT | `crt_monitor` | (60, 20.8, 132.6) | Yaw 90°, échelle uniforme 0.0022 |
| Talkie G1 | `sci-fi_walkie-talkie` | (47, −33, 103) | Rotation zéro, échelle uniforme 0.35 |
| Talkie G2 | `sci-fi_walkie-talkie` | (21, −33, 103) | Rotation zéro, échelle uniforme 0.35 |

Le scale et le transform d’origine du CRT viennent de [j3_desk.py](../../tools/tests/j3_desk.py). Dans la salle, le mesh du talkie a une échelle de 0.35 et un offset de 6 cm à l’intérieur de son Blueprint. Ici, le CSV désigne directement les mesh actors et leurs pivots. Ne pas ajouter cet offset une seconde fois. Les deux radios du poste en jeu donnent Z=103 comme repère initial. [Construction du talkie](../../tools/tests/j3_objs.py) · [Placement dans la salle](../../tools/tests/j3_place.py)

- Depuis une vue latérale, contrôler le contact du dessous des radios avec la table. Corriger chaque Z de la différence mesurée. Garder un écart de 26 cm entre les pivots et ajuster X seulement si les deux silhouettes se touchent.
- Le CRT du poste est assemblé avec plusieurs morceaux du pack Office. Si le CRT semble flotter une fois posé avec la table seule, comparer sa base à celle de `BP_ControlDesk`. Reprendre le support visible ou abaisser le CRT jusqu’au contact. Si une antenne ou un écran tourne le dos à la caméra, corriger seulement le Yaw en gardant le pivot.
- Utiliser des Static Mesh Actors en `NoCollision`. Les boutons du menu restent dans UMG. Pour le fond, reprendre un panneau du Megakit déjà présent dans l’aile, par exemple `WallAstra_Straight`. Exposer sa face côté −Y et la placer autour de Y=101 en tenant compte de son pivot. Laisser le fond derrière les objets, sans cloison opaque entre la caméra et la table.

## 3. Cadrer à 720p

1. Placer `Camera_Menu` à **(144, −330, 164)**. Angle horizontal **56°**, ratio **16:9**, cible **(144, 26, 113)**. La caméra regarde vers +Y avec une légère plongée. Rotation **Pitch −8.15°, Yaw 90°, Roll 0°**.
2. Vérifier la vue avec l’overlay UMG en place, à 1280 × 720. La zone gauche jusqu’à X=524 est réservée au texte. Avec le cadrage de départ, la projection des pivots se situe environ à **(927, 296)** pour le CRT, **(1026, 433)** pour G1 et **(1129, 433)** pour G2. Ces points sont des repères de composition. La silhouette à l’écran dépend des dimensions du mesh.
3. Si G2 est coupé à droite, déplacer la caméra et sa cible de **−10 cm en X** ensemble, puis contrôler la marge. Si le poste occupe trop de place, augmenter le FOV de **2°** à la fois. Si les deux talkies se chevauchent, corriger d’abord leur position et leur rotation.
4. Garder le cadrage fixe. Utiliser le dégradé UMG pour protéger les boutons et le titrage. Comparer à 1920 × 1080 puis dans une fenêtre 16:10, en vérifiant que l’antenne la plus à droite reste dans le champ.

Le gabarit permet de superposer une capture Unreal 16:9 depuis le navigateur et de simuler ensemble le déplacement en X de la caméra et de sa cible. Mesurer les écarts avec une capture prise sans UMG, appliquer les nouvelles valeurs dans Unreal, puis reprendre une capture. Le gabarit déplace les points calculés. La capture reste fixe et permet la comparaison avant/après.

## 4. Régler les quatre lumières

| Lumière | Point visé | Valeurs initiales | Ce qu’elle doit faire apparaître |
|---|---|---|---|
| Principale, Rect Light | Centre du plateau | 1800 lm, 4600 K, source 100 × 60 cm | Contours du CRT et du bureau. Ombres douces |
| Froide, Rect Light | Côté du CRT | 750 lm, 8000 K, source 55 × 35 cm | Séparation du CRT et du fond |
| Radios, Spot Light | Entre les deux talkies | 300 lm, 3000 K, cônes 17° et 28° | Dessiner les deux silhouettes sans surexposer le CRT |
| Fond, Spot Light | Panneau derrière le poste | 420 lm, 6800 K, cônes 25° et 42° | Rendre le métal lisible et garder la partie gauche sombre |

Renseigner l’unité **Lumens** et activer **Use Temperature** pour les quatre sources avant la comparaison. Commencer avec une exposition constante dans le menu. Tester d’abord la source principale seule, puis ajouter la froide, l’ambre et enfin le fond. Ces intensités sont des valeurs initiales à corriger sur capture. `Prop_Light_Wide` peut habiller le plafond. Conserver la Rect Light comme éclairage effectif et vérifier que le capot reste hors champ.

## 5. Recette de montage

1. Prendre une capture à 720p sans UMG pour vérifier les appuis, le cadrage et les deux antennes. Puis reprendre la même capture avec le menu pour vérifier leur séparation du titre et des boutons.
2. Constater que la caméra de menu s’active au lancement. Lancer une nuit et revenir au menu. Vérifier le retour à la même vue et l’absence d’interaction avec les deux talkies du décor.
3. Si un transform doit bouger, reporter dans le CSV la valeur réellement retenue et joindre la capture. La validation du placement se fait dans Unreal et dans le paquet Windows.
