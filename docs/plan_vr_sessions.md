# Plan VR : une session par étape

Base : `docs/audit_vr_ui_assets.md`, `docs/specs/06_vr_deplacement.md`, `docs/journal.md`.
Principe : une étape = une session neuve = un commit. Chaque session lit seulement les fichiers listés dans « Lire », met à jour `docs/journal.md` à la fin (5 lignes) et s'arrête. Le mode A (écran plat) doit rester jouable à chaque étape.
Règle de propriété (deux sessions ne touchent jamais le même .uasset) : logique (GM, GS, DT_Balance, S_Balance, tests) d'un côté ; WBP, Content/UI, Content/LOCKDOWN, matériaux, sons de l'autre. Les étapes ci-dessous s'enchaînent, aucune en parallèle.

## Décision du 2026-12-15 : 3D à la première personne, sans casque VR
Aucun casque VR n'est disponible. Le mode B devient une salle 3D jouée à l'écran (clavier/souris ou manette) avec `BP_FPPawn` à la place de `BP_VRPawn` ; les widgets restent sur des `WidgetComponent` utilisables avec la souris (viser puis cliquer) ; les leviers se tirent à l'interaction. Tout « VR » ci-dessous se lit « 3D première personne » ; le Template VR n'est plus nécessaire ; confort VR, 90 fps en casque et recette en casque sont hors périmètre. S1 (OpenXR, rendu Forward) et S2 (logique GM/GS) restent valables. La valeur « VR » de `E_ControlMode` est à renommer `FirstPerson` en S4.

## Décisions à prendre avant (par toi, pas de session)
1. Déplacement : téléportation (spec 06) ou poste fixe en cabine (audit). Recommandation : cabine assise + leviers à portée, téléportation seulement si le temps reste. À écrire dans la spec 06 avant S4.
2. Casque disponible, date de remise, accord de l'enseignant pour la scène 3D.
3. Voix des appels : texte seul (recommandé), synthèse ou acteur.

## Étapes

| # | Session | Contenu | À télécharger | Lire |
|---|---|---|---|---|
| S0 | Protection et cadrage | Commit ciblé de `Content/LOCKDOWN/` et des docs (sans `.uproject`), Git LFS si audio ou textures lourds, recréer `docs/GDD.md` (périmètre VR), `AGENTS.md`, `docs/credits_assets.md` | rien | AGENTS.md, audit §1 |
| S1 | Socle VR et rendu | Plugins OpenXR/OpenXRInput, profil de rendu VR (Forward, MSAA, sans Ray Tracing/Lumen/VSM), carte `L_VR_Test` vide à 90 fps | Template VR d'Unreal (projet à part, mains, grab) ; test d'import du levier (196 triangles) | audit §2, spec 06 §2 |
| S2 | Logique VR (GM/GS) | `PlayerZoneId`, `PlayerAtConsole`, `RemoteDoorCostFactor`, `RequestDoorToggle(DoorId, Source)`, dispatchers manquants, tests Python | rien | spec 06 §3-5 et §8, 02_boucle |
| S3 | ~~Éclatement de WBP_Main~~ **supprimé le 2026-12-15** | Inspection faite : WBP_Main contient ~120 widgets et toute la logique d'interface (rafraîchissement, boutons, courriels, radio, terminal, animations, sons, corruption) dans un seul graphe ; l'éclater en huit widgets par l'outillage Python existant réécrirait toute l'interface avec un risque élevé de régression du mode A. Remplacé : en S4, `WBP_Main` entier est posé sur un seul grand `WidgetComponent` (écran mural du poste), manipulé à la souris par visée. Éclatement repris plus tard seulement si le temps reste. | rien | journal lots 3-6 |
| S4 | Pawn et salle blanche | `PC_Lockdown` choisit mode A ou B, `BP_VRPawn`, six `BP_VRZoneVolume`, sept widgets sur `WidgetComponent` dans une salle de cubes, une nuit jouable en VR | rien (Template VR déjà reçu) | spec 06 §6 et §11 |
| S5 | Contrôles physiques | `BP_VRDoorLever` ×7, `BP_VRBreaker`, `BP_VRRadioHandset`, haptique (`HF_Click`, `HF_Alarm`, `HF_Radio`, `HF_Denied`), sons spatialisés | levier ON/OFF, tableau électrique (disjoncteur), radio portable | spec 06 §10 |
| S6 | Environnement | Salle de contrôle, aile, table holographique, moniteurs, éclairage cuit, budget triangles | salle de contrôle low poly, bunker modulaire, vieil ordinateur, moniteur CRT | audit §6.4 |
| S7 | Corruption et ambiance 3D | Matériaux d'écran, lumières et fumée liés à `OnCorruptionChanged`, Niagara (étincelles, parasites), `ReduceEffects` | rien (Niagara et matériaux créés dans le projet) | 05_corruption, 04_juice |
| S8 | Menu, réglages, fin | Menu principal, réglages (volume, taille du texte, effets, confort), bilan de fin avec épilogue, correspondance bouton menu/Échap | éventuellement icônes | audit §5.3 |
| S9 | Survivants | Silhouettes lumineuses (recommandé) ou modèle riggé, posture selon le moral | survivant zombie-apocalypse seulement si personnage choisi | spec 06 §7 |
| S10 | Contenu | Plus d'appels et d'événements, objectif secondaire, nuit plus riche | rien (CSV) | 03_radio, DT_Events |
| S11 | Recette et build | Les 11 essais de la spec 06 §12, correctifs, build Shipping, vidéo de démonstration | rien | recette_ui, spec 06 §12 |

## Reste du mode A (à glisser dans S3)
Blocage 4.1 (rythme), focus clavier (`T_Focus_Ring`), contraste du hint terminal, bandeau menaces/ordres, écoute des sons, mesure des flashs.

## Économie de tokens
- Brief court par session : objectif, fichiers à lire, critère de sortie, interdits (pas de `git add .`, pas de `.uproject`).
- Aucune session ne relit l'audit en entier : seulement les sections citées.
- Les essais passent par les scripts Python hors dépôt, sortie filtrée.
- Chaque session finit par une ligne dans le journal ; la suivante démarre de là.

## Si le retard s'installe
Couper dans cet ordre : S9, S10, S8 (garder réglages minimaux), jamais S1 à S5 ni S11.
