# LOCKDOWN.EXE · Sélection des assets pour Claude Code

Ouvrir Claude Code dans `C:\Users\6336749\Desktop\lockdown-exe`. Sur cette machine, les trois bibliothèques sont déjà accessibles sur le Bureau. Utiliser les chemins ci-dessous pour retrouver une source ou compléter un objet précis.

| Dossier du Bureau | Contenu inspecté | Rôle |
|---|---|---|
| `lockdownAssetsRefonte` | 36 fichiers. Modèles GLB, kits modulaires, sons Kenney, grésillements et sirène. | Sources des objets du poste et variantes. |
| `lockdownAssets` | 26 fichiers. Sons, ambiances, textures d’usure, police, pictogrammes et archives Unity. | Ressources de finition pour les retours du jeu. |
| `lockdownAssetsFinal` | Les 14 entrées sont référencées dans `Inventaire.csv`. | Couloir, baie serveur, sortie B4, extérieur et effets facultatifs. |

## Choix par scène

| Scène | Choix pour le rendu | À essayer seulement si le test révèle un manque |
|---|---|---|
| 1 · Menu | Cadrer la salle existante ou l’entrée avec les assets de `lockdownAssetsFinal/00_Exterior`. Pour la ventilation, écouter `/Game/LOCKDOWN/Audio/Ambience/SW_Amb_BasementHum`. | `649067__oppothusiastguy2__computer-running.wav` pour un ronflement localisé au bureau. |
| 2 · Briefing | `crt_monitor.glb` a déjà un mesh sous `/Game/LOCKDOWN/Environment/Props/Crt`. Utiliser `WBP_Intro` et Share Tech Mono sous `/Game/LOCKDOWN/Fonts`. | Une variation sonore courte de `kenney_digital-audio.zip` pour confirmer Entrée. |
| 3 · Salle B1 | Géométrie Megakit, bureau Office, tableau Switchboard, talkie Walkie et CRT sont présents sous `/Game/LOCKDOWN/Environment`. Placer un module Hospital Corridor près de B4 pour relier les deux décors. | La salle low-poly et le bunker de Refonte peuvent servir de références de disposition. Le kit Sci-Fi Essentials est une réserve de pièces si un raccord manque. |
| 4 · Levier | `BP_DoorLever`, mesh `/Game/LOCKDOWN/VR/Meshes/cc0_-_lever`, matériaux des lampes et sons `SW_Lever_Pull` et `SW_Lever_Denied`. Placer le nom des deux zones sur chaque commande. | Les impacts métalliques Kenney peuvent renforcer le verrou distant s’il se confond avec le clic local. |
| 5 · B4 et radio | `BP_RadioHandset` avec le talkie actuel, `SW_Radio_Static` pour l’appel, `SW_Door_Open` pour B4. Placer le chariot du dossier Final au bord de la sortie. | Comparer à l’oreille `340034__iesp__automatic-sliding-door-opening-and-closing.wav` et `elevator_door.wav` si le mouvement manque de poids. Séparer l’ouverture de la fermeture avant de synchroniser. |
| 6 · Infection | Réutiliser `MPC_Corruption`, les textures sous `/Game/LOCKDOWN/Textures/Wear` et l’alarme existante. Les archives `Fingerprints002_1K-JPG.zip` et `SurfaceImperfections015_1K-JPG.zip` offrent des variantes de surface. | Écouter un des `static1.wav` à `static14.wav` pour la perte de contact. Tester la lisibilité à 4 m et le mode ReduceEffects. |
| 7 · Aube | À gauche, `lockdownAssetsFinal/06_Servers/server_rack.glb`. À droite, réutiliser les meshes de `Props/Switchboard` pour habiller le choix B6. Conserver son action finale distincte du disjoncteur général. | Tester `MachinePowerOff.ogg` sur la coupure si le son de mise hors tension déjà intégré manque de présence. |

## Tri avant le rendu

- Les 26 et 36 fichiers sont des sources. Certaines ont déjà donné plusieurs assets Unreal. Commencer dans le navigateur de contenu par les acteurs et les Sound Waves existants.
- Les GLB de salle low-poly et de radio dual-band ont chacun une copie « (1) » identique octet pour octet. Les deux fichiers de sirène des dossiers différents ont aussi la même empreinte SHA-256. Garder une seule référence par paire pour l’import.
- Les banques audio offrent beaucoup de variantes. Le ZIP Terminal UI contient 162 WAV et Essential Ambience en contient 96. Les archives Unity peuvent rester dans la bibliothèque de sources. Les pistes musicales longues et les packs d’interface spatiale restent facultatifs pour ce jeu centré sur les voix, les relais et les écrans physiques.
- Pour les crédits, utiliser [credits_assets.md](credits_assets.md) et les notices locales. Le registre comporte des lignes historiques « non téléchargé » et des lignes ultérieures d’import. Le levier intitulé « CC0 - Lever » y est identifié comme une œuvre de plaggy sous CC BY 4.0. La provenance de `90s_stylized_office.glb`, déjà utilisé au bureau, reste à documenter avant diffusion. Prévoir un bureau en primitives si elle reste introuvable.
- La sélection repose sur les fichiers, archives, métadonnées et correspondances avec le projet. Les variantes proposées doivent encore être écoutées ou observées dans le build.

## Prompt à copier dans Claude Code

> Reprends LOCKDOWN.EXE depuis la racine du dépôt sur la branche dev. Lis AGENTS.md, docs/guide_rendu_20_decembre.md, docs/specs/09_parcours.md, docs/passation_assets_claude.md et docs/credits_assets.md. Ouvre lockdown_storyboard.html pour le cadrage et l’ambiance. Inspecte git status avant de toucher aux changements en cours.
>
> Les sources sont dans C:\Users\6336749\Desktop\lockdownAssetsRefonte, C:\Users\6336749\Desktop\lockdownAssets et C:\Users\6336749\Desktop\lockdownAssetsFinal. Le dernier dossier contient Inventaire.csv. Commence par les objets déjà présents dans LockdownExe/Content. Suis le guide jour par jour depuis la première étape dont la validation manque. Respecte AGENTS.md pour le travail sur les .uasset. Pour une intervention réservée à l’éditeur, indique l’asset, les nœuds Blueprint, les valeurs et le test à réaliser.
>
> Priorité au parcours complet en mode B et au mode A de repli. Vérifie B4 à 45 s, l’aube à 120 s au plus tard et la fenêtre de choix de 30 s. Avec trois relais et au moins un survivant, l’expiration donne Serveur sauvé. Préserve les modifications en cours, garde les scripts Python et le changement local du .uproject hors des commits. Note les résultats réellement observés dans docs/journal.md.
