# Assets gratuits sur Sketchfab

Liste du 14 décembre 2026, établie à partir de recherches sur sketchfab.com. **Je n'ai ouvert aucune page de modèle et rien téléchargé.** Les licences et les nombres de triangles viennent des extraits des résultats : à confirmer sur chaque page. Un modèle peut être retiré, devenir payant ou changer de licence.

## Avant de télécharger

- **Compte** : Sketchfab demande un compte gratuit pour télécharger.
- **Licence** : lire la licence de chaque modèle (zone à droite de la page).
  - **CC0** : aucun crédit demandé.
  - **CC Attribution (CC BY)** : utilisable, **crédit obligatoire** (auteur, titre, lien, licence). Ajouter une ligne dans `docs/credits_assets.md` et un écran de crédits dans le jeu.
  - **CC BY-NC** et dérivés « non commercial » : acceptable pour un projet scolaire, mais pas si le jeu est publié ou vendu. À éviter par prudence.
  - **Standard / Store** : payant, ne pas utiliser.
  - Éviter les modèles « Editorial » ou avec une marque réelle.
- **Format** : choisir FBX ou glTF/GLB dans la fenêtre de téléchargement (le .blend est possible mais demande Blender).
- **Dans Unreal** : l'import se fait par FBX ou glTF (importateur Interchange). Prévoir : contrôle de l'échelle (centimètres), du pivot, des normales et des matériaux (les matériaux Sketchfab arrivent souvent mal réglés), puis création de LOD si le modèle dépasse le budget VR.
- **Triangles** : le budget de l'audit (§6.4) vise environ 1 à 2 millions de triangles à l'écran pour toute la scène. Un modèle de 1,6 million est exclu.
- Un modèle de personnage n'utilise pas le squelette d'Epic : il faudra le **retargeter** vers Manny/Quinn pour réutiliser leurs animations (outil IK Retargeter du moteur), ou utiliser ses propres animations.

## 1. Salle de contrôle et intérieurs

