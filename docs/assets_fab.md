# Packs Fab proposés pour la version VR

Liste établie le 14 décembre 2026 à partir de recherches sur fab.com. **Je n'ai pas vérifié les prix, les licences, ni la compatibilité avec UE 5.8 pour chaque fiche** : les résultats de recherche ne les donnaient pas toujours. Avant tout achat ou téléchargement, ouvrir la fiche et contrôler : version d'Unreal prise en charge, licence, nombre de triangles, présence de LOD, matériaux (Substrate ou non), date de mise à jour.

Après chaque import, ajouter une ligne dans `docs/credits_assets.md` (nom, lien, auteur, licence).

Hors Fab : le **VR Template** d'Unreal (modèle de projet Blueprint, gratuit) fournit un pawn, des mains et la téléportation. Point de départ du lot V1.

## 1. Environnement (salle de contrôle et couloirs)

| Priorité | Pack | Pourquoi | Points à vérifier |
|---|---|---|---|
| Choix principal pour la salle | [SciFi Control Room](https://www.fab.com/listings/b69973d6-698a-4905-9e24-f53b67cd1c6e?lang=en) (Dexsoft Games) | 50+ meshes modulaires, Blueprints dynamiques (moniteurs qui changent d'écran, lumières qui clignotent), niveau d'exemple | La fiche cite « UEFN Source » : confirmer que les fichiers UE5 sont bien inclus |
| Complément | [SciFi Control Room 2](https://www.fab.com/listings/8beecd0c-0327-4a99-8cb5-7952633a99a3?lang=en) | 35 meshes de plus, même auteur, donc même style | Idem |
| Alternative plus grande | [Modular Sci-Fi Space Station](https://www.fab.com/listings/c9b8c34e-2c9f-4818-87b2-286c45f960b8) (1DSTUDIO) | 132 pièces modulaires, 90 props, centre de commandement inclus ; assez pour toute l'aile | Poids pour la VR (Nanite, Lumen) |
| Couloirs, style bunker | [Bunker Builder: Modular Bunker Building Kit](https://www.fab.com/listings/e41cae71-f7a9-4640-a2a4-b6aa40d65a00?lang=en) | Couloirs, salles de contrôle, tuyaux, ventilation, grille d'accrochage ; colle au thème « aile isolée » | Rendu lourd, à tester dans le casque |
| Couloirs, option VR | [Underground Bunker - Modular Vaults and Corridors](https://www.fab.com/listings/3c081f10-d9d9-4fe5-b952-ff1b36d41bb9) | Murs, sols, plafonds, portes blindées, vapeur ; la fiche cite la VR | Peu d'avis (note 3/5 sur 2 avis) : regarder les images avant |
| Option moderne | [Sci-fi Lab Collection](https://www.fab.com/listings/cbcefc81-e618-486d-b07c-631ab8a4915a?lang=en) | Annoncée pour UE 5.8 | Nanite et Lumen, lourd en VR |
| Salle des serveurs (B6) | [Sci-Fi Server Room Environment](https://www.fab.com/listings/915c681f-657f-4e2b-b1d4-67d9d010b543?lang=en) | La zone B6 est celle du serveur sacrifiable | Style compatible avec la salle |

**Recommandation** : Control Room 1 + 2 pour le poste, Bunker Builder pour les couloirs et les salles B1 à B5, Server Room pour B6. Éviter de mélanger plus de deux ou trois styles.

## 2. Terminaux, moniteurs, props de poste

| Pack | Usage |
|---|---|
| [Retro Computer Terminal](https://www.fab.com/listings/61448b2f-edfb-4dcb-a58c-3f813845fe7d) | Terminal de commandes (environ 9 370 triangles, matériau d'écran séparé, textures 2K) |
| [Sci-Fi Computer Terminal - Retro Industrial Console](https://www.fab.com/listings/8ac64138-98c5-43ea-9029-9bcdc03e2f37) | Console centrale avec écran CRT lumineux |
| [Realistic Old Monitor](https://www.fab.com/listings/20309317-ef85-4235-b7d5-a6a7ce0c4f48?lang=en) | Moniteurs de caméras du mur (×6) |
| [Retro Office Props](https://www.fab.com/listings/3f8a05b7-1206-472c-8fd0-bf2f555f8c8f?lang=en) (54 meshes, UE 5.6+) | Décor de bureau : gobelets, papiers, tours d'ordinateur |
| [Industrial VOL.4 - Control Consoles](https://www.fab.com/listings/868ed8d2-25f4-4acf-98f9-345eaa8d4e3d?lang=en) | Pupitres si les packs de salle n'en ont pas assez |

## 3. Leviers, disjoncteur, boutons

| Pack | Usage |
|---|---|
| [Buttons&Levers props (10 pcs, animated)](https://www.fab.com/listings/723bf505-292f-420a-a96d-fe090710ff4c?lang=en) | **Les 7 leviers de porte** : animés, maillages squelettiques et statiques pour la physique |
| [Industrial Lights and Switches Blueprints Set 2.0](https://www.fab.com/listings/f9231af6-d73a-462c-88b1-e907989f2a22) | 30+ Blueprints fonctionnels avec sons et particules ; à lire comme modèle de logique, à ne pas brancher tel quel (les règles restent dans le GM) |
| [Stylized Electrical Kit](https://www.fab.com/listings/0f7626ba-445c-4b78-a3e0-c9706bf64bae?lang=en) | Armoires électriques, disjoncteur d'énergie (style cartoon : vérifier la cohérence avec le reste) |
| [Industrial Control Panels](https://www.fab.com/listings/77f57089-71c6-44e9-8d74-7643ac53f256) | Panneaux réalistes ; vérifier le format UE |
| [Industrial Power Switch v5](https://www.fab.com/listings/babb8883-13c3-4aa1-b3ac-5aa1b23adea8) | Gros interrupteur pour le disjoncteur ; vérifier le format UE |

## 4. Radio

| Pack | Usage |
|---|---|
| [Tactical Military Walkie Talkie Radio Transceiver Prop](https://www.fab.com/listings/276776d7-d12f-43a5-8ea5-39dc83859216?lang=en) | Combiné saisissable : bas poly, PBR, bouton d'émission |
| [Survival Props Package - Walkie Talkie](https://www.fab.com/listings/ae93b886-4235-467a-af24-26c6a6087934) | Alternative, échelle réelle en centimètres, fichiers de projet Unreal |
| [Handheld Radio](https://www.fab.com/listings/869ffab0-7bf0-4b37-ad98-8af6d5eeb072) | Alternative prête pour le jeu, textures 2K |

## 5. Interaction VR (Blueprint)

Aucun de ces packs n'est indispensable : le VR Template suffit pour une première version.

| Pack | Intérêt |
|---|---|
| [VR Hands Procedural Grab Pro](https://www.fab.com/listings/0d7009c6-ad1b-41d0-96d0-56ae95e59653) | Saisie procédurale par Blueprint, OpenXR, compatible Quest 2 et 3 ; les mains humaines sont fournies à part (la fiche explique comment les obtenir gratuitement) |
| [Advanced VR Template](https://www.fab.com/listings/8b169f72-5b1c-4bc8-a105-85873e38eb6c) | Template complet, à comparer au modèle d'Epic |
| [Advanced Framework Pro (VR, Desktop, Mobile)](https://www.fab.com/listings/227f7c1a-1dac-41b1-93f2-2b1ebc40858c?lang=en) | Saisie, interface et flux de niveaux ; utile si tu veux **garder le mode écran plat et la VR dans le même projet** |
| [Unified VR Non-VR Controls](https://www.fab.com/listings/cf79287c-f438-4c36-a144-dd63030af4bb) | Même idée : contrôles communs casque et écran |
| [VRM Physics Hands](https://www.fab.com/listings/c6fd1cdf-c72d-46f2-b16c-7e985fc35217?lang=en) | Cinq méthodes de mains physiques en Blueprint (ici « VRM » est le nom du pack) |

Ne pas acheter plusieurs frameworks : un seul, sinon les conflits de Blueprints ralentissent tout.

## 6. Survivants et animations

| Pack | Usage | À vérifier |
|---|---|---|
| [Modular Meta Survivor](https://www.fab.com/listings/87993aa2-c70d-48e9-9af4-73325a799ec5) | Survivant compatible MetaHuman avec Animation Blueprint basé sur Lyra, squelette Epic | Fiche ancienne (environ 780 jours) |
| [MYROS | Sci-Fi Civilian Character](https://www.fab.com/listings/2699778b-6e99-47a1-9c0a-736f85c31006?lang=en) | Civil sci-fi, 18 variantes, marche, course, repos, Control Rig, UE 5.4+ | Style (stylisé ou réaliste) |
| [Citizen NPC](https://www.fab.com/listings/5b861c74-800c-46f7-bb5e-5bb3d29eb1c0) | Variantes dont un scientifique, rig MetaHuman | Mise à jour d'août 2024 |
| [MetaHuman Cinema Pack : Motion Performance Library](https://www.fab.com/listings/b60e43c1-e2c2-4777-a673-61f9af1ba03c?lang=en) | 562 animations, annoncée UE 5.7 et 5.8 | Seulement le corps ; trop riche pour le besoin, seulement si tu veux des animations de peur et de dialogue |
| [Meta Sci-Fi Outfits - Male & Female](https://www.fab.com/listings/5b2e4be3-57dc-4f65-ae28-871ce4cdfc6d) | Tenues pour les groupes | Compatibilité MetaHuman |

Les MetaHumans sont lourds en VR. Pour 5 survivants à l'écran, tester les LOD et limiter à deux ou trois instances proches.

## 7. Infection (visuel de zone)

| Pack | Usage |
|---|---|
| [Biomass Kit](https://www.fab.com/listings/941a3e33-49c7-44e8-b125-42c356c72307) | 50 meshes de biomasse (racines, tentacules, champignons) pour l'infection niveaux 1 à 3, étiquettes « infection » et « biohazard » |
| [Slime VFX](https://www.fab.com/listings/a9ce97c7-6e47-4e45-ba51-47031d6b126a) | 5 effets de bave et un décalque, pour les murs |
| [Mix Slime Material Pack](https://www.fab.com/listings/f9a700f0-a1fd-4353-9b1a-4fb384ef9d62?lang=en) | 6 matériaux de bave |
| [Alien biomass](https://www.fab.com/listings/b21d18c0-ddd9-4a1b-9d88-7e7b5130e876?lang=en) | Variante plus grosse pour le niveau 3 |
| [Survival Horror Pack - 150 Unique Materials](https://www.fab.com/listings/cb128d75-eb16-4eb1-92e7-f0f96c9166b3?lang=en) | Textures d'usure et de dégradation |

Logique : le niveau d'infection 0 à 3 de la zone lit l'opacité d'un matériau (paramètre scalaire) et affiche progressivement plus de biomasse. Ne pas mettre de biomasse dans le poste de contrôle avant le niveau 3.

## 8. Hologramme et effets d'écran

| Pack | Usage |
|---|---|
| [Hologram Material](https://www.fab.com/listings/033878a6-c993-4821-8733-cbe2b8118180?lang=en) | Matériau maître pour la **table holographique** |
| [HOLOGRAM VFX With Niagara](https://www.fab.com/listings/3e358551-89d4-40de-8fec-99d4b66b6c1e) | 32+ exemples, 27+ matériaux ; particules de la table |
| [Sci-Fi All In One - Scifi Materials & VFX](https://www.fab.com/listings/7f5f3be8-2224-470f-8ed7-7c6170d4b8fb?lang=en) | Matériaux et effets sci-fi, étincelles, parasites |
| [CRT Effects for Widgets](https://www.fab.com/listings/c0da95df-6670-4d0b-b894-a0166976cb68?lang=en) | Matériaux UMG de style CRT pour les écrans de la salle ; recoupe `M_UI_Overlay` déjà spécifié |
| [Retro Post Process Toolkit](https://www.fab.com/listings/f6825e2e-ef62-432b-a459-623059347084?lang=en) | **À ne pas appliquer à la caméra en VR** (inconfort). Utile pour récupérer les formules de scanlines et de bruit dans des matériaux d'écran |

Il n'y a pas de table holographique prête pour UE5 : je n'ai trouvé qu'un modèle ([Sci fi Hologram Table](https://www.fab.com/listings/566f3df4-1996-4f56-ac87-457b7f7fdae8?lang=en)) au format glTF/Blender, sans Niagara. Le plus simple : un mesh de table fait dans Unreal avec les formes de base, plus le matériau d'hologramme ci-dessus.

## 9. Achat conseillé, par ordre

1. **Gratuit d'abord** : VR Template d'Unreal, matériaux gratuits de Fab (filtrer « Free »), packs gratuits mensuels.
2. **Lot V1** : rien à acheter (cubes et VR Template).
3. **Lot V2** : Buttons&Levers, un combiné radio.
4. **Lot V3** : Control Room 1 (et 2 si le niveau n'est pas assez grand), Bunker Builder, Retro Computer Terminal, Realistic Old Monitor, matériau d'hologramme.
5. **Lot V4** : Biomass Kit, Slime VFX, un pack de personnages et un pack d'animations.

Ordre de grandeur : à la date de cette liste, je n'ai pas les prix. Compter les ouvrir un par un et garder le total dans `docs/credits_assets.md`.

## 10. Contrôles avant d'importer

- Version d'Unreal : ouvrir la fiche, section « Compatibilité » : 5.8 ou une version dont l'asset migre bien.
- Licence : vérifier l'usage dans un projet scolaire et la redistribution dans un build.
- Ajouter une seule fois, dans un projet de test, puis **migrer** seulement ce qui sert (ne pas importer le niveau d'exemple dans le projet principal).
- Triangles : refuser un asset qui dépasse le budget sans LOD (voir `docs/audit_vr_ui_assets.md` §6.4).
- Nanite et Lumen : le profil de rendu VR (audit §2) n'utilise pas Lumen ni le ray tracing ; contrôler que les matériaux restent corrects sans.
- Matériaux : si le projet reste en Substrate, vérifier que les packs ne cassent pas. Sinon, rester sur le rendu classique.