| Modèle | Auteur | Triangles | Licence indiquée | Remarque |
|---|---|---|---|---|
| [Low poly - Sci-Fi control room [FREE]](https://sketchfab.com/3d-models/low-poly-sci-fi-control-room-free-download-69a97b5821424674a5c559efdca0dcc6) | IQINISO | ~1,8 k | CC BY | **Premier choix** pour le poste : très léger |
| [Scifi Garage - low poly](https://sketchfab.com/3d-models/scifi-garage-low-poly-a23ecd253ec447de8290dee291e6e7ca) | morajabizade | ~6,5 k | CC BY | Écrans et ambiance de salle de contrôle |
| [Sci-Fi Interior Pack LowPoly](https://sketchfab.com/3d-models/sci-fi-interior-pack-lowpoly-a56f351b52c345e988f4bba7004262f0) | noahm1216 | ~2,6 k | CC BY (note de l'auteur ambiguë : vérifier) | Modulaire, inclut un terminal |
| [LowPoly SciFi Modular Interior Pack](https://sketchfab.com/3d-models/lowpoly-scifi-modular-interior-pack-b09e36b8e9d843deb82ffcba8d31cfcc) | Raoul_in_Red | non lu | non lu | Pack modulaire à ouvrir |
| [Scifi Control Room](https://sketchfab.com/3d-models/scifi-control-room-7e68ba6cbabf421db1cae503fb4d5c4d) | Dyonos | non lu | non lu | À ouvrir |
| [Low Poly Office Furniture Set](https://sketchfab.com/3d-models/low-poly-office-furniture-set-481e011d16d648af8442362456fe4415) | Anaïs3Dcraft | ~1,2 k | CC BY | Bureaux et chaises |

## 2. Couloirs, bunker, portes

| Modèle | Auteur | Triangles | Licence indiquée | Remarque |
|---|---|---|---|---|
| [Sci-fi Bunker](https://sketchfab.com/3d-models/sci-fi-bunker-2567a460d6cc475fa679e877c78f05d3) | gregwagner | ~17,6 k | CC BY | Base militaire souterraine modulaire : **meilleur candidat pour l'aile** |
| [Underground Storage Facility](https://sketchfab.com/3d-models/underground-storage-facility-e9fd2ef8944c47fba42c996a214b9ede) | Velfet | ~27,8 k | CC BY | Installation souterraine |
| [Bunker Door](https://sketchfab.com/3d-models/bunker-door-153c7436da9b47e59f7539c1c54104f1) | Skotchet | non lu | non lu | Pour les 7 portes |
| [Sci Fi Doors (collection)](https://sketchfab.com/tech281/collections/sci-fi-doors) | tech281 | variable | variable | Plusieurs portes ; chaque modèle a sa licence |
| [Sci-fi (collection)](https://sketchfab.com/l33tkim/collections/sci-fi-14c4e5b9afdc4792aeaf571f08413dd5) | l33tkim | variable | variable | Contient des couloirs |
| [Under Ground Bunker](https://sketchfab.com/3d-models/under-ground-bunker-8f053b33a8a54d79af3166ad3e698cd9) | TaeAnPark | ~57 k | non affichée | Trop lourd pour être répété |

À éviter : [Underground Complex](https://sketchfab.com/3d-models/underground-complex-2d6d36021a2148179ebc3bc757268baf) (environ 1,6 million de triangles).

## 3. Leviers, interrupteurs, panneaux

| Modèle | Auteur | Triangles | Remarque |
|---|---|---|---|
| [Simple Industrial ON/OFF Switch](https://sketchfab.com/3d-models/simple-industrial-onoff-switch-7dac7f04ca474bf681b56fada14f5025) | trashbinkr | ~196 | Levier fonctionnel, marquages ON/OFF : **bon pour les 7 leviers de porte** |
| [Modular Industrial Electrical Switchboard](https://sketchfab.com/3d-models/modular-industrial-electrical-switchboard-31b3fa1beafd42a6ba73a83631bc38de) | readmftah517 | non lu | Cadre, interrupteurs et jauges séparés, pivots pour l'animation, FBX : **bon pour le disjoncteur d'énergie** |
| [Industrial Switches](https://sketchfab.com/3d-models/industrial-switches-2624ece538dd4b2faeb8ba2d431750f6) | Mark Blosser | ~4 k | Interrupteurs animés |
| [Low Poly Functional Props – Sci-Fi Mission Pack](https://sketchfab.com/3d-models/low-poly-functional-props-sci-fi-mission-pack-a08155f445b64e4b8fd9ebbd60408bfd) | Anaïs3Dcraft | ~11 k | Interrupteurs, boutons, leviers, jauges, clés |
| [Switch](https://sketchfab.com/3d-models/switch-d7a2e1953f6a4e4eb9addc0d8cd95d6c) | FerniPlayer | ~12,8 k | Trop dense pour un usage répété |
| Collections [Buttons and Switches](https://sketchfab.com/Areltoid/collections/buttons-and-switches-579cb503882c4f3da81499c012e1eaaa) et [Switches and Keypads](https://sketchfab.com/welham14/collections/switches-and-keypads-c15b4f9f13a5493781e2de7104068a4f) | Areltoid, Welham14 | variable | À parcourir ; chaque modèle a sa licence |

À éviter : [Control Panel 2](https://sketchfab.com/3d-models/control-panel-2-10-low-poly-pieces-5121b1cda0564d9da675146dfd85976c) et [Control Panel 3](https://sketchfab.com/3d-models/control-panel-3-10-pieces-86b9c40cf7a3463e8f8f0a1fab3992ac) (environ 95 k triangles chacun malgré le nom « low poly », téléchargement redirigé vers ArtStation).

## 4. Terminaux et moniteurs CRT

| Modèle | Auteur | Triangles | Licence indiquée |
|---|---|---|---|
| [CRT Monitor](https://sketchfab.com/3d-models/crt-monitor-e2dd2887a8904e4fa3d5a32e2935adb9) | James.Harness | ~1,1 k | gratuit (licence à lire) |
| [Low Poly Retro CRT Monitor](https://sketchfab.com/3d-models/crt-computer-monitor-f2ff0013f86e4cd0a2aee183a23bdfee) | fizyman | ~3,7 k | CC BY (matériaux coque et verre séparés) |
| [Old CRT Monitor Model](https://sketchfab.com/3d-models/old-crt-monitor-model-8a658b94c60140e0bbdfc78f30ac8e2f) | Dio Pieretti | non lu | CC BY (textures écran allumé, éteint, avec onglet) |
| [Old Computer](https://sketchfab.com/3d-models/old-computer-a5a0d932d4ce4203a09ff8f72003a508) | Norah | ~24 k | CC BY (terminal rétro sci-fi des années 1970) : pour **le terminal principal** |
| [Realistic Old Monitor](https://sketchfab.com/3d-models/realistic-old-monitor-retro-3d-model-2e03f344d4aa4b09a7616da4b52bf037) | GAMICO | ~846 | le téléchargement passe par un lien externe : lire les conditions |
| [Retro Computer](https://sketchfab.com/3d-models/retro-computer-ac4481384d3e46b3aa7e5498eaf0b069) | xohoos22 | ~86 k | Trop lourd pour la VR, sauf pièce unique de décor |

## 5. Radio

| Modèle | Auteur | Triangles | Remarque |
|---|---|---|---|
| [Handheld Transceiver](https://sketchfab.com/3d-models/handheld-transceiver-lowpoly-e098706085a44898abbd549693d12a64) | VyrianStudios | ~1,3 k | Le plus léger, texturé |
| [Portable Radio – Walkie Talkie (Dual Band)](https://sketchfab.com/3d-models/portable-radio-walkie-talkie-dual-band-0b44c0e7c01c4ba883d748640c022d8e) | KrylatovKim | ~4,4 k | Textures 4k et 2k, écran séparé : **premier choix pour le combiné** |
| [PSX-Style Horror Walkie-Talkie](https://sketchfab.com/3d-models/psx-style-horror-walkie-talkie-554bd3876a76416cb5c345fd5748355a) | Company0fWolves | très bas | Style PSX, CC BY ; ne colle pas à un décor réaliste |
| [Low poly walkie talkie](https://sketchfab.com/3d-models/low-poly-walkie-talkie-5ca22d1e1d964962ae4e4b82d1e549a8) | Atharv | non lu | À ouvrir |

À éviter : [US Army Radio Walkie Talkie](https://sketchfab.com/3d-models/us-army-radio-walkie-talkie-091c6b1e11174c22b4d8f95475b668cf) (Sketchfab Store, payant).

## 6. Survivants

| Modèle | Auteur | Triangles | Licence indiquée | Remarque |
|---|---|---|---|---|
| [3D Zombie Apocalypse Survivor Male Character](https://sketchfab.com/3d-models/3d-zombie-apocalypse-survivor-male-character-f56ffc64d18c40cf95d17559542ca44c) | codersan | ~10 k | CC BY | Rig humanoïde ; **meilleur compromis** |
| [Low Poly Survivor Model](https://sketchfab.com/3d-models/low-poly-survivor-model-38dd20dd26b94e318099282d4e7430ba) | 1Angelika_A | ~3,1 k | CC BY | Rig non confirmé |
| [Rigged Low Poly Character](https://sketchfab.com/3d-models/rigged-low-poly-character-29797abe9c3b46a9bffd7e91183722a1) | Red1C3 | non lu | non lu | Animations de marche |
| [Low Poly Character Rigged](https://sketchfab.com/3d-models/low-poly-character-rigged-1f290af6cc434648baf42b8ab28570c4) | timeforrick | ~460 | CC BY | Format .blend |
| [Post-Apocalyptic Survivors](https://sketchfab.com/3d-models/post-apocalyptic-survivors-low-poly-characters-83dec43ae93f41948aead993b4abdb70) | Jajji3D | ~52,6 k | non lue | Rigué mais lourd |

Un seul survivant bien animé suffit : cinq instances du même modèle avec des matériaux de teinte différente (déjà prévu : posture selon le moral).

## 7. Ce que Sketchfab ne remplace pas

- Les **sons** (voir [assets_gratuits.md](assets_gratuits.md) §4).
- Les **matériaux** d'écran, d'hologramme et d'infection, à fabriquer dans le projet.
- Les **animations** : un modèle venu de Sketchfab n'utilise pas le squelette d'Epic.
- La **cohérence visuelle** : mélanger un kit PSX, du low poly cartoon et un modèle réaliste donne un décor disparate. Choisir un style (réaliste bas poly de préférence) et s'y tenir.

## 8. Plan d'import minimal

1. Salle : IQINISO + Sci-fi Bunker (couloirs) + Bunker Door (portes).
2. Leviers : Simple Industrial ON/OFF Switch ×7. Disjoncteur : Modular Industrial Electrical Switchboard.
3. Terminal : Old Computer. Moniteurs : CRT Monitor (James.Harness), ×6.
4. Radio : Portable Radio Dual Band.
5. Survivant : codersan, retargeté vers Manny/Quinn.
6. Tout ajouter dans `docs/credits_assets.md` (auteur, titre, lien, licence) et dans l'écran de crédits du jeu **avant** de rendre le build.

## 9. Ordre de vérification à faire avant d'importer chaque modèle

1. Licence lue sur la page.
2. Format disponible et taille du fichier.
3. Triangles et textures (au plus 2K pour un objet secondaire).
4. Aperçu dans la visionneuse (maillage, matériaux, rig).
5. Échelle, pivot et collision dans Unreal.
6. Essai dans le casque à 90 fps.
