# Journal de développement — LOCKDOWN.EXE

Reprise par Claude Code le 14 décembre 2026 (branche `dev`, base `0e69185`). Les scripts de test restent hors Git, dans `C:\Users\6336749\AppData\Local\Temp\lockdown_author_58`.

## 2026-12-14 — Étape 4.1 : mesures d'équilibrage (aucune modification de jeu)

**Outillage.** `UnrealEditor-Cmd.exe` avec `-ExecutePythonScript`, `-nullrhi -nosound`, dilatation du temps ×6 à ×18, journal filtré sur `LK |: Error:|Accessed None|Fatal error|Ensure condition failed`. Script de mesure ajouté hors Git : `lockdown_author_58\balance_probe.py` (lit `Energy`, `Remaining`, `GroupReadout`, `SecondReadout`, `NightOutcome`, appuie sur `FreeStart`, `TransmitMove`, `TransmitSecond`, `DoorB2B3`, `ReplayNight`).

**Référence.** `story_test.py` : `LK PASS` (quatre scénarios de la passation reproduits). Les deux `LogAutomationTest: Error: Condition failed` précèdent le chargement de la carte, comme noté dans la passation (sans effet observé).

**Mesures (ligne Night1 actuelle, SpreadProbability = 1, donc déterministe).**

| Scénario | Résultat | Énergie finale |
|---|---|---|
| Aucun ordre | G1 perdu à 6 s, G2 perdu à 8 s, défaite à 8 s | 100 |
| Ordres G1 + G2 à t = 0, sans verrou | Les deux groupes évacués à 2 s, **5/5**, aube à 180 s | 94 |
| Verrou B2–B3, puis G1 + G2 à t = 0 | G2 refusé au 1er essai, évacué à 4 s, **5/5** | 81 |
| Verrou, G1 à 0 s, G2 à 4 s | **5/5** à 6 s | 84 |

**Constats.**
1. Toute la tension tient dans les ~8 premières secondes. Deux clics (G1 et G2) donnent 5 survivants sur 5, sans verrou ni énergie utile. Les 172 s restantes n'ont aucun enjeu.
2. Sauver les cinq est donc plus facile que prévu par le plan (« sauver tout le monde impossible, presque tout possible »).
3. L'infection, déterministe à probabilité 1, atteint le niveau 3 de B3 en ~6 s : la partie se joue sans marge d'erreur puis ne se joue plus.
4. Les douze appels radio (0 à 165 s) n'ont d'effet que sur le compteur de relais et l'épilogue ; ils n'influencent ni la survie ni la pression.

**Non mesuré (à faire).** Coût cumulé des caméras (6 × 1 u/s épuise 100 u en ~17 s), panne d'énergie, comparaison 2 / 3 / plus de 3 relais.

## 2026-12-14 — Étape 4.1 : refonte du rythme (dérogation .uasset accordée par le propriétaire)

**Changement.** B4 reste fermée jusqu'à l'arrivée de la relève : nouveau champ `ExitOpenSeconds` (S_Balance, DT_Balance, variable GM) = 70 s. `RequestMove` (GM_Lockdown) refuse tout ordre avant ce délai, sans coût, avec le message « B4 reste fermée… ». `SpreadProbability` passe de 1 à 0,1 (infection aléatoire et lente). Textes modifiés : consigne de `StartRescue` et épilogue « Silence radio ».
**Fichiers.** `data/DT_Balance.csv`, `Content/Data/S_Balance.uasset`, `Content/Data/DT_Balance.uasset`, `Content/Blueprints/GM_Lockdown.uasset`. Scripts (hors Git) : `exit_gate.py` (variables EXIT, SPREAD), `exit_texts.py`, `balance_probe.py`.
**Mesures** (politique naïve : ordres répétés + verrou B2–B3 reposé tant que l'énergie ≥ 40, 10 parties) :
| Relève | 5/5 | 3/5 | 2/5 | Défaite |
|---|---|---|---|---|
| 60 s | 60 % | 0 | 20 % | 20 % |
| 70 s (retenu) | 20 % | 10 % | 50 % | 20 % |
| 75 s | 0 | 20 % | 50 % | 30 % (6 parties) |
Sans verrou (ordres répétés), défaite 6/6 à 75 s. Énergie finale 12–30 : l'énergie devient la contrainte de toute la nuit. Un joueur qui ferme plusieurs portes et gère le moral doit faire mieux que cette politique.
**Tests réécrits (hors Git).** `lockdown_author_58\story_test.py` (P=0 puis P=1 en variable d'environnement, la table est modifiée en mémoire seulement). Résultats : ordre à 3 s refusé sans coût ; ordres à 72 s → 5/5, évacuation sans choix (84 u en départ guidé) ; trois relais → choix de fin, un second choix sans effet (réseau repris, évacuation) ; infection à 1 sans ordre → « Silence radio » avant 70 s. `LK PASS` sur les deux sessions. L'ancien test est conservé sous `story_test_old.py`.
**Ancien point (résolu pour story_test).** `story_test.py` et `rescue_test.py` supposent des ordres à t=0 et échouent désormais (anciens attendus). À réécrire avec ordres après 70 s. Fins à relais (≥ 3) non revérifiées après la refonte. Caméras et panne d'énergie non mesurées.
**Bug connu du test.** `ReplayNight` est ignoré tant que la nuit n'est pas finie.

**Caméras et panne d'énergie (mesurés).** Six caméras allumées à t=0 : 6 u/s, énergie 100 → 0 en 18 s, coupure automatique des caméras à 0 (`StopDevices`). Une caméra seule coûte 1 u/s, soit 70 u sur 70 s : les caméras entrent en concurrence directe avec les verrous (10 u) et les relais (12 u). À 0, plus de verrou possible et l'énergie ne revient que par l'option « Réserve » des appels (+8). Aucun correctif nécessaire : le compromis est voulu. Script : `lockdown_author_58\balance_probe.py` (modèle), sonde caméras dans le dossier temporaire de session.
**Répartition (message du propriétaire).** Cette session : GM, GS, DT_Balance, S_Balance, tests, journal. L'autre session : WBP_Main, Content/UI, Content/LOCKDOWN, polices, textures, matériaux, sons, L_TestScreen.

## 2026-12-14 — Corruption progressive (logique)

**Fait.** `GS_Lockdown` : `Corruption` (réel), `CorruptionLevel` (entier), dispatcher `OnCorruptionChanged` **sans paramètre** (l'interface relit les deux variables ; écart avec la spec, créer des paramètres par script n'est pas fiable), fonction `NotifyCorruptionChanged`. `GM_Lockdown` : `UpdateCorruption` (moyenne des six infections / 3, niveau selon `CorruptionStep1-3`, notification si le niveau change ou si la valeur varie de 0,05), appelée dans `StartRescue` après `InitMorale` et à chaque `AdvanceNight`. `DT_Balance`/`S_Balance` : `CorruptionStep1-3` = 0,15 / 0,40 / 0,70.
**Preuve.** Propagation à 1 : t=0 C=0,056 L0 ; 2 s 0,167 L1 ; 4 s 0,5 L2 ; 6 s 0,833 L3 ; 8 s 1,0 L3. `story_test` : LK PASS (P=0 et P=1). Premier essai : niveau 3 au départ (appel avant `InitMorale`), corrigé.
**Limite.** Au Replay, la remise à zéro est notifiée au départ si le saut dépasse 0,05, sinon au pas suivant.
**Reste côté interface (autre session).** Bind Event sur `OnCorruptionChanged`, `MPC_Corruption`, effets.

## 2026-12-14 — Interface : spec juice (lot 2)

**Fait.** `docs/specs/04_juice.md` écrite : identité visuelle validée, hiérarchie [1] plan à [7] énergie, bandeau temps/énergie/menaces/ordres, priorités d'alerte, variables et fonctions de WBP_Main, table dispatcher → réaction, huit animations UMG, sons par action (Pitch 0,9 à 1,1), ambiance en trois couches pilotée par `CorruptionLevel`, bruit radio, essais.
**Non exécuté.** Aucun essai Unreal à ce stade (spec seule). Les noms de widgets « nouveaux » sont à rapprocher de ceux de WBP_Main au lot 3. `LowEnergyRatio` est proposé pour DT_Balance : à demander à l'autre session (propriétaire de DT_Balance), valeur provisoire côté interface en attendant.
**Reste.** Lots 3 (habillage de WBP_Main), 4 (M_UI_Overlay, MPC_Corruption), 5 (animations), 6 (sons), 7 (recette).

## 2026-12-14 — Interface : habillage de WBP_Main (lot 3)

**Fait** (dérogation .uasset, UnrealEditor-Cmd + Python, aucun nom de widget changé, aucune visibilité ni liaison modifiée). Polices F_ShareTechMono (titres 18, corps 16), couleurs de la palette en hex sRGB (titres phosphore, données texte, zones et portes cyan, résultat de nuit ambre), boutons Aurora gris + Tint vert (marge 36 ; 16 pour courriels et réponses radio, 30 pour les réponses), panneaux en `T_Panel_Card` (la `T_Panel_Main` écrasait son bandeau décoratif sur le titre), cases à cocher et jauge teintées phosphore, champ du terminal assombri, sons de survol/clic sur les boutons, texte à retour automatique. Nouvelle racine `RootCanvas` (fond plein écran `Img_Background`, Not Hit-Testable) contenant `ConsoleLayout`, marges 24/18 px. Enregistrement des deux nouveaux widgets par la même technique que `rescue_ui.py`.
**Essais exécutés.** Captures de la fenêtre du jeu (`-game`, fenêtre réelle) à 1280×720 (briefing et en partie, appel radio) et 1920×1080 (briefing et en partie) : aucun chevauchement ni texte coupé, textes longs du briefing et des réponses radio à la ligne. `story_test.py` : `LK PASS`, sans erreur filtrée après le style. Sauvegarde avant modification : `%TEMP%\lockdown_ui\WBP_Main.before_lot3.uasset`.
**Constats / à faire.**
1. Avant « Commencer », les panneaux sont désactivés par la logique : boutons et textes très atténués (les captions des boutons désactivés sont presque illisibles). À améliorer au lot recette (contraste).
2. Pas de focus clavier visible : le style de bouton n'a pas de brosse de focus ; `T_Focus_Ring` à brancher (lot 3 bis ou recette). Tab, Entrée et Échap non réessayés ici.
3. Texte d'aide du champ terminal faible en contraste (style du hint non modifiable par le Python utilisé).
4. Bandeau haut serré (« NUIT 1 Aube dans… ») : ordre et libellés conservés, le bandeau « menaces / ordres » de la spec 04 reste à ajouter.
5. La corruption (lot 4) et les animations (lot 5) ne sont pas commencées.
Scripts hors dépôt : `%TEMP%\lockdown_ui\style_main.py`, `style2.py`, `style3.py`, `register_fix.py`, `shot.ps1` (capture de fenêtre à une taille donnée, clics optionnels).

## 2026-12-14 — Interface : corruption visuelle (lot 4)

**Fait.** Importés (sans sRGB, compression Masks) `T_Wear_Imperfections` (displacement de SurfaceImperfections015, la carte de rugosité était plate) et `T_Wear_Fingerprints` sous `Content/LOCKDOWN/Textures/Wear`. `MPC_Corruption` (`Corruption`, `Level`, `ReduceEffects`) et `M_UI_Overlay` (domaine User Interface, Translucent) sous `Content/LOCKDOWN/UI/Materials` : usure fixe d'environ 10 % d'opacité maximale, lignes de balayage dès le niveau 2, parasites en escalier (décalage de texture toutes les 0,125 s, 0,06 × niveau), tous atténués par `ReduceEffects`. Deux instances `MI_UI_Overlay_Wear` et `MI_UI_Overlay_Fx` (paramètre `Layer`). Dans `WBP_Main` : `Img_OverlayWear` et `Img_OverlayFx` (plein écran, Not Hit-Testable, Z 10 et 11), variable `ReduceEffects`, fonction `ApplyCorruptionVisuals` (relit `Corruption` et `CorruptionLevel` dans le GS puis écrit les trois paramètres du MPC), événement `DisplayCorruption` lié à `OnCorruptionChanged` à Construct (appel initial après le Bind) et délié à Destruct. Aucun Event Tick.
**Essais exécutés.** `corr_ui_test.py` (hors dépôt, spread = 1 en mémoire) : le MPC suit le GS aux niveaux 0, 1, 2, 3 (0,056 / 0,167 / 0,5 / 0,833). `story_test.py` : `LK PASS` après overlays et liaison. Captures : niveau 0 (usure seule, texte et boutons lisibles) et niveau 3 dans PIE (lignes de balayage et parasites, boutons lisibles et cliquables).
**À faire.** Le bouton « réduire les effets » (la variable existe, aucun bouton ni commande) ; fausses alertes, figement et texte brouillé du niveau 3 (lot 5) ; contrôle des flashs (le parasite change 8 fois par seconde mais reste à ≤ 18 % d'opacité, à mesurer en recette) ; coût GPU non mesuré (la capture d'écran n'est pas un profil).
**Note.** `L_Night1` n'a pas été enregistré (l'éditeur de test a été arrêté sans sauvegarde).

## 2026-12-14 — Interface : animations, réduire les effets, contraste (lot 5)

**Décision technique.** La création de `WidgetAnimation` par Python n'est pas possible en 5.8 : `add_possessable` renvoie un binding invalide pour un `WidgetAnimation`, et `MovieScene` et `AnimationBindings` sont protégés. Un contournement par `ctypes` (écrire les tableaux protégés) a planté dans `UMovieScene::AddPossessable`. Les animations sont donc réalisées par une fonction `FxStep` pilotée par un minuteur (Set Timer by Function Name, 0,04 s) **démarré à la demande par `StartFx` et arrêté dès qu'aucun effet n'est actif** (aucun Event Tick, rien ne tourne au repos). Écart par rapport à la spec 04 (qui prévoyait des animations UMG) ; à refaire à la main dans le Designer si le propriétaire le souhaite, les déclencheurs sont prêts.
**Effets** (variables de `WBP_Main` `FxTime`, `OpenT`, `DoorT`, `BlinkT`, `ShakeT`, `PulseEnergy`, `FxRunning`) : ouverture des sept fenêtres en cascade (opacité, échelle avec dépassement, 0,6 s) au Construct ; pulsation de la jauge d'énergie en boucle quand `Energy < LowEnergyRatio × InitialEnergy` (valeur lue dans `GM_Lockdown`, 0,25) et arrêt au retour ; pulsation de `DoorB2B3` après `SetDoorLocked` ; clignotement trois fois de `MapPanel` quand la somme des infections augmente ; tremblement de `SurvivorsPanel` quand le nombre de groupes perdus augmente. Les trois derniers et la pulsation sont ignorés si `ReduceEffects`.
**Réduire les effets.** Bouton `ReduceFxButton` (texte `ReduceFxLabel`, « Effets : complets » / « Effets : réduits ») dans `HeaderRow` ; il inverse `ReduceEffects`, relit le MPC (`ApplyCorruptionVisuals`) et arrête la pulsation. La commande terminal `effets` n'est pas faite (la fonction du terminal appartient à `GM_Lockdown`, autre session).
**Contraste des boutons désactivés.** Teinte du style désactivé éclaircie (0,75 / 0,80 / 0,78) pour rester lisible après l'atténuation que Slate applique aux widgets désactivés.
**Essais exécutés.** `fx_test.py` (hors dépôt) : l'ouverture se termine seule (OpenT 0, opacité 1, minuteur arrêté) ; pulsation à énergie basse (13 valeurs d'opacité distinctes entre 0,45 et 1) et arrêt à 100 avec opacité 1 et minuteur arrêté ; échelle de la porte de 1,0 à 1,25 puis retour ; `ReduceEffects` bloque pulsation et pulsation de porte, rebascule. `story_test.py` : `LK PASS` en P=0 (trois parcours) et P=1 (défaite), sans erreur filtrée.
**Non fait / limites.** Focus clavier : `ButtonStyle` n'a pas de brosse de focus, `T_Focus_Ring` non branché (à traiter avec un widget de focus ou au Designer). Pas de capture de l'animation elle-même (seulement des valeurs). Les accents dans les scripts Python lus par Unreal doivent être écrits en `\u00e9` (lecture ANSI).

## 2026-12-14 — Interface : sons (lot 6) et recette (lot 7)

**Sons.** `SW_Radio_Static` (bruit synthétique 0,6 s, généré par script, importé sous `Content/LOCKDOWN/Audio/UI`). Dans `WBP_Main` : `PlayClick` (SW_UI_Click, hauteur aléatoire 0,9 à 1,1) lié à tous les boutons (`ClickSound`) et cases (`CheckSound`) par Bind à Construct et Unbind à Destruct, son Slate de pression retiré pour éviter le doublon ; ambiance en trois couches (`Amb1` SW_Amb_Factory, `Amb2` SW_Amb_BasementHum, `Amb3` SW_Amb_Joth_Depths) créées à Construct, volumes ajustés en fondu de 1,5 s par `UpdateAmbience` à chaque `OnCorruptionChanged`, arrêtées par `StopAmbience` ; SW_Alarm à l'infection et à l'énergie basse (hors condition `ReduceEffects`), SW_Siren à la perte d'un groupe, `PlayRadioNoise` (volume 0,15 + 0,35 × Corruption) à l'arrivée et à la réponse d'un appel. Gardes `IsValid` sur les composants (sous `-nosound` ils n'existent pas).
**Essais.** `story_test` LK PASS, `fx_test` LK PASS, `corr_ui_test` LK PASS, sans erreur d'exécution ; aucune écoute humaine.
**Recette.** Voir `docs/recette_ui.md` (écart FxStep, essais exécutés, reste à faire). `effets` à demander à l'autre session, focus clavier non résolu.
**Note.** Pas de `SW_Amb_Joth_Control` ni de son de refus branchés.

## 2026-12-14 — Interface : « réduire les effets » branché sur le GameState

`ReduceFxButton` appelle désormais `GM_Lockdown.ToggleReduceEffects` ; `RefreshState` (sur `OnStateChanged`) recopie `GS_Lockdown.ReduceEffects` dans la variable locale, met à jour le libellé, relit le MPC et arrête la pulsation quand la valeur change. La commande terminal `effets` (autre session) agit donc aussi sur l'interface. `fx_test` : LK PASS ; `story_test` : LK PASS.

## Prochaines étapes
- Décision du propriétaire sur la refonte du rythme (voir PASSATION.md, section « Blocage 4.1 »).
- Ensuite : 4.2 lisibilité, préparation de la corruption (MPC_Corruption), juice, tests finaux et packaging.

## 2026-12-15 — S0 : protection et cadrage VR

**Commit.** Content/LOCKDOWN (30 Mo, plus gros fichier 10,7 Mo), docs d'assets, audit VR, plan, recette, specs 04 et 06, AGENTS.md et journal commités sur `dev` ; `.uproject` et `WBP_Main.uasset` volontairement laissés hors commit.
**Docs.** `docs/GDD.md` recréé (périmètre VR, décision ouverte sur le déplacement) ; `docs/credits_assets.md` créé avec 9 lignes Sketchfab « non téléchargé ».
**LFS.** Non nécessaire à ce stade (aucun fichier proche de 50 Mo) ; à revoir si des modèles 3D lourds arrivent.
**À décider.** Déplacement (cabine assise ou téléportation), casque disponible, sort du `.uproject` et de `WBP_Main`.
**AGENTS.md.** Plus de mention « aucune scène 3D jouable » ; règle VR présente.

## 2026-12-15 — S1 : socle VR et rendu
**Config.** Plugin `OpenXR` ajouté au `.uproject` (OpenXRInput est un module de ce plugin) ; `.uproject` laissé hors commit (GUID du moteur). `DefaultEngine.ini` : Forward Shading, MSAA (`r.AntiAliasingMethod=3`), stéréo instancié, Virtual Shadow Maps, Ray Tracing, GI et réflexions Lumen coupés, éclairage statique autorisé, flou de mouvement coupé. Sauvegardes : `%TEMP%\lockdown_s1`. Redémarrage de l'éditeur requis ; Substrate laissé tel quel.
**Mode A.** `story_test.py` : LK PASS avant et après (`-nullrhi`, donc sans rendu). Captures de la fenêtre `-game` de WBP_Main (1280×720) avant/après : identiques à l'œil. Les erreurs « OpenXR-Loader » du journal viennent de l'absence de runtime OpenXR sur le PC.
**Carte.** `Content/Maps/L_VR_Test` (sol, lumière directionnelle statique, PlayerStart, GameMode GM_Lockdown) ; L_Night1 et L_MainMenu intacts. Éclairage non construit (« lighting needs to be rebuilt »).
**Levier.** Importé (Interchange) sous `Content/LOCKDOWN/VR/Meshes/cc0_-_lever` : 256 triangles (le plan en annonçait 196), 273 sommets, 1 LOD, 1 matériau (`Material_26`, instance) + 3 textures. Échelle en cm correcte (≈ 11,5 × 11,7 × 30 cm). Pivot NON à la base : l'origine est au milieu de l'objet (z de −12 à +18 cm), à recaler dans l'éditeur ou par un composant décalé en S4. Non vérifié visuellement dans la scène.
**Mesure (sans casque).** `stat unit` sur L_VR_Test, fenêtre 1280×720 : Frame 1,44 ms, GPU 0,92 ms, 58 draws, 6 225 prims. Les 90 fps en casque ne sont pas vérifiés.

## 2026-12-15 — S2 : logique VR (GM/GS)
**Fait** (dérogation .uasset étendue par le propriétaire ; sauvegardes `%TEMP%\lockdown_s1\bk`). GS_Lockdown : `PlayerZoneId` (1), `PlayerAtConsole` (vrai), `ControlMode` (octet, 0 = FlatScreen), fonction `SetPlayerPosition(ZoneId, AtConsole)` et dispatcher `OnPlayerZoneChanged`. S_Balance et DT_Balance (et `data/DT_Balance.csv`) : `RemoteDoorCostFactor` 1,5, `LeverReachSeconds` 0,6, `ConsoleRange` 1,5, `CarryRadioIdle` vrai. Enums `E_ControlMode` et `E_DoorSource` créés.
**GM_Lockdown.** `SetPlayerZone(ZoneId, AtConsole)`, `CanUseConsole() → Allowed`, `RequestDoorToggle(DoorId, Source) → Success` (DoorId « b2 b3 » dans les deux ordres, casse et espaces ignorés ; Source 0 levier, 1 console, 2 terminal, 3 bouton). Refus hors de portée (levier seulement), énergie insuffisante (message dans `RadioMessage`) ou porte inconnue ; le coût distant est le coût normal × `RemoteDoorCostFactor`, débité en deux temps (fonctions de porte existantes puis supplément) ; le déverrouillage reste gratuit.
**Écarts à la spec.** Source et ControlMode sont des octets (les enums existent mais le type enum n'est pas accepté par l'outillage pour les paramètres et variables) ; le dispatcher n'a pas de paramètres (les écouteurs relisent le GS, comme `OnCorruptionChanged`) ; la pénalité d'infection 3 de `SetPlayerZone` n'est pas faite ; « déjà demandée » est couvert par le basculement depuis l'état courant.
**Essais.** `s2_test.py` (hors dépôt) : LK PASS (zone et console, levier hors de portée sans débit, levier −10, terminal −15, console jusqu'à 0, déverrouillage gratuit, reverrouillage refusé sans énergie, porte inconnue). `story_test.py` : LK PASS en P=0 et P=1.

## 2026-12-15 — S3 supprimée (3D première personne)
**Docs.** AGENTS.md, GDD §5, plan et spec 06 réécrits pour une 3D à la première personne sur écran plat (aucun casque VR) ; commit `dcbe54f`.
**S3.** Inspection de `WBP_Main` (sauvegarde `%TEMP%\lockdown_s1\bk\WBP_Main.before_s3.uasset`) : arbre d'environ 120 widgets sous `RootCanvas`, logique d'interface entièrement dans son graphe. Éclatement en huit widgets jugé trop risqué pour le mode A avec l'outillage actuel et inutile à la 3D : en S4, `WBP_Main` entier sur un `WidgetComponent` mural. Aucun asset modifié.
**Reste ouvert.** `WBP_Main.uasset` porte une modification locale non commitée (autre session), `.uproject` et `docs/credits_assets.md` aussi.

## 2026-12-15 — S4 : pawn à la première personne et salle de cubes
**Fait.** `BP_FPPawn` (Character : marche ZQSD/flèches/stick, souris/stick, touche E ou clic gauche = appui du `WidgetInteractionComponent` visant le centre de l'écran), `BP_ZoneVolume` (`ZoneId`, `IsConsoleZone`, dispatcher `OnPlayerEnter`), `BP_WallScreen` (`WidgetComponent` 1920×1080 portant `WBP_Main` entier), carte `L_Night1_3D` (36 × 24 m, six zones, poste en B1, cubes gris `M_Gray`). Axes et action `Interact` ajoutés à `DefaultInput.ini`. `PC_Lockdown` : au `BeginPlay`, si la carte est `L_Night1_3D` → `GS.ControlMode` = 1, le pawn par défaut est détruit, `BP_FPPawn` est possédé, entrée jeu seule, pas de `WBP_Main` plein écran ; sinon chaîne du mode A inchangée. Sauvegardes : `%TEMP%\lockdown_s4\bk`.
**Zones.** Le pawn (`ReceiveActorBeginOverlap`) lit `ZoneId`/`IsConsoleZone` du volume et appelle `GM.SetPlayerZone`. Volumes réduits de 40 cm par côté pour qu'une capsule n'en touche jamais deux (sinon le retour en arrière ne redéclenche pas l'entrée).
**Essais** (`%TEMP%\lockdown_s4`) : `s4_test.py` LK PASS (pawn possédé, `ControlMode` 1, aucun `WBP_Main` plein écran, B2…B6 puis B1 mettent à jour `PlayerZoneId`/`PlayerAtConsole`) ; `click.py` : en visant `GuideStart` sur l'écran mural, appui/relâchement → `ShiftStarted`, énergie 90 ; `modeA.py` LK PASS ; `story_test` LK PASS (P=0 et P=1). Capture `-game`/PIE rendu : salle et écran mural affichent `WBP_Main`.
**Écarts.** Dispatcher `OnPlayerEnter` sans paramètre (l'outillage ne sait pas en ajouter, comme en S2) ; valeur « VR » de `E_ControlMode` renommée `FirstPerson` en nom affiché seulement ; choix du mode par nom de carte (pas de menu). **Non vérifié** : entrées clavier/souris/manette réelles (aucune injection possible par script), jeu complet d'une nuit en 3D, lisibilité du texte de l'écran à distance, rendu des lumières (plutôt surexposé).

## 2026-12-16 — S4 : retouches après essais en jeu
**Corrigé après essais du propriétaire.** Axes de marche/souris recréés (nœuds d'entrée avec `CustomFunctionName`) ; clic gauche/E : fonctions `PointerPress`/`PointerRelease` et variable `PointerKey` (la touche en littéral ne se lisait pas) ; départ à 5 m de l'écran, écran agrandi, point rouge de visée, aide au mur ; un panneau de nom par zone au plafond ; mode saisie du terminal (Tab bascule : marche bloquée, touches envoyées à l'écran mural par `SendKeyChar`).
**Interface 3D.** `WBP_Main3D` = copie de `WBP_Main` (mode A intact) recomposée pour la salle : bandeau (titre, horloge, énergie), colonne gauche portes + survivants, colonne droite consigne/radio, terminal en pied ; polices agrandies, cases des portes à l'échelle 1,45, plan caméras/messagerie masqués. `EcranMural` de `L_Night1_3D` utilise cette classe. Essais : `s4_test` PASS, visée + appui sur « Verrouiller B2-B3 et commencer » et sur une case de porte (énergie 90), `modeA` PASS, `story_test` PASS. **Non vérifié** : jeu complet d'une nuit, lisibilité en salle réelle.
**Clarté de l'écran mural (S4).** `WBP_Main3D` : bandeau `StatusBanner` en haut (« EN ATTENTE — choisissez un départ » / « NUIT EN COURS » / « NUIT TERMINÉE · » + résultat), mis à jour par `RefreshStory` via `OnStateChanged` (sans Tick) ; consigne « Le terminal et les portes fonctionnent après le départ » et bloc d'aide `RadioHelp` dans la colonne radio. Mode A intact.
**Terminal.** `GM_Lockdown` : « verrouiller B1 et B2 », « B1-B2 », « B1 B2 » acceptés (`et` retiré avant la comparaison) ; erreurs avec exemple valide. Essais : `bn_test` (bandeau avant/pendant/fin), `term_test` (nouveaux formats, ancien test mail en échec plus loin, hors terminal), `s4_test`, `click`, `click2`, `modeA`, `story_test` P=0/1 : PASS.
**Non vérifié.** Rendu et lisibilité du bandeau et de l'aide en salle (captures noires dans cette session) ; entrées réelles clavier/souris.
**Luminosité (S4).** Salle trop claire (aucun volume de post-traitement : exposition auto + 6 lumières à 400) : `L_Night1_3D` reçoit un `PostProcessVolume` « Exposition » (non borné, exposition fixe, biais −1) et les lumières passent à 150. Vérifié par captures `SceneCapture2D` (le `HighResShot` sortait noir : chemin de carte mal passé) : bandeau « EN ATTENTE » puis « NUIT EN COURS » lisibles, écran net. Tous les tests rejoués : PASS.
**Retouches.** Case PORTE (`WBP_Main3D`) : légende réduite et marges, plus de chevauchement avec B3 ; lumières 250 et biais d'exposition −0,5 (salle un peu moins sombre). Tests rejoués : PASS.

## 2026-12-16 — S5 : leviers de porte (écran plat)
**Fait.** `BP_DoorLever` (nom sans « VR ») : socle, levier (cylindre + boule jaune sur un `Pivot`), voyant vert/rouge (`M_LampGreen`/`M_LampRed`), texte « B2-B3 : OUVERTE/VERROUILLÉE » ; `DoorId` (« b2 b3 ») et `DoorName` modifiables par instance. Aucun Tick : lié à `GS.OnStateChanged`, rotation du levier par minuteur de 0,02 s (vitesse = 80° / `LeverReachSeconds`), arrêté à l'arrivée. `Interact` appelle `GM.RequestDoorToggle(DoorId, 0)` puis joue `SW_UI_Click` (succès) ou `SW_UI_Denied` + « REFUSÉ » 1,5 s ; le relais `SFX_DoorRelay` vient du GM.
**Pawn.** Règle levier/écran : `PointerPress` (E ou clic gauche) lance d'abord une trace de 250 cm (`LeverReach`) depuis la caméra ; levier touché → `Interact`, sinon appui sur l'écran mural comme avant ; `PointerRelease` ignore le relâchement qui suit un levier (`LeverHandled`). Aucune touche ajoutée.
**Carte.** Sept leviers dans `L_Night1_3D`, dans la salle de la porte : B1-B2 (B1), B2-B3 (B2), B3-B4 (B3), B4-B5 (B4), B5-B6 (B5), et B1-B5 / B3-B6 aux coins B1 / B3. **Écart** : la salle en cubes a des portes B1-B6 et B2-B5 mais pas B1-B5 ni B3-B6 (portes du GM) ; ces deux leviers sont donc posés près du croisement central, sans porte visible correspondante.
**Coût.** Levier : `DoorEnergyCost` (10), hors de portée (zone ni A ni B) : refusé sans débit ; écran/terminal : ×1,5 (S2).
**Essais.** `s5_test.py` : sept leviers visés/pressés (verrouillage, énergie −10, texte, angle 40°, rebasculement gratuit), hors de portée refusé, refus à énergie 0 : LK PASS. `s4_test`, `modeA`, `story_test` P=0/1 PASS ; `click.py`/`click2.py` PASS en fenêtre rendue (`click.ps1`, `click2.ps1`; en `-nullrhi` le pointeur central n'a pas de viewport, ils échouent sans rapport avec S5). Capture : levier lisible, texte lisible de face.
**Non vérifié.** Entrées réelles E/clic sur un levier, rendu des sons (aucune écoute), voyant de zone infectée. **Suite.** `BP_Breaker`, combiné radio, vraies portes physiques (et portes B1-B5/B3-B6 dans la salle) ; levier : mesh importé S1 abandonné (une seule maille avec boîtier), primitives à la place.

## 2026-12-16 — Jour 1 : salle MegaKit, portes visibles, alias du terminal
**Terminal.** La frappe réelle perd parfois une lettre doublée (« verouiller ») : non reproductible par script (`ForwardKey` envoie bien « verrouiller b2-b3 », tiret compris) ; cause probable côté événements d'entrée à faible fréquence d'images, non vérifiée. Contournement dans `GM_Lockdown.Terminal` : alias `ferme B2 B3` et `ouvre B2 B3` (aucune lettre doublée), message d'erreur mis à jour. Essai `t3d.py` : alias, tiret, `et`, majuscules acceptés.
**Décor.** Quaternius Modular SciFi MegaKit [Standard] (CC0) : 38 pièces importées sous `Content/LOCKDOWN/Environment/Megakit`, matériaux refaits (`M_Mega_*`, teinte froide) depuis les textures du kit (les FBX arrivaient sans texture). Salle reconstruite sur une grille de 400 cm, hauteur 500 cm : sols, plafond, murs à deux faces (face visible d'un seul côté dans le kit), bandeau haut, cadres de porte. Collisions : acteurs cubes masqués en jeu (murs 120 cm, ouvertures de 420 cm), `PlayerStart`, zones, écran mural (reculé de 63 cm), leviers conservés.
**Portes.** `BP_Door` (`DoorId`) : deux panneaux coulissants, boîte de collision active seulement verrouillée, animation par minuteur, liaison à `OnStateChanged`, sans Tick. Cinq portes dans la boucle B1…B6 (B1-B2, B2-B3, B3-B4, B4-B5, B5-B6) ; B1-B6 et B2-B5 deviennent des cloisons pleines. **Choix à valider** : B1-B5 et B3-B6 (diagonales sur la grille) sont deux trappes de maintenance (deux exemplaires chacune, une dans chaque zone reliée), de même `DoorId`, avec levier dans B1 et B3. Leviers replacés contre la cloison de leur zone.
**Essais.** `d1_test` (neuf portes : fermeture, collision, réouverture), `w1_test` (balayage du pawn : porte ouverte passe, fermée bloque, cloisons pleines, mur), `s5_test`, `s4_test`, `modeA`, `story_test` P=0/1, `click`/`click2` (fenêtre rendue) : PASS. Captures de rendu : salle lisible, froide, portes closes visibles. **Non vérifié** : jeu au clavier réel, saisie du terminal réelle, sons, perf (≈ 600 acteurs de décor), mode A inchangé (essai script seulement).

## 2026-12-16 — Jour 2 : survivants 3D, écran de départ, écran de fin
**Survivants.** `BP_Survivor` (5 acteurs : G1 ×2 en B3, G2 ×3 en B5), mannequin Manny d'Epic copié depuis le contenu du modèle UE 5.8 (aucun téléchargement) sous `Content/Characters/Mannequins` (45 Mo : maillage, squelette, matériaux, textures, 3 animations). Teinte orange (G1) / bleue (G2) par `MI_Surv_*`. L'acteur lit `GS.Group` / `GS.SecondGroup` (statut) et ne décide rien : attente (idle), marche vers B4 par la porte (`Via`) puis `Exit` (minuteur 0,02 s, pas de Tick), mort (animation de chute, teinte rouge, sirène), évacué (caché à l'arrivée, son de mise sous tension). Spec : `docs/specs/07_survivants_ecrans.md`.
**Écran de départ.** `WBP_Intro` : trois consignes (marcher, levier E/clic, radio/terminal) et deux boutons (partie guidée conseillée / sans aide) qui appellent `GM.BeginShift`. Créé par `PC_Lockdown.ShowScreens` (mode B seulement). `WBP_Main3D` (écran mural) inchangé : il reste utilisable, mais n'est plus nécessaire pour démarrer.
**Écran de fin.** `WBP_End` : victoire/défaite, évacués sur total, perdus, aube atteinte, résultat et épilogue du GS, bouton Rejouer (`GM.Replay`). Affiché quand `Finished` et pas `FinalDecision` (le choix de fin reste sur l'écran mural).
**Bug corrigé (Replay).** `GM.Replay` rouvrait toujours `L_Night1` (mode A) : depuis la salle 3D, Rejouer renvoyait vers l'ancien écran. Il rouvre maintenant `L_Night1_3D` si `ControlMode` = 1.
**Essais.** `j2_test` (walk : 5 survivants attendent, marchent, disparaissent, reviennent après Replay ; dead : tous en mode 2), `j2_ui_test` win/lose (intro → départ guidé énergie 90 → écran de fin → Rejouer recharge la 3D avec l'intro) : PASS. Régression : `s5_test`, `s4_test`, `d1_test`, `w1_test`, `modeA`, `story_test` P=0 et P=1, `click`, `click2` : PASS. Captures (SceneCapture, widgets posés sur l'écran mural) : survivants orange en attente, en marche dans la porte, morts rouges ; intro et fin lisibles.
**Leviers « REFUSÉ » (B3-B4, B3-B6, B5-B6).** Non reproduit : `s5_test` verrouille les sept sans refus. Hypothèse : énergie épuisée après les premiers verrouillages (10 par levier, plus le départ guidé) ; l'étiquette du levier indique maintenant la raison. À corriger quand le propriétaire donne le texte affiché.
**Crédit.** Manny/Quinn : contenu des modèles d'Unreal Engine (licence Epic), copié depuis `Templates/TemplateResources`.
**Non vérifié.** Entrées réelles (clic sur Intro/Rejouer, Entrée au clavier), écoute des sons, jeu complet d'une nuit à la main, comportement des survivants si le joueur verrouille une porte sur leur trajet (ils traversent, aucune collision). L'éditeur du propriétaire doit être redémarré pour voir les nouveaux assets.

## 2026-12-16 — Jour 2 (suite) : variables du modèle, sons Kenney, allègement
**BP_Survivor.** Le mesh et les trois animations sont des variables modifiables par instance (`MeshAsset`, `IdleAnim`, `WalkAnim`, `DeathAnim`, valeurs par défaut Manny) : un remplacement par un autre personnage (MetaHuman) change ces quatre variables, plus les deux matériaux de teinte, sans toucher à la logique. `BeginPlay` applique `MeshAsset` par `SetSkeletalMeshAsset`.
**Sons (Kenney, CC0).** Quatre sons importés sous `Content/LOCKDOWN/Audio/Doors` : `SW_Door_Open`/`SW_Door_Close` (joués par `BP_Door.Refresh` quand la cible de la porte change, donc pas au départ), `SW_Lever_Pull` (levier accepté) et `SW_Lever_Denied` (refus). Archives dézippées hors dépôt. Non écoutés.
**Poids.** Seuls 2 fichiers de `Content/Characters` n'étaient pas référencés (`MM_Death_Front_01`, `T_Manny_02_N`) : supprimés (≈ 2 Mo). Le reste est référencé (dont `T_Manny_02_BN`, 21 Mo, matériau de la 2e zone du maillage) : dossier ≈ 43 Mo, Git LFS non activé (à décider).
**Essais.** Tous PASS : `j2_test` walk/dead, `j2_ui_test` win/lose, `s5`, `s4`, `d1`, `w1`, `modeA`, story P=0/1, `click`, `click2`. Leviers B3-B4/B3-B6/B5-B6 : inchangés (raison du refus attendue du propriétaire).

## 2026-12-16 — Jour 2 (suite) : alarme trop longue
**Cause.** `SW_Siren` dure 41 s : les 5 survivants morts la jouaient chacun à plein volume (plus celle de l'écran mural et celle de l'écran de fin), d'où une alarme assourdissante qui se superpose. **Correctif.** Mort d'un survivant et défaite : `SW_Alarm` (1,7 s) à volume réduit ; `WBP_Main3D.RefreshState` (perte d'un groupe) : `SW_Alarm` à 0,5 / hauteur 0,7 au lieu de `SW_Siren`. `WBP_Main` (mode A) inchangé. Tests `j2_test`, `j2_ui_test`, `s4`, `modeA`, story P=0/1 : PASS ; sons non écoutés.

## 2026-12-16 — Jour 2 (écran simplifié)
Le propriétaire trouvait l'écran mural trop dense. `WBP_Main3D` ne montre plus, une fois la nuit commencée, que l'essentiel (WBP_Main, mode A, inchangé).
- **Visible** : bandeau d'état, énergie (valeur + jauge) et heure/aube en grand ; SURVIVANTS (G1, G2 : état, moral, zone) ; RADIO avec les gros boutons « Guider G1 vers B4 » et « Guider G2 vers B4 » (`TransmitMove`, `TransmitSecond`, liaisons intactes) et l'aide réduite à une ligne (« Terminal : Tab pour écrire, ex. ferme B2 B3 ») ; RADIO · APPELS (`Answer1-3`) ; terminal en pied. La sortie B3–B4 (`DoorB3B4`) reste dans SURVIVANTS ; `EndingPanel` (EvacEnd/NetworkEnd) apparaît toujours en fin de nuit.
- **Masqué sans rien supprimer** : `MapPanel` (PORTES et cases `Lock*`, `DoorB2B3`) en Collapsed ; `EnergyHint` en Collapsed ; `Briefing` déplacé dans `RightColumn` (déjà Collapsed), car `RefreshStory` le remet en Visible avant la nuit, ce qui aurait annulé un simple Collapsed ; `InboxPanel` sorti de `MainColumns` (Collapsed) vers `Right3D` ; `RadioPanel` déplacé dans `Left3D` sous SURVIVANTS pour que le terminal ne sorte plus de l'écran quand un appel arrive. Aucun graphe modifié.
- Polices agrandies (énergie et heure 36, états de groupes 30, boutons de guidage 34, réponses 24).
- Tests `click` et `click2` (clic réel sur l'écran mural) visaient des widgets masqués (boutons du briefing, case de porte B1–B2) : ils visent maintenant le bouton « Guider G1 vers B4 » (la réponse du jeu change) et la case « Verrouiller la sortie B3–B4 » (`ExitDoorLocked`).
- Limite : les portes B1–B2 à B5–B6 et B2–B3 ne se verrouillent plus depuis l'écran mural, seulement par les leviers 3D et le terminal.
- Indicateur de relève : le titre du panneau RADIO affiche « Relève dans X s » (calculé dans `RefreshState` avec `ExitOpenSeconds` et `NightStart` du GameMode, comme la porte de B4), puis « RADIO · RELÈVE ARRIVÉE » ; « RADIO » avant la nuit. Aucune nouvelle variable de jeu.

## 2026-12-16 — Jour 3 : salle de contrôle, objets utilisables, ambiance
Spec : `docs/specs/08_objets_ambiance.md`. Sauvegardes avant chaque asset touché : `%TEMP%\lockdown_s4\bk_j3` (`WBP_Intro`, `PC_Lockdown`, `GM_Lockdown`, `BP_FPPawn`, `L_Night1_3D`).
**A. Corrections.** Entrée sur `WBP_Intro` : `FocusStart` donne le focus clavier au bouton `StartGuided`, appelé par `PC.ShowScreens` après `EnterUiMode` (cast du widget créé) ; Entrée/Espace = partie guidée. Non vérifiable par script (pas de Slate en `-nullrhi` : `HasKeyboardFocus` renvoie faux), à tester à la main. Cube « Bureau » supprimé (il cachait le bas de l'écran mural, donc le terminal). Non corrigés, comme demandé : lettre doublée du terminal, refus de levier B3-B4 / B3-B6 / B5-B6 (texte « REFUSÉ » du propriétaire attendu).
**B. Salle de contrôle.** Import GLB (Interchange, 4 fichiers) sous `Content/LOCKDOWN/Environment/Props` : `90s_stylized_office` (19 pièces, 11 gardées), `crt_monitor` (une pièce, échelle 0,0022 : le modèle fait 218 m à l'import), `modular_industrial_electrical_switchboard` (6 pièces), `sci-fi_walkie-talkie` (échelle 0,35). `BP_ControlDesk` (bureau, chaise, ordinateur, CRT, lumière verte) contre le mur ouest de B1. `display_terminal` et `old_computer` évalués puis non retenus (38 et 18 pièces, 8 et 7 Mo, redondants avec l'ordinateur du bureau) : le terminal reste l'écran mural, inchangé. Le CRT est un décor.
**C. Objets utilisables.** `BP_Breaker` appelle la nouvelle `GM_Lockdown.ToggleCameras()` (caméras toutes coupées si une est active, sinon toutes demandées, via `Watch1..6` : mêmes règles et coût `CameraEnergyCost`). `BP_RadioHandset` (×2, G1 et G2) appelle `GM.RequestMove(GroupId, B4)` (coût `RadioEnergyCost`). Pawn : après le levier, deux casts de plus (disjoncteur, combiné) dans `PointerPress`, même `Interact`, aucune touche ajoutée. **Décision ouverte** : le sens du disjoncteur (caméras) est provisoire, voir la spec.
**D. Ambiance.** `BP_ZoneLight` remplace les six `Lumiere_Bx` (mêmes 250 cd, rayon 1 400) : couleur vers le rouge selon l'infection de la zone et `CorruptionLevel` (`OnStateChanged`, sans Tick), clignotement à 3 (minuteur 0,5 s, coupé par `ReduceEffects`), `SW_Radio_Static` ou `SW_Alarm` (1,7 s) à chaque hausse. Piège : les lumières d'un BP sont par défaut en intensité « Unitless » (sombre) ; les lumières de la carte sont en candelas.
**Essais.** `j3_test.py` S=obj (disjoncteur direct puis visé par le pawn, deux combinés visés : statut 1, énergie −3 par ordre) et S=lights (zones à 3 rouges et pulsantes, zones saines blanches) : PASS. Régression : `s5`, `s4`, `d1`, `w1`, `modeA`, `story_test` P=0/1, `j2_test` walk/dead, `j2_ui_test` win/lose, `click`, `click2` : tous PASS (le premier passage de `click` a expiré, le second est passé : test sensible à la cadence d'images). Captures : `j3_desk.png`, `j3_breaker.png`, `j3_red2.png`.
**Non vérifié.** Visée réelle (E, clic) des nouveaux objets, entrée Entrée sur l'intro, écoute des sons, rendu du bureau à distance, gêne éventuelle du bureau pour la marche.
**Crédits.** Quatre lignes ajoutées à `docs/credits_assets.md` : trois CC BY 4.0 (crédit à afficher en jeu : James.Harness, readmftah517, CraigG124) et le bureau (licence illisible dans le fichier, à confirmer).

## 2026-12-16 — Jour 4 : consignes, recette scriptée, vérifications
**Consignes.** `WBP_Intro` : consignes 2 et 3 réécrites (levier, tableau électrique du mur ouest, talkies G1/G2 sur le bureau, Tab pour le terminal) ; `AideMurale` : « ZQSD : marcher · E / clic : levier, talkie, tableau · Tab : écrire au terminal · Entrée : commencer ». Non relues en jeu (longueur du texte à l'écran à vérifier).
**Recette (spec 06 §12), par script.** 1 mode A : `modeA` PASS. 2 départ au poste : `s4_test` PASS. 4-5 levier et terminal (coûts) : `s5_test`, `story_test` PASS. 6 groupes en marche : `j2_test` walk PASS. 7 énergie à 0, leviers refusés : `s5_test` PASS. 8 corruption visible : lumières de zone (`j3_test` lights PASS). 9 Replay : `j2_test`/`j2_ui_test` PASS. 11 aucun Event Tick : balayage des 19 Blueprints du projet, aucun nœud Event Tick relié (`j4_tick.py`). Sans objet (VR abandonnée) : 3 téléportation, 10 confort casque. Régression complète rejouée après les changements de texte : 13 PASS, 0 FAIL, `click` et `click2` cliquent.
**Empaquetage.** Le `LockdownExe.uproject` du dépôt a une modification non commitée (association moteur par GUID, plugin OpenXR) qui fait échouer `BuildCookRun -skipbuild` (« LockdownExeEditor.target » introuvable). Empaquetage fait depuis une copie propre (`%TEMP%\pkgcopy`, `.uproject` du dernier commit) vers `Desktop\Lockdown-Build-J4`, cartes `L_Night1_3D` et `L_Night1` cuites. La carte par défaut reste `L_Night1` (mode A) : lancer la salle 3D avec `LockdownExe.exe /Game/Maps/L_Night1_3D`, ou changer `GameDefaultMap` (décision du propriétaire).
**Non fait.** Scène extérieure (bunker). Recette à la main (entrées réelles, sons, lisibilité) toujours à faire par le propriétaire.

## 2026-12-17 — Audit étape 2 : dire quoi faire (P0-3, P0-4)
Sauvegardes avant édition : `%TEMP%\audit\bk2` (`WBP_Intro`, `WBP_Main3D`, `BP_RadioHandset`).
- **Bandeau par phase.** Nouvelle fonction `WBP_Main3D.RefreshPhase`, appelée en dernier par `RefreshGroups` (donc par `RefreshState`, sur `OnStateChanged`, sans Tick) pour passer après `RefreshStory`, qui écrit « NUIT EN COURS ». Nuit commencée et non finie : avant l'ouverture de B4 « 1/3 · RETENEZ L’INFECTION — relève dans N s (un verrou dure 20 s) » (durée lue dans `GM.DoorHoldSeconds`, relève dans `GM.ExitOpenSeconds` − (temps − `GM.NightStart`)) ; ensuite « 2/3 · GUIDEZ G1 ET G2 VERS B4 » ; quand G1 et G2 sont chacun évacué ou perdu : « 3/3 · TENEZ JUSQU’À L’AUBE ». Les deux boutons « Guider » sont grisés (`SetIsEnabled` faux) pendant la phase 1.
- **Infection par zone.** Six lignes `ZoneLine1..6` (« B1 Accueil · infection 0/3 », police 26) dans `ZoneLines`, en tête de `Left3D`, colorées par `GS.BxInfection` : blanc (0), jaune (1), orange (2), rouge (3). `MapPanel` reste masqué.
- **Intro.** `WBP_Intro` : objectif (G1 : 2, G2 : 3, B4 avant l’aube), étape 1 (verrou : 20 s, coût 10), étape 2 (RELÈVE ARRIVÉE, 3 d’énergie l’essai), écran mural (E ou clic). Plus de terminal ni de tableau électrique.
- **Talkie.** `BP_RadioHandset.Refresh` : statut 0 et temps écoulé < `ExitOpenSeconds` → « B4 FERMÉE · relève dans N s » ; sinon « E : GUIDER VERS B4 ». La DEL du statut 0 est déjà orange (non clignotante).
**Non vérifié.** Rendu en jeu (hauteur du panneau de gauche avec six lignes de plus, lisibilité, longueur du bandeau à 34 px), compte à rebours rafraîchi seulement à chaque `OnStateChanged` (pas à la seconde), talkie avant « Commencer » (affiche « E : GUIDER VERS B4 » car `NightStart` vaut 0).

## 2026-12-17 — Audit étape 1 : débloquer la partie (P0-1, P0-2, P1-3)
Sauvegardes : `%TEMP%\lockdown_s4\bk_aud1`.
- **Disjoncteur sans coût en mode B.** `GM.BillCameras` : si `GS.ControlMode` = 1, aucun débit (le temps de facturation est tout de même avancé). Mode A inchangé. `BP_Breaker.Refresh` : texte « DISJONCTEUR / RÉSERVÉ : SANS EFFET POUR LE MOMENT ». Le sens du disjoncteur reste à décider (audit P2-1).
- **Équilibrage** (`DT_Balance`, `data/DT_Balance.csv`) : `DoorHoldSeconds` 8 → 20, `ExitOpenSeconds` 70 → 45. Le texte de relève du GM et celui de l'intro disent « moins d'une minute ». **Ces deux valeurs sont partagées avec le mode A** (`L_Night1`) : `modeA` et `story_test` P=0/1 passent, mais l'équilibrage du mode A change aussi (relève à 45 s, verrou de 20 s).
- **Troncature.** `BP_DoorLever.Interact` : `Left(RadioMessage, 34)` → 52 (le motif « Énergie insuffisante pour le verrouillage. » fait 42 caractères).
- **Mesure** (`%TEMP%\audit\sim.py`, S=var, 8 parties par ligne, débutant = départ guidé + ordres répétés à `ExitOpenSeconds` + 2) : avant (8 s / 70 s) 1 partie gagnée sur 8 (1 en 5/5) ; après (20 s / 45 s) 5 sur 8 (3 en 5/5). Profil « un re-verrou de B2-B3 » : 3/8 avant, 8/8 après (2 en 5/5). L'audit annonçait 8/8 pour le débutant : c'était un petit échantillon, le chiffre réel est autour de 5/8. Actions instantanées, aucune marche ni lecture.
- **Essais.** 13 PASS (`s5`, `s4`, `d1`, `w1`, `modeA`, story P=0/1, `j2_test` walk/dead, `j2_ui_test` win/lose, `j3_test` obj/lights), `click2` clique ; `click` a expiré au premier passage puis cliqué au second (cadence d'images, comme au jour 3).

## 2026-12-17 — Reprise : état des lieux de l'étape A (aucun asset modifié)
Lu : `AGENTS.md`, `docs/guide_rendu_20_decembre.md`, `docs/specs/09_parcours.md`, `docs/audit_jouabilite.md`, `data/DT_Balance.csv`, extraction des Blueprints du 16/12 (`%TEMP%\audit\bp_dump.txt`). Branche `dev`, 17 commits d'avance sur `origin/dev`, changements locaux préservés (`WBP_*`, `BP_RadioHandset`, `.uproject`).
**Constats.** `DT_Balance.uasset` et `S_Balance.uasset` ne sont pas modifiés depuis le dernier commit : la table compilée n'a ni `NightLengthSeconds` 120 ni `DawnChoiceSeconds` (le CSV, lui, est à jour). `E_NightPhase`, `E_FinalChoice`, `SetPhase`, `OnPhaseChanged`, `ChoiceOpen`, `ChoiceRemaining` n'existent pas. `RelayCount`, `RelaySignal` (un débit de `RelayCost`, refus sans énergie) et `ChooseEnding(Sacrifice)` existent.
**Correction de la spec 09.** Aucun événement n'ouvre B4 à 45 s : `ExitOpenSeconds` n'est lu que par `RequestMove`, `InitMorale` et `RefreshState`. `ExpireExitDoor` est l'expiration du verrou de sortie. La spec prévoit maintenant une fonction `OpenExit` déclenchée par un minuteur unique depuis `BeginShift`. `Signals` devient `RelayCount` (existant).
**Point de reprise.** Étape A1 (données). Fiches A1 à A6 : `docs/fiches_unreal_etape_A.md`.
**Non vérifié.** L'extraction date du 16/12 et peut précéder des changements faits dans l'éditeur ; aucune partie jouée dans cette session ; `story_test.py` introuvable (recette P=0/1 à refaire à la main).

## 2026-12-18 — Étape A appliquée (dérogation .uasset accordée par le propriétaire)
Sauvegardes avant édition : `%TEMP%\lockdown_s4\bk_A` (`S_Balance`, `DT_Balance`, `GS_Lockdown`, `GM_Lockdown`, `BP_Breaker`, CSV). Aucun éditeur n'était ouvert (seul le lanceur Epic tournait). Scripts : `a_step1.py`, `a_step2.py`, `a_test.py` dans `%TEMP%\lockdown_s4` (hors dépôt).
- **A1.** `S_Balance.DawnChoiceSeconds` (réel, comme les autres champs) ; `DT_Balance` réimportée depuis `data/DT_Balance.csv` : ligne Night1 = nuit 120, choix 30, B4 45, verrou 20, relais 12, 3 signaux. `GM_Lockdown.DawnChoiceSeconds` renseignée par `InitMorale` (dernier nœud de la chaîne).
- **A2.** `E_NightPhase` (Briefing, Contain, Evacuate, Dawn, Ended) et `E_FinalChoice` (None, Preserve, Sacrifice) créés. Comme `ControlMode`, les variables qui les portent sont des octets (0 à 4, 0 à 2) : comparer à des entiers.
- **A3.** `GS_Lockdown` : `Phase` (octet, 0), `ObjectiveText`, `ChoiceOpen`, `ChoiceRemaining`, `FinalChoice` (octet), dispatcher `OnPhaseChanged` et fonction `NotifyPhaseChanged`.
- **A4.** `GM_Lockdown.SetPhase(NewPhase)` (sans effet si la phase est inchangée ; écrit `Phase` et `ObjectiveText`, notifie `OnPhaseChanged` puis `OnStateChanged`) ; `OpenExit` (nuit non finie → phase Évacuer + `SW_Sys_PowerUp`) ; `BeginShift` appelle `SetPhase(1)` puis lance un minuteur unique `OpenExit` de `ExitOpenSeconds` ; `Dawn` annule `OpenExit` et appelle `SetPhase(3)` avant `Set Finished`.
**Essais (PIE sans rendu, temps accéléré ×18).** `a_test.py` (nouveau, mode B, propagation 0) : avant départ Phase 0 et objectif vide ; après `BeginShift` Phase 1, « Fermez les portes » ; Phase 2 à 45,05 s, « B4 ouverte : guidez G1 et G2 » ; aube à 120,1 s, Phase 3, « Aube », 5 survivants sur 5 : PASS. Régression : `modeA`, `s4_test`, `s5_test` PASS.
**Non fait / non vérifié.** `story_test` (ancienne version, mode A, 180 s et relève à 70 s) n'est plus valide avec la nuit de 120 s et n'a pas été réécrit ; `a_test` le remplace pour le mode B (P=0 seulement). Pas d'affichage de l'objectif à l'écran (étape C) ; entrées réelles, sons et rendu non vérifiés ; A5 (disjoncteur) non rejoué en jeu ; le test du talkie avant l'ouverture et `j2`/`j3` n'ont pas été relancés. Mode A : l'équilibrage change aussi (nuit 120 s, relève 45 s).

## 2026-12-18 — Étape B appliquée : fin anticipée et choix final (dérogation .uasset)
Sauvegarde avant édition : `%TEMP%\lockdown_s4\bk_B\GM_Lockdown.uasset`. Seul `GM_Lockdown` est modifié (script `b_step1.py`, hors dépôt).
- **Fin anticipée.** `CheckEarlyEnd` (nouvelle) : nuit commencée, non finie, et ni `Group` ni `SecondGroup` en statut Alive ou Moving → `Dawn`. Appelée en dernier par `ResolveGroup`, après `GroupLossCheck` (qui garde la défaite « Silence radio » quand les deux groupes sont morts). `GroupLossCheck` annule maintenant `OpenExit` et passe en phase 4 (Ended).
- **Choix final.** `DawnDecision` : si `RelayCount` ≥ `RequiredSignals`, `ChoiceOpen` = vrai, `ChoiceRemaining` = `DawnChoiceSeconds`, minuteur `TickChoice` de 1 s en boucle. `TickChoice` décrémente et, à 0, appelle `RequestFinalChoice(1)`. `RequestFinalChoice(Choice)` : refusé si `ChoiceOpen` est faux ou `Choice` = 0 ; sinon appelle `ChooseEnding(Sacrifice = (Choice = 2))`. `ChooseEnding` (existante) ferme `ChoiceOpen`, annule `TickChoice`, note `FinalChoice` (1 = préserver, 2 = sacrifier) et passe en phase Ended avant ses textes de fin. Les deux boutons de `WBP_Main3D` appellent toujours `ChooseEnding` directement et restent valables en attendant l'étape C.
- **Sémantique conservée.** `FinalDecision` vrai = choix en attente (inchangé).
**Essais (PIE sans rendu, ×18, propagation 0), `b_test.py`.** `passive` : fin à 120,0 s, phase 4, « ÉVACUATION », choix fermé. `early` : les deux groupes évacués, fin à 48,1 s (avant l'aube), phase 4. `choice_sac` : trois relais (énergie 100 → 64), choix ouvert à l'aube avec 30 s, `RequestFinalChoice(0)` rejeté, à 25 s `RequestFinalChoice(2)` → « RÉSEAU REPRIS », `FinalChoice` 2, un second choix est rejeté. `choice_timeout` : expiration à 30,02 s → `FinalChoice` 1, « ÉVACUATION » (serveur conservé), un choix tardif est rejeté. `relay` : huit relais consécutifs coûtent chacun 12 et ajoutent chacun 1 signal (énergie 4), le neuvième est refusé (« Énergie insuffisante. Autre réponse ? »), compteur et énergie inchangés. Régression : `a_test` (attente de la phase 4 à l'aube), `modeA`, `s5_test` : PASS.
**Non couvert.** Silence radio après B (`GroupLossCheck` modifié) : pas de scénario scripté dans cette étape (propagation 1 à tester) ; le double appui réel sur l'écran ; la fin anticipée avec un groupe mort et l'autre évacué ; les entrées clavier et manette ; l'affichage du compte à rebours du choix (étape C).

## 2026-12-18 — Étape C1 : levier verrouillé sans effet, refus radio gratuit (dérogation .uasset)
Sauvegardes : `%TEMP%\lockdown_s4\bk_C\` (GM_Lockdown, BP_DoorLever). Script `c_step1.py` (hors dépôt).
- **BP_DoorLever.Interact** : si `IsLocked` est vrai, le levier joue `SW_Lever_Denied` et n'appelle pas `RequestDoorToggle` : pas de réouverture, pas de nouveau prélèvement, le verrou de 20 s n'est pas prolongé. Le premier verrou reste payant (10 u).
- **GM_Lockdown.OrderG1 / OrderG2** : sur refus du moral, l'énergie débitée avant la tentative est rendue (plafonnée à `InitialEnergy`) avant le message « Gx refuse ». Le contrôle d'énergie avant la tentative est conservé.
- **Essais (`c_test.py`, PIE, propagation 0)** : verrou payé 100 → 90 ; trois appuis suivants sans effet (énergie 90, porte verrouillée) ; ordre G2 à 46 s : refus avec delta 0 observé dans 2 essais sur 3 (le troisième a accepté du premier coup), acceptation avec delta 3. Régression : `a_test`, `b_test early`, `modeA` PASS.
- **À faire (C2)** : affichage « Verrouillée · N s » et « E : verrouiller · 10 u » sur la plaque du levier ; l'ancien test `s5_test` (re-bascule au second appui) n'est plus valable.

## 2026-12-18 — Étape C2a : HUD d'objectif en mode B (dérogation .uasset)
Sauvegardes : `%TEMP%\lockdown_s4\bk_C2\` (PC_Lockdown, GM_Lockdown). Scripts `hud1.py`, `hud2.py`, `hud3.py`, `obj2.py` (hors dépôt).
- **Nouveau `WBP_Hud`** (viewport, ZOrder 3, sans interaction) : ligne d'objectif en haut au centre (`ObjectiveText` du GameState), « AUBE DANS N s » en haut à droite (caché avant la prise de poste), ligne « CHOIX FINAL · N s · sans choix : serveur sauvé » masquée hors choix. Mise à jour par les dispatchers `OnStateChanged` et `OnPhaseChanged` (liés à `Construct`, déliés à `Destruct`) ; aucun Event Tick.
- **`PC_Lockdown.ShowScreens`** crée le HUD avant `EnterUiMode`.
- **`GM_Lockdown.SetPhase`** : consignes avec la touche : phase 1 « Visez un levier · E pour verrouiller (10 u) », phase 2 « B4 ouverte · E sur un talkie pour guider G1 ou G2 », phase 3 « Aube · la nuit se termine ».
- **Essai** (PIE avec rendu, lecture des textes) : avant prise de poste objectif vide et temps caché ; Contenir : texte de la phase 1 ; à 72 s : texte de la phase 2, « AUBE DANS 72 s » ; la ligne de choix reste masquée hors choix.
- **Non vérifié** : le rendu visuel du HUD (la capture de l'éditeur n'inclut pas les widgets du viewport) ; la ligne de choix pendant un vrai choix ; la lisibilité à la résolution cible. À contrôler dans le jeu lancé.

## 2026-12-18 — Étape C3 : menu principal, pause Échap, carte par défaut (dérogation .uasset)
Sauvegardes : `%TEMP%\lockdown_s4\bk_C2\PC_Lockdown_pre_menu.uasset`. Scripts `menus1.py`, `menus2.py`, `pc2.py` (hors dépôt).
- **`WBP_MainMenu`** (nouveau) : JOUER (ouvre `L_Night1_3D`, consignes puis prise de poste), « EFFETS RÉDUITS : OUI/NON » (bascule `GS.ReduceEffects`, étiquette mise à jour), QUITTER (`GM.RequestQuit`). Fond noir pour l'instant : `L_MainMenu` est une carte vide ; le fond B1 du storyboard n'est pas fait.
- **`WBP_Pause`** (nouveau) : REPRENDRE (dépause, `EnterGameMode`, retire le widget), RECOMMENCER (dépause, recharge `L_Night1_3D`), QUITTER (dépause, retourne à `L_MainMenu`, comme le storyboard). Le volume n'est pas géré.
- **`PC_Lockdown`** : `BeginPlay` ouvre le menu principal si la carte est `L_MainMenu` (sinon comportement inchangé) ; Échap appelle la nouvelle fonction `OpenPause` (uniquement sur `L_Night1_3D`) au lieu de quitter le jeu. `GetCurrentLevelName` est impur : il doit être dans la chaîne d'exécution (première version élaguée par le compilateur, corrigée).
- **`DefaultEngine.ini`** : `GameDefaultMap` = `/Game/Maps/L_MainMenu`. `EditorStartupMap` inchangé (`L_Night1`).
- **Essais** (PIE, `menu_test.py`) : menu : un widget dans le viewport, curseur visible, Options bascule `ReduceEffects` et l'étiquette (OUI/NON) puis rebascule ; pause : widget créé et jeu en pause, REPRENDRE dépause et retire le widget, le chrono reste à 120 pendant 60 images de pause, puis reprise.
- **Non testé** : clics réels sur les boutons (les événements sont appelés directement) ; Jouer et Recommencer (changement de carte en PIE) ; Échap au clavier ; paquet autonome (le build doit inclure `L_MainMenu` et `L_Night1_3D`, à vérifier à l'étape D) ; focus manette dans les menus.
- **Storyboard mis à jour (propriétaire)** relu : règles identiques à la spec 09. Écarts restants à réaliser : plaque levier « Verrouillée · N s », chance d'obéir près du talkie, objets du choix final avec les libellés du storyboard (« Serveur · conserve les preuves, isole l'aile », « B6 · rétablit le réseau, efface les preuves »), bilan avec survivants/signaux/temps/crédits, mur d'écrans en lecture seule.

## 2026-12-18 — Étape C4a : plaques des leviers (dérogation .uasset)
Sauvegardes : `%TEMP%\lockdown_s4\bk_C2\BP_DoorLever_pre_label.uasset`, `L_Night1_3D.umap`. Scripts `lever1.py`, `names.py` (hors dépôt).
- **BP_DoorLever** : nouvelle variable `LockedAt` (réel) posée à l'instant du verrou dans `Interact` ; `Refresh` écrit « Bx - By · E : verrouiller · 10 u » (coût lu dans `DoorEnergyCost`) avant l'action, puis « Bx - By : VERROUILLÉE · N s » (N = `DoorHoldSeconds` − temps écoulé, mis à jour à chaque `OnStateChanged`, toutes les 2 s environ).
- **L_Night1_3D** : `DoorName` des sept leviers normalisé en « Bx - By » (ASCII). Le symbole « ↔ » et le tiret long « – » s'affichent comme un carré dans la police des plaques (vu sur capture) ; le storyboard utilise « ↔ » mais la plaque ne peut pas.
- **Essais** (PIE, `lever_test.py`) : avant : texte avec « E : verrouiller · 10 u » ; après verrou : « VERROUILLÉE · 20 s » puis 19 s ; à l'expiration le texte revient à « E : verrouiller · 10 u ». Capture rendue de la plaque (docs/captures/ui_lever.png) lisible à 1,6 m. Régressions : `c_test`, `b_test early`, `modeA` PASS.
- **Non vérifié** : lisibilité à 4 m (la plaque est petite), compte à rebours à la seconde près (rafraîchi toutes les 2 s).

## 2026-12-18 — Étape C4b : sous-titres radio et chance d'obéir (dérogation .uasset)
Sauvegardes : `%TEMP%\lockdown_s4\bk_C3\` (WBP_Hud, BP_RadioHandset). Scripts `hud4.py`, `radio1.py` (hors dépôt).
- **WBP_Hud** : ligne `SubtitleText` en bas au centre = `GS.RadioMessage` (acceptation, refus avec « Réessayez au prochain pas », énergie insuffisante, B4 fermée). Commité.
- **BP_RadioHandset.Refresh** : l'étiquette passe à « E : GUIDER VERS B4 · CHANCE N % » (N = moral du groupe du talkie). **Non commité** : le fichier porte déjà des modifications du propriétaire (étiquette « B4 FERMÉE · relève dans N s », DEL, son) ; à commiter avec elles.
- **Essais** (PIE, `radio_test.py`) : à 46 s G1 « CHANCE 100 % », G2 « CHANCE 65 % » ; acceptation : sous-titre « Reçu, on se dirige vers B4 » ; refus (vu 1 fois sur 4 essais) : sous-titre « G2 refuse. Réessayez au prochain pas. ».
- **Non vérifié** : que la chance affichée égale la probabilité réelle d'obéir (le calcul de `OrderG1/G2` n'a pas été relu ; le texte du jeu dit que le moral indique la chance) ; rendu du sous-titre à l'écran ; allumage simultané des deux DEL (la couleur de DEL est dans le fichier non commité).

## 2026-12-18 — Étape C5 : commandes physiques de l'aube, fin « Serveur sauvé » (dérogation .uasset)
Sauvegardes : `%TEMP%\lockdown_s4\bk_C3\` (BP_FPPawn, L_Night1_3D, GM_Lockdown_pre_end). Scripts `choice1.py`, `choice2.py`, `end1.py` (hors dépôt).
- **Nouveau `BP_ChoiceSwitch`** (provisoire : cube `/Engine/BasicShapes/Cube` 60×90×180 cm, étiquette `TextRender`) : variable `Choice` (1 = préserver, 2 = sacrifier). `Interact` joue `SW_UI_Click` et appelle `GM.RequestFinalChoice(Choice)` (la règle déjà testée refuse hors choix). `Refresh` (lié à `OnStateChanged`) : choix ouvert → « PRÉSERVER LES PREUVES / Serveur : conserve les preuves, isole l'aile » ou « SACRIFIER B6 / B6 : rétablit le réseau, efface les preuves » ; sinon « SERVEUR (ou DISJONCTEUR B6) · commande de l'aube / verrouillée jusqu'au choix final ». Textes repris du storyboard.
- **BP_FPPawn.PointerPress** : nouvelle branche de cast `BP_ChoiceSwitch` → `Interact` → `LeverHandled` après le cast `BP_RadioHandset`, avant le renvoi au widget.
- **L_Night1_3D** : `Choix_Serveur` (1100, 700) et `Choix_B6` (1100, 920), face à l'ouest, contre le mur est de B1.
- **GM_Lockdown.ChooseEnding** : l'épilogue du chemin « Préserver » dépend de `RelayCount ≥ RequiredSignals` : « SERVEUR SAUVÉ · Les preuves quittent l'aile… » avec 3 relais ou plus, « ÉVACUATION · … » sinon (avant, les deux fins partageaient le texte « ÉVACUATION »). L'expiration des 30 s donne donc « SERVEUR SAUVÉ ».
- **Essais** (PIE, `choice_test.py`, `choice_test1.py`, `b_test.py`) : avant l'aube : appui sur le serveur sans effet, étiquettes « verrouillée » ; trois relais → choix ouvert, libellés de conséquence ; visée + `PointerPress` sur B6 → `FinalChoice` 2, phase 4, « RÉSEAU REPRIS » ; sur le serveur → `FinalChoice` 1, « SERVEUR SAUVÉ ». `b_test` : passive (ÉVACUATION, 0 relais), choice_sac, choice_timeout (mis à jour pour « SERVEUR SAUV »), early ; `modeA` : PASS. Capture rendue : docs/captures/ui_choice.png.
- **Non vérifié** : distance de lecture à 4 m ; collision des cubes avec le trajet du joueur ; manette ; remplacement par `server_rack.glb` (reporté après la recette) ; bouton « sacrifier » et son disjoncteur sont deux cubes identiques, sans différence visuelle hors étiquette.

## 2026-12-18 — Étape C6 : bilan unique (WBP_End) (dérogation .uasset)
Sauvegarde : `%TEMP%\lockdown_s4\bk_C3\WBP_End.uasset`. Scripts `end2.py`, `end3.py` (hors dépôt).
- **Titre** : plus de « VICTOIRE » fixe. `TitleWin` = « B6 SACRIFIÉ » (`FinalChoice` 2), « SERVEUR SAUVÉ » (préservé avec `RelayCount ≥ RequiredSignals`) ou « ÉVACUATION » ; `TitleLose` = « SILENCE RADIO ».
- **Nouvelles lignes** : `StatsText` « SIGNAUX RELAYÉS · N   TEMPS ÉCOULÉ · N s » (durée de nuit moins `Remaining`) et `CreditsText` (CC BY 4.0 : CRT Monitor / James.Harness, Modular Industrial Electrical Switchboard / readmftah517, Sci-Fi Walkie-Talkie / CraigG124, CC0 - Lever / plaggy). Ajoutées sous le bouton Rejouer.
- **Défaut corrigé en cours de route** : mon premier script avait réduit la police partagée du titre à 13 ; tailles restaurées (titre 48 au lieu de 84 pour l'ancienne défaite).
- **Essais** : capture rendue (docs/captures/ui_end.png) : « ÉVACUATION », 0 signal, 120 s, crédits ; `b_test` passive et early, `modeA` : PASS.
- **Non vérifié** : les trois autres titres à l'écran (seule la fin Évacuation a été capturée) ; temps écoulé pour une fin anticipée ; lisibilité des crédits (police 12) ; défilement si les crédits s'allongent ; les crédits des modèles du bureau (Old Computer, bunker…) ne sont pas listés car non utilisés dans le jeu ; à revoir à l'étape D avec `docs/credits_assets.md`.

## 2026-12-18 — Étape C7 : mur d'écrans en lecture seule (dérogation .uasset)
Sauvegardes : `%TEMP%\lockdown_s4\bk_C3\` (WBP_Main3D, BP_FPPawn). Scripts `wall1.py`, `tree3.py`, `tree4.py` (hors dépôt).
- **BP_FPPawn.PointerPress** : le renvoi du clic vers l'écran mural (`PressPointerKey`) est coupé : le joueur n'agit que sur les objets du monde (leviers, talkies, commandes de l'aube, disjoncteur). Commité.
- **WBP_Main3D** (modifications du propriétaire déjà présentes, **non commité** par moi) : `Construct` masque `TransmitMove`, `TransmitSecond`, `ConsoleInput`, `ReplayNight`, `DoorB3B4` ; `TerminalPanel` et `RadioHelp` passés en Collapsed dans le designer (la propriété s'enregistre avec `set_editor_property('visibility', …)`, pas avec `set_visibility`). Les réponses radio restent affichées (lecture seule, sans clic).
- **Essais** : capture rendue (docs/captures/ui_wall2.png) : plus de terminal, de boutons de guidage ni de case de verrouillage ; `choice_test`, `lever_test`, `c_test`, `b_test early`, `modeA` : PASS.
- **Conséquences à traiter** : `WBP_Intro` dit encore « L'écran mural est en face de vous : E ou clic pour agir » (fichier modifié par le propriétaire) ; `WBP_Main3D` contient aussi un bloc de consignes (`GuideLine5` : « Le terminal et les portes fonctionnent après le départ »). Le terminal et les courriels ne sont plus accessibles en mode B (storyboard : « rôle définitif ouvert »). Le mode A n'est pas touché. L'ancien test `s5_test` (clics) n'est plus valable.

## 2026-12-18 — Recette partielle et paquet C (dérogation .uasset)
- **Intro** (`WBP_Intro`, fichier du propriétaire, non commité) : texte réécrit selon le jeu actuel (verrou 20 s / 10 u ; talkie à 45 s, E ; réponses radio 1/2/3 ; « l'écran mural se lit seulement »). Capture docs/captures/ui_intro.png.
- **Fin Silence radio** : `silence_test.py` (groupes perdus, propagation maximale) : PASS, titre « SILENCE RADIO ». Les trois autres fins : tests C5/b_test déjà PASS.
- **Paquet Windows** depuis une copie propre (`%TEMP%\pkgcopy`, `.uproject` du dernier commit, Content et Config actuels) vers `Desktop\Lockdown-Build-C3`. Cartes cuites : L_MainMenu, L_Night1_3D, L_Night1 ; WBP_Hud, WBP_MainMenu, WBP_Pause, WBP_End, BP_ChoiceSwitch présents. L'exe démarre sur L_MainMenu, répond, aucune erreur de chargement. Premier essai raté : copie du Content mal synchronisée (options robocopy mal passées par Git Bash), puis un processus d'empaquetage bloqué verrouillait le dossier de sortie.
- **Non vérifié** : nuit complète jouée depuis l'exe (clics, Échap, manette), les erreurs D3D12 « pipeline state » vues au démarrage d'un essai (pilote/cache de shaders ?), lisibilité à 4 m, fond du menu.

## 2026-12-18 — Serveur 3D à la place du cube « Préserver » (dérogation .uasset)
Sauvegarde : `%TEMP%\lockdown_s4\bk_C3\L_Night1_3D_pre_rack.umap`. Scripts `srv1`–`srv6.py` (hors dépôt).
- **Import** de `lockdownAssetsFinal\06_Servers\server_rack.glb` dans `/Game/LOCKDOWN/Environment/Props/ServerRack` (12 maillages, environ 54 × 112 × 212 cm, origine au sol).
- **Placement** : 12 `StaticMeshActor` `Rack_0..11` rattachés à `Choix_Serveur` (rotation −90° pour que la face avant regarde le joueur), sans collision. Le cube `Body` du `BP_ChoiceSwitch` reste la cible de visée : sur cette instance il n'est plus dessiné (`render_in_main_pass` faux), mais garde sa collision. Un composant masqué (`hidden_in_game`) n'est pas touché par la visée : c'était la première version, qui cassait `choice_test1`.
- **Mise en page** : `Choix_B6` y 920 → 980, taille du texte 11 → 9 (les deux libellés ne se chevauchent presque plus). Le cube « Sacrifier B6 » reste provisoire (damier).
- **Essais** : `choice_test`, `choice_test1` (visée réelle du serveur), `b_test choice_timeout`, `modeA` : PASS. Capture : docs/captures/ui_choice.png.
- **Non vérifié** : la capture (SceneCapture) dessine encore le cube sous le serveur alors que le rendu du jeu devrait le masquer (à confirmer dans l'exe) ; hauteur du libellé au-dessus du rack ; échelle à l'oeil ; le rack lui-même est très sombre dans la scène.
- **Licence / crédit : inconnus.** Le zip (`server-rack.zip`) ne contient qu'un sous-dossier `source/` sans texte de licence ; auteur et licence du modèle sont à retrouver sur la page de téléchargement avant la livraison (crédit à ajouter au bilan et à `docs/credits_assets.md` si CC BY).

## 2026-12-18 (soir) — Crédits, consigne du mur, lumière d'aube (dérogation .uasset)
Sauvegardes : `%TEMP%\lockdown_s4\bk_D\` (WBP_Main3D, WBP_End, BP_ZoneLight). Scripts `d_guide.py`, `d_credits.py`, `d_dawn.py`, `d_test.py` (dans `tools/tests`).
- **Consigne du mur** : `GuideLine5` de `WBP_Main3D` ne parle plus du terminal : « Le mur se lit seulement : agissez sur les leviers et les talkies. »
- **Crédits.** Fiche Fab du serveur lue : *Server Rack*, Full Barrel Productions, **CC BY**. Fiche du bureau lue : *FREE 90s Stylized Office pack*, ilyagum, licence standard Fab (crédit facultatif). `docs/credits_assets.md` mis à jour (deux lignes, remarque sur le modèle TRUTH_319 non utilisé). Le texte de crédits du bilan est un littéral du nœud `SetText` de `WBP_End.Refresh` (le texte du designer est vide) : les deux crédits y sont ajoutés. Une première tentative sur le texte du designer a été annulée (sauvegarde restaurée).
- **Lumière d'aube.** `BP_ZoneLight.Refresh` : en phase 3 (aube), la couleur passe au blanc chaud (1,0 ; 0,82 ; 0,55) par un `SelectColor` placé avant `SetLightColor`, quelle que soit l'infection. Hors phase 3, couleur inchangée (blanc froid vers rouge). Hors-sujet : la phase 4 (fin) revient à la couleur d'infection, masquée par `WBP_End`.
- **Essais** : `d_test.py` (SCN `choice_dawnlight`) : à l'ouverture du choix, les six lumières sont à (255, 234, 196) sRGB : PASS. Régression : `modeA`, `b_test` passive : PASS.
- **Non fait / non vérifié** : le silence d'une seconde à l'aube (aucune ambiance en boucle n'est jouée, donc rien à couper), alerte à 10 s, clignotement de fin de verrou, son du relais ; rendu réel de la lumière d'aube ; lisibilité de la ligne de crédits plus longue (police 12, retour à la ligne à vérifier sur capture).
- **Paquet D** (`Desktop\Lockdown-Build-D`, 935 Mo, copie propre `%TEMP%\pkgcopy` avec le `.uproject` du dernier commit, cuisson en 78 s) : l'exe démarre et reste vivant 25 s. Six erreurs `D3D12 Failed to create pipeline state (80070057)` au démarrage, sans plantage : reproduites, cause non identifiée (processeur Intel i9, GPU non relevé dans le journal). Aucune partie jouée depuis cet exe par moi : la recette est à faire à la main avec `docs/recette_exe.md`.
- **README** réécrit pour le jeu en 3D (commandes, déroulement, fins, crédits).

## 2026-12-19 — Correctif : touches 1, 2, 3 pour répondre aux appels radio (dérogation .uasset)
Sauvegarde : `%TEMP%\lockdown_s4\bk_D\BP_FPPawn.uasset`. Script `d_keys.py` (dans `tools/tests`).
- **Cause.** Aucune liaison clavier n'existait : la spec 09 et l'intro promettaient « 1, 2, 3 répondent à l'appel », mais le pawn n'avait que Tab et Any Key (transmis au mur seulement en mode saisie). Depuis C7 (mur en lecture seule), les réponses n'étaient plus possibles du tout : impossible de relayer des signaux, donc pas de choix à l'aube.
- **Correctif.** `BP_FPPawn.AnswerCall(Choice)` : `GetGameMode` → cast `GM_Lockdown` → `ApplyChoice(Choice)` (le pawn ne décide rien, les règles restent dans le GameMode). Trois nœuds `InputKey` (1, 2, 3) de l'EventGraph l'appellent avec 1, 2, 3.
- **Essais.** `d_keytest.py` (PIE) : appel en attente, `AnswerCall(2)` → signaux 0 → 1, énergie −12, appel clos : PASS. `d_keychk.py` : les trois touches sont bien reliées. **Touche réelle** dans l'exe (paquet D reconstruit) : appui sur 2 pendant l'appel → énergie 90 → 78, « Signal reçu par le central », signaux 1/3 (capture `docs/captures/touches_123_corrige.jpg`).
- **Non testé** : touches 1 et 3 en réel (même chemin) ; touche pendant la saisie (Tab), où Any Key transmet aussi le chiffre au mur ; pavé numérique.

## 2026-12-19 — Correctifs : bilan contradictoire et consignes superposées (dérogation .uasset)
Sauvegardes : `%TEMP%\lockdown_s4\bk_D\` (WBP_End_pre_fix2, WBP_Main3D_pre_fix2, WBP_Hud). Scripts `d_fix2.py`, `d_hud.py`, `d_endtest.py` (dans `tools/tests`).
- **Bilan contradictoire.** Cause : `WBP_End.Refresh` choisissait le titre et les compteurs d'après les groupes évacués (statut 3), alors que `Dawn` et la spec 09 §4 comptent les survivants (statut différent de Mort) : une nuit passive donnait « SILENCE RADIO · 0 évacué · 5 perdus » sous le texte « Aube · 3 survivants sur 5 · ÉVACUATION ». Correctif : les deux `SelectInt` testent maintenant `Status ≠ 2` (Mort) ; la ligne devient « Survivants : N sur 5 » ; « Perdus » = 5 − N ; le titre « SILENCE RADIO » n'apparaît plus qu'à zéro survivant.
- **Consignes superposées.** `WBP_Main3D.StatusBanner` (« 1/3 · RETENEZ L'INFECTION… », reprise de l'objectif du HUD) est masqué (Collapsed). `WBP_Hud` : `ObjectiveText` déplacé en bas au centre (au-dessus des sous-titres, décalage −112) et `TimeText` en bas à droite, car en haut ils recouvraient l'en-tête du mur (« ÉNERGIE », « Aube dans »).
- **Essais.** `d_endtest.py` (propagation 0, nuit passive) : titre ÉVACUATION visible, « Survivants : 5 sur 5 », « Perdus : 0 ». `silence_test.py` (propagation 1) : titre SILENCE RADIO, « Survivants : 0 sur 5 », « Perdus : 5 ». Régression : `modeA`, `b_test` passive, `d_test` (lumière d'aube), `d_keytest` (touches) PASS. Exe (paquet D reconstruit) : capture `docs/captures/hud_corrige.jpg`, plus de texte superposé en vue du mur.
- **Non vérifié.** Le bandeau masqué ne contenait plus l'info « relève dans N s » : le HUD affiche toujours « AUBE DANS N s » mais pas le compte à rebours du verrou ; la lisibilité de l'objectif en bas à 720p sur d'autres résolutions ; le bilan en réel (seuls les textes ont été lus par script).

## 2026-12-18 (nuit) — Nuit complète jouée dans l'exe, audit, verrou 25 s (dérogation .uasset)
Audit : `docs/audit_nuit_complete.md`. Captures : `docs/captures/nuit_*.jpg`. Sauvegardes : `%TEMP%\lockdown_s4\bk_N\` (DT_Balance, WBP_Intro). Scripts ajoutés : `tools/tests/n_layout.py` (positions des acteurs), `n_sim.py` (Monte Carlo de politiques de joueur en PIE), `n_fix.py`, `n_fix2.py`.
- **Joué (exe, paquet D)** : quatre nuits. Talkie atteint, ordres G1/G2, appel relayé (touche 2), bilans Silence radio ×2 et Évacuation. Passif : défaite à 66-72 s, G2 perdu avant l'ouverture de B4.
- **Cause du défaut principal** : rien ne dit quelles portes fermer ; la simulation (6 parties par politique) donne 3,7 survivants sans verrou ou avec B2-B3 seul, 5,0 avec B2-B3 et B1-B5. L'énergie est juste (6 à 14 u restantes avec trois relais).
- **Correctifs** : `DT_Balance.DoorHoldSeconds` 20 → 25 (`data/DT_Balance.csv` et asset) : 6 parties sur 6 en 5/5, 3 signaux, 26 u restantes. `WBP_Intro.Body0` : « E verrouille sa porte 25 s… L'infection part de B2 : fermez d'abord B2-B3 et B1-B5. » (vérifié dans l'exe reconstruit, `nuit_intro_corrigee.jpg`).
- **Essais** : `modeA`, `lever_test` (attente 25/24 s), `d_keytest`, `silence_test`, `d_endtest`, `radio_test`, `b_test` (passive, early, choice_sac, choice_timeout), `d_test` : PASS. `a_test` : attente de `DoorHoldSeconds` mise à jour, non rejoué.
- **Non vérifié** : les 3 signaux et le choix de l'aube dans l'exe (pilotage de la caméra trop imprécis) ; effet réel du verrou 25 s en jeu à la main ; sons. Une première série de simulation était faussée par mon harnais (verrous rebasculés chaque seconde) : écartée.
- **Non corrigé (décisions à prendre)** : le disjoncteur ressemble à un levier de porte et ne fait rien ; la nuit finit à ≈ 50 s pour un bon joueur (aube anticipée), donc les phases 45-120 s et le choix de l'aube sont rares ; plaque du talkie masquée par le bureau.

## 2026-12-18 (nuit, suite) — Disjoncteur retiré, plaque du talkie relevée (dérogation .uasset)
Sauvegarde : `%TEMP%\lockdown_s4\bk_N\L_Night1_3D.umap`. Scripts `n_probe.py`, `n_dump.py`, `n_fix3.py` (dans `tools/tests`).
- **L_Night1_3D** : acteur `Disjoncteur` supprimé (levier jaune sans effet, pris pour un levier de porte). `Label` de `Radio_G1` et `Radio_G2` : position relative (0, −10, 44) → (0, −45, 95), pour sortir de derrière l'écran du bureau. La taille de texte n'a pas changé (la propriété ne se relit pas à 7).
- **Message d'énergie** : relu, les refus existent déjà (ordre : « Énergie insuffisante pour transmettre. » ; levier : « REFUSÉ - Énergie insuffisante »). Pas de message permanent à 0 u : non ajouté (graphes à modifier, risque).
- **Essais** : `modeA`, `radio_test`, `lever_test`, `d_keytest`, `silence_test`, `b_test` (passive, early, choice_sac, choice_timeout) : PASS. Exe reconstruit : plus de disjoncteur au mur ouest, plaque « RADIO G2 · B4 FERMÉE » lisible au-dessus du bureau (`docs/captures/nuit_plaque_talkie_haute.jpg`).
- **Non vérifié** : lisibilité de la plaque de près (le texte « E : GUIDER… CHANCE n % » en seconde ligne sort du cadre vu d'à côté du bureau) ; rouge sur rouge en zone infectée ; tests anciens qui citent le disjoncteur (`j3_test`, non rejoué).

## 2026-12-18 (nuit, fin) — Fin anticipée conditionnée (dérogation .uasset)
Sauvegarde : `%TEMP%\lockdown_s4\bk_N\GM_Lockdown_pre_early.uasset`. Scripts `n_early.py`, `n_pins.py` (dans `tools/tests`), `b_test.py` modifié.
- **Cause.** `GM.CheckEarlyEnd` appelait `Dawn` dès qu'aucun groupe n'était vivant ou en marche : un bon joueur finissait à 48-56 s, les appels de 63 à 126 s et l'aube n'étaient jamais joués.
- **Correctif.** La condition du `Branch` devient (ancienne condition) ET (les deux groupes morts OU `RelayCount` ≥ `RequiredSignals`), d'après `Status` de `Group` et `SecondGroup` (2 = mort).
- **Essais (PIE)** : `b_test early` (évacués, 0 signal) : fin à 120 s, ÉVACUATION ; nouveau `b_test early3` (3 signaux, évacuation) : choix ouvert à 48 s, phase 3, 30 s de compte à rebours ; `passive`, `choice_sac`, `choice_timeout`, `modeA`, `radio_test`, `d_keytest`, `silence_test`, `d_endtest`, `lever_test`, `d_test` : PASS.
- **Non vérifié** : dans l'exe ; en simulation complète (`n_sim.py` n'a pas été rejoué) ; que la nuit ne devienne pas ennuyeuse quand l'énergie est épuisée et qu'il reste 60 s sans action possible (à jouer).

## 2026-12-18 (nuit, fin) — Simulation complète rejouée avec la nouvelle fin anticipée
`tools/tests/n_sim.py` (politiques `bon_joueur` et `bon_joueur_sacrifie` ajoutées), 6 parties par politique, équilibrage actuel (verrou 25 s). Sortie brute : `docs/captures/sim_nuit_complete_fin.txt`.
- Passif : 0,5 survivant sur 5 (5 défaites sur 6). Ordres dès 46 s sans verrou : 4,2. B2-B3 + B1-B5 : 5,0. Avec réponses aux appels : 5,0. `bon_joueur` (deux verrous jusqu'à 50 s, 3 relais, ordres dès 46 s) : 5 survivants sur 5 en 6 parties sur 6, énergie restante 26 à 34 u.
- Avec 3 signaux, le choix de l'aube s'ouvre à 48-50 s (fin anticipée conforme) ; sans eux, les parties réussies vont à 120 s.
- **Limite.** Le script s'arrête dès `Finished`, qui est vrai pendant le choix ouvert : les fins Serveur sauvé et B6 sacrifié ne sont pas mesurées ici (testées par `b_test`). Échantillon de 6 : ± 1 survivant. Aucune partie jouée à la main avec ce changement.

## 2026-12-18 (nuit, fin) — Point 2 : simulation de l'énergie de départ (aucune valeur modifiée)
`tools/tests/n_sim.py` (variable `START`, politique `moyen`), 10 parties par cas, verrou 25 s, fin anticipée conditionnée. Le « bon joueur » ferme B2-B3 et B1-B5 jusqu'à 50 s et répond à tous les appels ; le « moyen » ferme les mêmes portes une fois (jusqu'à 26 s).
| `StartEnergy` | Énergie restante (plan complet) | Signaux | Survivants (moy. sur 5) |
|---|---|---|---|
| 100 | 26-34 u | 3 | 5,0 (bon et moyen) |
| 75 | 1-9 u | 3 | 5,0 |
| 70 | 4 u | 3 | 5,0 |
| 65 | 3 u | **2** | 5,0 (le 3e relais est refusé : pas de choix de l'aube) |
| 60 | 1 u | 2 | 2 à 5 (≈ moitié des parties à 2) |
Le plan complet coûte environ 66-74 u. Sous 70 u, le joueur doit renoncer à un signal ; sous 65 u, il perd un groupe. Le levier qui fait gagner reste la connaissance des portes (B2-B3 seul : 2,8 à 3,4 survivants), pas l'énergie.
- **Limites.** Le script suit un plan parfait : un humain perd de l'énergie en ordres refusés et en erreurs de verrou. Les valeurs entre 65 et 75 u sont à départager par test humain. Décision non prise : `DT_Balance.StartEnergy` reste à 100.

## 2026-12-18 (nuit, fin) — Point 3 : plus de temps mort sans énergie (dérogation .uasset)
Sauvegarde : `bk_N\GM_Lockdown_pre_energy_end.uasset`. Script `tools/tests/n_early2.py`.
- **Changement.** `GM.CheckEarlyEnd` : ancienne condition ET (tous morts OU signaux ≥ requis OU `Energy` < `RelayCost`). Une fois les groupes évacués ou morts, si l'énergie ne permet plus un relais, la nuit se termine sans attendre 120 s.
- **Test.** Nouveau `b_test early_low` (`StartEnergy` = 10, ordres dès 46 s) : fin à 48 s, ÉVACUATION, énergie 4 u : PASS. Rejoués : `early`, `early3`, `passive`, `choice_sac`, `choice_timeout`, `modeA`, `radio_test`, `d_keytest`, `silence_test`, `d_endtest`, `lever_test`, `d_test` : PASS.
- **Exe** reconstruit (22:40) ; lancé, menu affiché : `docs/captures/nuit_build_fin_anticipee_menu.jpg`. Aucune nuit jouée à la main dans cette version.
- **Limite connue.** Un choix « Réserve » d'un appel tardif peut rendre de l'énergie ; avec moins de 12 u et les groupes évacués, la nuit se termine avant. Non mesuré.
- **Point 4 (message permanent d'énergie épuisée) : non fait.** Chaque action refusée affiche déjà « Énergie insuffisante… » (levier, radio, sortie) ; un message permanent écrirait dans `RadioMessage` et risquerait d'écraser un appel. Avec le point 3, le temps mort disparaît. À rouvrir si un testeur ne comprend pas pourquoi rien ne se passe.

## 2026-12-19 — Essai en débutant : plaque B6 renommée, propagation 0,10 → 0,08
Rapport : `docs/essai_debutant.md` (captures `essai_01…11`). Sauvegardes : `bk_N\BP_ChoiceSwitch_pre_label.uasset`, `bk_N\DT_Balance_pre_spread.uasset`. Scripts `n_label.py`, `n_spread.py` (`save_loaded_asset(b,False)` : sans le `False`, rien n'est écrit).
- **Plaque.** « DISJONCTEUR B6 · commande de l'aube » (étiquette du commutateur de choix, pas un reste de l'acteur retiré) devient « SACRIFICE B6 · commande de l'aube ». Vu dans l'exe : essai_11.
- **Propagation.** Dans l'exe, un joueur qui ne réagit pas a perdu G2 à 28 s puis G1 à 40 s. Simulation (10 parties, politique passive, 1ʳᵉ mort) : 0,10 → médiane 57 s, survivants 0,2 ; **0,08 → médiane 69 s, 0,8** ; 0,06 → médiane ≈ 95 s, 2,3. « Ordres seuls » : 3,7 / **4,7** / 5,0. Plan « moyen » : 5,0 aux trois valeurs. Choix 0,08 : un peu plus de temps au début sans supprimer le besoin de verrouiller (à 0,06 les ordres seuls suffisent).
- **Tests PIE** : modeA, radio_test, d_keytest, silence_test, d_endtest, lever_test, choice_test, d_test ; b_test passive, early, early_low, early3, choice_sac, choice_timeout, relay : PASS. Exe reconstruit.
- **Non vérifié** : aucun joueur humain ; 10 parties par cas (± 1 survivant) ; le décalage du premier appel (0 s) n'est pas modifié.

## 2026-12-19 — Bilan : compteurs honnêtes (À B4 / Dans l'aile / Perdus)
Sauvegardes : `bk_N\GM_Lockdown_pre_bilan.uasset`, `bk_N\WBP_End_pre_bilan.uasset`. Scripts `n_bilan.py`, `n_end_fix.py`. Recette de Codex : `docs/recette_avant_gel.md` §1.
- **Constat.** Le bilan comptait comme « survivants » tous les groupes non morts et l'épilogue disait « la relève prend en charge les survivants à B4 », même si personne n'avait quitté l'aile. Vu dans l'exe (3 sur 5 sans aucun ordre).
- **Correctifs.** (1) Épilogue du `GM` (`ChooseEnding`) : « La relève arrive à l'aube et prend en charge les survivants. » (2) `WBP_End` : « À B4 : X · Dans l'aile : Y » (X = tailles des groupes Evacuated, Y = vivants − X), « Perdus : Z », et titre « ÉVACUATION MANQUÉE » si X = 0 (sans écraser « SERVEUR SAUVÉ » ni « B6 SACRIFIÉ »).
- **Tests PIE** (`b_test` lit le widget) : `passive` (B06) → « ÉVACUATION MANQUÉE · À B4 : 0 · Dans l'aile : 5 · Perdus : 0 » ; `early_g1` (B02) → « ÉVACUATION · 2 · 3 · 0 » ; `early` (B03) → « 5 · 0 · 0 » ; `d_endtest` (B04, perte totale) PASS ; autres scénarios et régressions PASS. **Non testés** : B01 (G1 mort, G2 vivant) et B05 (trajet en cours à l'aube).
- **Exe** reconstruit ; partie guidée sans action : capture `docs/captures/bilan_evacuation_manquee.jpg`.
- **À noter.** Dans cette partie sans aucune action, les 5 personnes sont restées vivantes (départ guidé : B2-B3 verrouillée, propagation 0,08). Un joueur inactif n'est donc pas puni, il est seulement « manqué ». Une partie, non une mesure ; à vérifier en simulation (la politique `passif` de `n_sim.py` n'utilise pas le départ guidé). Restent aussi incohérents sous le titre « MANQUÉE » : la ligne « Aube · 5 survivants sur 5 » et le préfixe « ÉVACUATION · » de l'épilogue.

## 2026-12-19 — Joueur inactif : 30 parties simulées (départ guidé, propagation 0,08)
`n_sim.py` (`BeginShift(True)`, donc B2-B3 verrouillée au départ), politique `passif`, 30 parties. Sortie : `docs/captures/sim_passif_30_depart_guide.txt`.
- Survivants à l'aube : 0 dans 17 parties (57 %), 2 dans 7, 3 dans 3, **5 dans 3 (10 %)** ; moyenne 1,3. Première mort : médiane ≈ 60 s (38 s à 120 s) ; aucune mort dans 3 parties sur 30.
- **Conclusion.** La partie de l'exe où les 5 sont restés vivants sans action était un cas sur dix, pas la règle. Un joueur inactif perd tout dans plus d'une partie sur deux. Aucun réglage modifié.
- **Limite.** Les survivants comptés ici sont les « non morts » à l'aube ; ils restent dans l'aile (À B4 : 0), donc le bilan affiche « ÉVACUATION MANQUÉE ». 30 parties : ± 9 points sur les pourcentages.

## 2026-12-19 — Guidage court en B1 et B2 (six repères, partie guidée seulement)
Source : `docs/guidage_avant_gel.csv`, `docs/recette_avant_gel.md` §2. Sauvegardes : `bk_N\GS_Lockdown_pre_guide.uasset`, `GM_Lockdown_pre_guide.uasset`, `L_Night1_3D_pre_guide.umap`. Scripts `n_guide1.py` (GS + GM), `n_guide2.py` (acteur), `n_guide3.py` (placement), test `guide_test.py`.
- **GS** : variable `GuidedRun` (Boolean). **GM.BeginShift** l'écrit avec le paramètre `Guided`.
- **Nouveau `BP_GuideMarker`** : un `TextRender` (`Label`), variable `Mode` (0 départ, 1 conduit, 2 renouvellement B2–B3, 3 retour aux radios). Il se lie à `GS.OnStateChanged` et met sa visibilité à jour ; il ne décide rien et n'utilise pas le Tick.
- **Conditions** (toutes : guidé, nuit commencée, non terminée) : mode 0 = Phase 1, B2–B3 verrouillée, B1–B5 non ; mode 1 = Phase 1, B1–B5 non verrouillée ; mode 2 = Phase 1, B1–B5 verrouillée, B2–B3 expirée, B1–B2 ouverte ; mode 3 = Phase 2 (B4 ouverte), un groupe encore Alive, B1–B2 ouverte.
- **Placement** : les six coordonnées du CSV ; flèches à plat (`pitch 90`), lisibles dans le sens de la direction.
- **Test `guide_test`** (PIE, propagation 0) : départ → plaque + flèche conduit seules ; après verrou B1–B5 → tout masqué ; B2–B3 expirée (25 s) → les deux flèches du levier G1 ; B4 ouverte (45 s) → les deux flèches « RADIOS » ; B1–B2 verrouillée → flèches retirées ; mode libre → rien. PASS. Régressions (modeA, radio, keys, silence, d_endtest, choice, lever, b_test ×8, d_test) PASS.
- **Exe** reconstruit. Captures : `docs/captures/guidage_01_fleche_conduit.jpg`, `guidage_02_plaque_depart.jpg`. Le tiret demi-cadratin « – » s'affichait en carré (police du `TextRender`) : remplacé par « - » dans la plaque.
- **Non vérifié** : les critères du test de Codex (verrou B1–B5 avant 20 s ; talkie dans les 10 s après l'ouverture de B4) avec un joueur ; les flèches des modes 2 et 3 dans l'exe (seuls le mode 0 et la flèche conduit ont été vus) ; la lisibilité à 720p avec effets réduits ; sans repère de couleur. La flèche au sol se lit de biais : à confirmer par un testeur. Le texte « Surveillez les verrous · B4 bientôt ouverte » n'est pas implémenté (la ligne d'objectif existante n'a pas été modifiée).

## 2026-12-19 — Retour aux radios à hauteur de regard et message B1–B2 verrouillée
Suite au second contrôle du paquet D (`docs/recette_avant_gel.md`). Scripts : `tools/tests/n_guide4a.py` (retire les `Guide_*` du niveau), `n_guide4b.py` (`BP_GuideMarker` modifié en place), `n_guide4c.py` (placement), test `guide_test.py` mis à jour.
- **Plaques (mode 3, même condition que les flèches : guidé, B4 ouverte, un groupe Alive, B1–B2 ouverte).** `Guide_Plaque_radios_B2` « B1 · RADIOS » à (1310, 600, 175), face à la porte B1–B2 côté B2, orientée +X (lisible en arrivant d'est). `Guide_Rappel_radios_B1` « « RADIOS / au fond, à gauche » à (1030, 600, 175), visible en entrant dans B1 depuis B2, le bureau radio étant à (115, 800). Les deux flèches au sol restent en place.
- **Message (mode 4).** `Guide_Message_B1B2_verrouillee` « Passage vers B1 verrouillé · / Attendez sa réouverture. » à (1310, 600, 175). Condition : guidé, nuit en cours, Phase 2 (B4 ouverte), un groupe Alive, `LockedB12` vrai, `PlayerZoneId` = 2. Le marqueur se lie aussi à `OnPlayerZoneChanged` (nouvel événement `ZoneChanged`). À l'expiration du verrou, `OnStateChanged` rétablit plaques et flèches si un groupe attend encore.
- **Test PIE `guide_test`** : départ, verrou B1–B5, renouvellement B2–B3, B4 ouverte (flèches + plaques), B1–B2 verrouillée avec le joueur en B1 (tout masqué), en B2 (message seul), en B3 (rien), puis réouverture (guidage rétabli, message retiré). PASS à propagation 0 ; à 0,08, PASS 3 fois sur 4 (un dépassement de délai quand les deux groupes meurent avant l'étape 8, comportement attendu). Mode libre : aucun repère. `d_test`, `hud_lines_test`, `b_test` PASS.
- **Remarque.** Le premier essai de `n_guide4b` (suppression puis recréation de l'asset) a échoué : l'asset reste référencé. Le script travaille donc sur l'asset existant et nettoie ses graphes `Refresh` et `EventGraph`.

## 2026-12-19 — HUD : deux lignes de statut G1 et G2
- `WBP_Hud` : deux `TextBlock` (`G1Line`, `G2Line`), mis à jour dans `Refresh` (déjà lié à `OnStateChanged`, sans Tick) depuis les statuts du GameState : « Attend · B4 fermée » (Phase 1), « Attend un ordre » (Phase ≥ 2), « En route vers B4 » (Moving), « À B4 · arrivée confirmée » (Evacuated), « Contact perdu » (Dead), avec l'effectif (« G1 · 2 pers. »). Scripts `hud5.py`, `hud6.py` ; test `hud_lines_test.py` (PASS ; un essai a échoué sur un refus aléatoire de l'ordre, le suivant PASS).
- Placement : en haut à gauche, les lignes chevauchaient le titre du mur (capture `hud_lignes_G1_G2_chevauchement.jpg`) ; en bas à gauche à y = −76/−48, elles chevauchaient le sous-titre (`..._sous_titre.jpg`) ; position retenue : bas à gauche, y = −124/−96 (`hud_lignes_G1_G2.jpg`, vérifiée dans l'exe à 1280×720).
- **Non fait** : libellé « Refus · Réessayez au prochain pas » (le refus reste dans le sous-titre radio) ; pas de vérification pendant un appel entrant ni quand le joueur regarde ailleurs (le HUD est en viewport, donc fixe).

## 2026-12-21 · Décor extérieur du menu
- `L_MainMenu` : cour de service devant le sas B4 ([spec 20](specs/20_menu_exterieur.md)). Aucun Blueprint ni widget modifié.
- Vérifié : capture à 720p en éditeur ; PIE : `Camera_Menu` active, un seul `WBP_MainMenu`.
- Non vérifié : rendu avec le menu par-dessus, mouvement de la pluie et son à l'oreille, 920 × 518, paquet.
- Sauvegarde de la carte vide d'origine : `%TEMP%\lockdown_s4\backup_exterior`.

## 2026-12-21 · Bilan : textes d'issue fondés sur les arrivées à B4
Script `tools/author/end_step26a.py` (`WBP_End.Refresh` seul ; GM et GS inchangés). Sauvegarde : `%TEMP%\lockdown_bak_26\WBP_End.uasset`.
- **Constat.** Reproduit par `end_texts_test.py` : « Aube · 5 survivants sur 5 » sous « ÉVACUATION MANQUÉE » ; « Aube atteinte : oui » après 2 s de nuit, car `Dawn` remet toujours `Remaining` à 0.
- **Résultat.** Personne à B4 : « Aucun survivant n'a rejoint B4 ». Sinon : « N survivants sur 5 ont rejoint B4 ». Les textes de la fin directe 5 sur 5 et de la perte totale sont inchangés.
- **Épilogue.** Personne à B4 : conseil pour le prochain essai. Sinon : la relève prend en charge les survivants arrivés à B4. Les fins « serveur sauvé » et « B6 sacrifié » gardent leur épilogue.
- **Aube.** « Aube atteinte : oui » exige aussi un temps écoulé ≥ `NightLengthSeconds` − 0,5.
- **Partagé avec `Night1`** en 3D : `WBP_End` sert aux deux nuits.
- **Tests PIE** : `end_texts_test.py` (miss, g1, g2, early, all, dead), `b_test` (passive, early, early_g1, choice_sac, choice_timeout), `explo_test17` (explo, night1), `explo_test18`, `menu25_test` SC=night : PASS.
- **Tests périmés** : `d_endtest.py` et `silence_test.py` exigent 7 leviers, la carte en a 8. PASS sur une copie temporaire à 8 ; les fichiers du dépôt ne sont pas modifiés.
- **Nouveau** : `tools/tests/run_par.ps1` lance plusieurs tests en parallèle (17 essais en 65 s).
- **Non vérifié** : rendu à l'écran (retour à la ligne à 920 × 518), paquet. Exploration-12 ne contient pas ce changement.

## 2026-12-21 · Trajet B4 → cour de service et décor de l'épilogue
- **Trajet** ([spec 22](specs/22_trajet_b4_cour.md)) : mur nord de B4 ouvert, passage sous auvent importé, cour, plaques, lumières. Scripts `exit_step1.py` à `exit_step3.py`.
- **Crédit** reisskerr (CC BY 4.0) ajouté à `WBP_MainMenu` et `WBP_End` (`exit_step27.py`).
- **Épilogue** ([spec 21](specs/21_epilogue_releve.md)) : décor de l'étape 1 posé à (12000, 1200, 0), lumières éteintes, sans Blueprint (`epi_step1.py`).
- **Sauvegardes** : `%TEMP%\lockdown_bak_27` (carte avant chaque étape, `WBP_MainMenu`, `WBP_End`).
- **Tests PIE PASS** : `exit_walk_test` (explo, night1), `explo_test17` (explo), `explo_test18`, `explo_test20`, `b_test` (passive, early, early_g1, choice_sac), `end_texts_test` (all, miss, g1, dead), `menu25_test` (menu, night), `survivor_quinn_test`. Hors PIE : `court_test`.
- **Tests périmés** : `guide_test` et `choice_test` échouent tels quels, car le profil par défaut est `Night1_Explo` (et `choice_test`, `lever_test` attendent 7 leviers au lieu de 8). PASS sur copies temporaires adaptées ; fichiers du dépôt non modifiés.
- **Non vérifié** : paquet, HUD par-dessus les plaques, fluidité, manette. Pas de son dans la cour.

## 2026-12-21 · Épilogue jouable, civils et plaques
- **Changement de cap.** Le plan fixe de la [spec 21](specs/21_epilogue_releve.md) est abandonné : le joueur rejoint la cour à pied, retrouve les personnes évacuées, puis le bilan s'ouvre.
- **Blueprints** : `GM_Lockdown`, `GS_Lockdown`, `PC_Lockdown`, `WBP_Hud`, `WBP_End`, `BP_ExitPanel`, `BP_Survivor` ; nouveaux `BP_SeqZone`, `BP_Rescued`, `WBP_Sequence`. Scripts `seq_step1` à `9`, `civ_step1` à `4`, `aff_step1` à `3`.
- **Carte** : cinq civils à la place des mannequins, coin d'hôpital en B4, plaques en tôle, pupitre du sas (`exit_step3.py`, `exit_step4.py`).
- **Bilan** : « Aube atteinte » lit l'heure réelle de fin (`GM.NightEnd`) ; la marche ne compte pas. Le focus revient sur « Rejouer ».
- **Échecs rencontrés, dus aux tests** : `explo_test17`, `explo_test18`, `end_texts_test` (g1, g2, early, all) et `b_test` (early, early_g1) attendaient le bilan tout de suite ; ils passent maintenant par la cour. `seq_epi_test` C=g2 en jeu supposait une fin à l'aube, or la nuit finit avant si G1 est mort ; le test compare maintenant l'heure réelle.
- **Plantage par moments à la fermeture de l'éditeur, après PASS** (code 3 ou -1073741819). Cause non établie ; les assets enregistrés se rechargent.
- `LK_Epilogue` (12000, 1200, 0) ne sert plus et reste dans la carte en attendant l'accord du propriétaire.

## 2026-12-21 · Prologue : sentier, interphone, couloir
- **Ajout** ([spec 23](specs/23_prologue_foret.md)) : sentier de 237 m, cour B1 reculée, porte, couloir d'hôpital, briefing au poste. Scripts `seq_step10` à `16`, `pro_step1.py`, `pro_step2.py`, `glb_foret.py`.
- **Report** : 102 fichiers copiés depuis la copie d'essai, dont 7 remplacés (`BP_FPPawn`, `GI_Lockdown`, `GM_Lockdown`, `PC_Lockdown`, `L_Night1_3D`, `WBP_End`, `WBP_MainMenu`), originaux sauvegardés hors dépôt. Environ 370 Mo, surtout des textures. `HospitalCorridor` pèse 406 Mo en tout ; la plus grosse texture fait 45 Mo.
- **Choix** : sentier joué une fois par session de jeu ; « Rejouer » revient au briefing.
- **Tests PIE sur le vrai projet, PASS** : `seq_pro_test` (4 cas), `court_test`, `seq_epi_test` (5 cas), `exit_walk_test` (explo, night1), `explo_test17` (explo, night1), `explo_test18`, `explo_test20`, `menu25_test` (menu, night), `survivor_quinn_test`, `b_test` (8 cas), `end_texts_test` (6 cas).
- **Parcours complet** (`seq_epi_test` C=all PARCOURS=1), PASS : sentier 59,0 s, radio à 55,9 s, briefing à 70,4 s de jeu, nuit, marche finale 7,2 s, bilan 5 / 0 / 0, « Rejouer ». Pendant la nuit, le test appelle les fonctions du GameMode : il ne marche pas d'une zone à l'autre.
- **En jeu** (`-game`, 920 × 518, hors écran) : `pro_game`, `seq_epi_test` C=all et `hud_tour` PASS ; 78 à 268 images/s relevées, la plus basse avec trois instances en parallèle.
- **Corrigé en route** : herbes affichées avec le matériau par défaut ; seconde lumière directionnelle sans effet, remplacée par des ombres adoucies ; `court_test` périmé par la nouvelle géométrie.
- **Outils** : scripts portés dans `tools/`, lanceurs utilisables depuis ce dossier ([README](../tools/README.md)). Vérifiés depuis `tools/` : `court_test`, `seq_pro_test` C=walk (58,9 s ; 70,3 s), `seq_pro_test` C=direct, `seq_epi_test` (miss ; all avec PARCOURS=1), `menu25_test` SC=night, `end_texts_test` (6 cas), `cred_game` ; `pro_step2`, `exit_step3` et `exit_step4` sur la copie, sans sauvegarde.
- **Damier en B1** (`Choix_Serveur`, `Choix_B6`) : cubes de `BP_ChoiceSwitch` avec le matériau par défaut du moteur (`WorldGridMaterial`). Identique dans la carte du commit `57610ae`, donc antérieur à ce travail. Le cube du serveur devait être invisible (`render_in_main_pass` faux, entrée du 2026-12-18) ; il est de nouveau dessiné. Non corrigé.
- **Restes de l'ancien style** : textes flottants en B1, B5/B6 et sur les panneaux G1/G2 (remplacés ensuite, voir l'entrée suivante). G1 et G2 ne se distinguent plus par la couleur.
- **Non vérifié** : paquet, manette, nuit complète jouée par une personne. Pas d'ambiance sonore en forêt.

## 2026-12-21 · Plaques à la place des textes flottants
- **Blueprints** (`plq_bp.py`) : `BP_RescuePoint`, `BP_ExitCounter`, `BP_RadioHandset`, `BP_ChoiceSwitch`, `BP_Pickup` et `BP_DoorLever` reçoivent une tôle, des bords, des vis et des supports, sans collision. Le composant `Label`, ses chaînes et sa logique ne changent pas ; seuls sa taille, son matériau et sa place sont réglés.
- **Carte** (`plq_carte.py`, sauvegarde par `plq_save.py`) : étiquettes des 18 acteurs alignées ; enseigne « SALLE SERVEURS · B6 » suspendue à la porte B5–B6 ; ancien texte `Repere_B6_Plaque` masqué, pas supprimé.
- **Report** : 7 fichiers (6 Blueprints et `L_Night1_3D`), originaux sauvegardés hors dépôt.
- **Tests sur le vrai projet, PASS** : `plaques_test`, `suite.ps1` 1 à 4, `explo_test13`, `explo_test4`, `seq_epi_test` C=all PARCOURS=1 (5 / 0 / 0, marche 7,2 s) ; en jeu à 920 × 518, `hud_tour` et `plaques_tour`, captures relues : `docs/captures/plaques_920_*.png`.
- **Échec isolé non expliqué** : `exit_walk_test` S=night1 a échoué une fois sur la copie (joueur arrêté au-delà du sas reverrouillé), puis a réussi à chaque nouvel essai, avec et sans plaques.
- **Test périmé** : `explo_test2` échoue à l'identique avant et après les plaques (la batterie visée n'est pas ramassée). Non corrigé.
- **Limites** : de près, l'invite « E · … » recouvre une partie de la plaque des leviers et des panneaux G1/G2, comme avec les anciens textes ; les plaques des batteries sont teintées en vert par leur voyant ; le dos de l'enseigne B6 est vierge.
- **Non remplacés** : `AideMurale` (masquée en Exploration) et `Nom_B1` à `Nom_B6`, au plafond.

## 2026-12-22 · Bloc d'état du HUD
- **Demande du propriétaire** : améliorer l'affichage du temps, des sauvés et de la réserve.
- **`WBP_Hud`** (`etat_step1.py`) : textes alignés à gauche, filet vert, cadre élargi, trois jauges (`NightBar`, `SavedBar`, `EnergyBar`) mises à jour dans `Refresh`, sans Tick. Chaînes et règles inchangées ; valeurs lues dans `NightLengthSeconds` et `MaxEnergy`.
- **Night1** : seule la jauge de nuit s'ajoute et le chrono passe à gauche ; les lignes G1/G2 gardent leur place.
- **Tests PASS**, copie puis vrai projet : `explo_test13`, `explo_test14`, `explo_test17` (explo, night1), `explo_test18`, `explo_test20`, `hud_layout_test`, `b_test` (early, choice_sac), `menu25_test` SC=night, `seq_pro_test` C=direct, `seq_epi_test` C=all PARCOURS=1. Captures : `etat_tour.py`, `docs/captures/etat_920_*.png`.
- **Contrôlé à l'écran** à 920 × 518. **Non vérifié** : grand écran (1920 × 1080 : disposition calculée seulement, la capture demandée est sortie plus petite), paquet.
- **Essai des infectés** : sur la copie seulement, en attente de l'accord du propriétaire.

## 2026-12-22 · Pupitres du choix final en B1
- **`BP_ChoiceSwitch`** (`pup_bp.py`) : le cube en damier devient un pupitre (caisson d'acier, dessus incliné et façade en tôle, bouton, voyant). `Refresh`, `Interact` et les chaînes ne changent pas. Une boîte de visée `Cible` garde à peu près le volume de l'ancien cube.
- **Carte** (`pup_carte.py`, sauvegarde avec `EXIT_SAVE=1`) : bouton vert pour le serveur, rouge pour B6 ; baie de serveur déplacée entre les deux pupitres, avec un bloc invisible (`Baie_Limite`) ; plaques derrière les boutons, sous le bandeau « CHOIX FINAL ».
- **Report** : 2 fichiers, originaux sauvegardés hors dépôt ; carte refaite à partir de celle du vrai projet, sans les infectés de l'essai.
- **Tests sur le vrai projet, PASS** : `choice_test` et `choice_test1` (appui réel sur chaque bouton ; copies temporaires adaptées à `Night1` et à 8 leviers), `plaques_test`, `suite.ps1` 1 à 4, `seq_epi_test` C=all PARCOURS=1, `hud_tour`, `pup_tour`. Captures : `docs/captures/pupitres_920_*.png`.
- **À vérifier** : aucun disque d'archive n'est posé dans la carte ; en Exploration, les 3 signaux qui ouvrent ce choix risquent d'être rares.
- **Infectés, essai sur la copie** : ajout d'une lueur pâle limitée à eux et d'une apparition en fondu de 2,5 s. Toujours pas dans le vrai projet.

## 2026-12-22 · Infectés dans le vrai projet
- **Demande du propriétaire** : « oui mets les infectés dans le vrai projet avec le râle ». Comportement et montage : [spec 08](specs/08_objets_ambiance.md), section `BP_Infecte`.
- **Report** : 15 fichiers, 9 Mo (`L_Night1_3D`, `BP_Infecte` et `LOCKDOWN/Characters/Infectes/`). Seule la carte existait déjà ; elle a été refaite à partir de celle du vrai projet et l'originale est sauvegardée hors dépôt.
- **Tests sur le vrai projet, PASS** : `inf_test` (sans et avec `SON=1`), `plaques_test`, `explo_test13`, `explo_test4`, `choice_test` et `choice_test1` (copies temporaires adaptées), `seq_epi_test` C=all PARCOURS=1, les 33 cas de `suite.ps1` 1 à 4 ; en jeu à 920 × 518 : `inf_tour2`, `inf_tour3`, `hud_tour`. Captures relues : `docs/captures/infectes_920_*.png`.
- **Foyer de B2** : cet infecté a un seuil de 1, il est donc visible dès le début de la nuit. Les six autres attendent le niveau 3.
- **Non vérifié** : le râle n'a jamais été écouté (seule sa lecture est testée) ; paquet Windows ; effet sur la fluidité non mesuré.
- **Outils** : scripts `inf_*` portés dans `tools/` ; `inf_test` ajouté à `suite.ps1 4`.

## 2026-12-22 · Plan de l'aile dans le HUD
- **Demande du propriétaire** : un petit plan en bas à gauche ; essai sur la copie, puis « oui mets le plan dans le vrai projet ». Détail : [spec 24](specs/24_plan_aile_hud.md).
- **Blueprints** : `GS_Lockdown` (`ObjectiveZoneId`), `GM_Lockdown` (`SetPhase`, `UpdateArrived`), `WBP_Hud` (`PlanExplo`, `Refresh`, `OnZoneChanged`). Scripts `plan_step1.py` et `plan_step2.py`. Carte, mode A et menu non modifiés.
- **Report** : 3 fichiers, originaux sauvegardés hors dépôt.
- **Tests sur le vrai projet, PASS** : `plan_test` (G1, G2), `hud_layout_test` (contrôle aussi le plan), `plan_tour`, `hud_tour`, `inf_test`, `plaques_test`, `choice_test` et `choice_test1` (copies temporaires adaptées), `explo_test4`, `explo_test13`, `explo_test14`, `seq_epi_test` C=all PARCOURS=1, et 32 des 33 cas de `suite.ps1` 1 à 4. Captures relues : `docs/captures/plan_920_*.png`.
- **`explo_test20` échoue par moments** (3 fois sur 7 sur le vrai projet), étape « panneau après mise en service ». Même résultat avec et sans le plan : la fiche du sas affiche « EN SERVICE / Activé » quand on vise la commande déjà activée, alors que le test attend qu'elle soit cachée ; il ne passe que s'il lit l'écran avant son apparition. **Corrigé ensuite** : le propriétaire garde la fiche ; le test attend 0,4 s et exige « EN SERVICE ». 14 essais sur 14 PASS sur le vrai projet. Aucun asset modifié.
- **Non vérifié** : paquet Windows, fenêtre étroite (disposition calculée, sans capture).

## 2026-12-22 · Partie complète jouée à l'écran
- **`jouer.ps1`** : partie jouée à pied par script, du menu au bilan, à 1600 × 900 avec le son. PASS en 102 s (sentier accéléré 2,5 fois) : appel radio, interphone, briefing, infecté de B2 et râle en lecture, batterie, sas, G1, G2, cour, bilan 5 / 0 / 0.
- **Vu à l'écran** : le schéma du briefing place B6 B5 B4 en haut, alors que le plan du HUD place B1 B2 B3 en haut. À trancher par le propriétaire.

## 2026-12-22 · Message du panneau et marche de 30 s
- **Retour du propriétaire en jouant** : il ne savait pas quoi faire devant le panneau de G1, et la marche du début était trop longue.
- **Message** (`GM.UpdateFocusPrompt`, `msg_step1.py`) : « Sas hors tension : alimentez-le d'abord » devient « Sas hors tension : bouton rouge en B3, à droite de la porte B4 ». Il sert aussi au panneau de G2 en B5, d'où « en B3 ».
- **Marche** (`L_Night1_3D`, `marche_step1.py`) : départ avancé sur le même sentier, à 112 m de la cour au lieu de 237 m. Vitesse et décor inchangés ; plaque et limite invisible déplacées. L'interphone est atteint en 29,5 s.
- **Report** : 2 fichiers, originaux sauvegardés hors dépôt.
- **Tests sur le vrai projet** : 38 cas PASS sur 38. Partie complète `jouer.ps1` : PASS sur la copie, dont les deux fichiers sont identiques.
- **Captures** : `docs/captures/marche30_1600_*.png`.
- **Non fait** : paquet Windows.

## 2026-12-22 · Attaque des infectés, plan retourné, cœur et lampe
- **Demande du propriétaire** : « oui commence par l'attaque avec reprise au poste B1 », puis plan dans le sens du briefing, battements de cœur et lampe torche. Détail : [spec 25](specs/25_attaque_infectes.md), [spec 24](specs/24_plan_aile_hud.md), [spec 26](specs/26_lampe_torche.md).
- **Attaque** : à moins de 1 m d'un infecté visible, reprise au poste B1 avec 30 s de moins. Réglages dans le GameMode, pas dans `DT_Balance`, pour ne pas toucher à la structure lue par `Night1` et le mode A.
- **Carte** : seul `Infecte_B2_Foyer` a bougé, de (2180, 800) à (2200, 1000) ; il était à 44 cm du chemin entre la batterie et la porte de B3.
- **Report** : trois lots, originaux sauvegardés hors dépôt.
- **Tests sur le vrai projet** : `suite.ps1` 1 à 4 (34 cas), `att_test` (5 cas), `coeur_test`, `plan_test` (G1, G2), `hud_layout_test`, `plaques_test`, `explo_test4`, `13`, `14`, `seq_epi_test` C=all PARCOURS=1 ; en jeu : `lampe_tour`, `att_tour`, `hud_tour`, `touches_test` et une partie complète `jouer.ps1 -Cache` avec une capture (5 sauvés). Tous PASS. Une fois, Unreal ne s'est pas fermé après le PASS de `seq_pro_test` C=direct ; relancé deux fois sans problème.
- **Non vérifié** : aucun son n'a été écouté (cri, cœur, clic de la lampe) ; bouton de manette ; paquet Windows ; fluidité avec la lampe.

## 2026-12-22 · Zombie d'Oscar Creativo et marche de 20 s
- **Demandes du propriétaire** : essayer le zombie d'Oscar Creativo en gardant l'infecté d'origine, puis réduire le chemin vers B1 à 20 s.
- **Zombie** : huitième infecté, `Infecte_B2_Zombie`, visible dès le début en B2. Modèle passé de 416 Mo à 25 Mo ; peau assombrie et pantalon déchiré ajoutés, le modèle d'origine étant nu. Crédit CC BY 4.0 dans les panneaux Crédits du menu et du bilan. Détail : [spec 08](specs/08_objets_ambiance.md).
- **Marche** : départ avancé sur le même sentier, à 74 m de la cour au lieu de 112 m. Interphone atteint en 20,1 s à vitesse réelle. Détail : [spec 23](specs/23_prologue_foret.md).
- **Tests sur le vrai projet** : 52 cas PASS sur 52, dont `suite.ps1` 1 à 4, `att_test`, `coeur_test`, `seq_epi_test` PARCOURS=1, les visites en jeu et une partie complète `jouer.ps1` (5 sauvés).
- **Bilan plus rapide** (demande suivante du propriétaire) : 2,5 s entre l'arrivée dans la cour et le bilan, au lieu de 6 s (`GM.SeqArriveSeconds`, `bilan_step1.py`). `seq_epi_test` exige moins de 3,5 s. Détail : [spec 21](specs/21_epilogue_releve.md).
- **Non vérifié** : sons non écoutés, fluidité avec le zombie.

## 2026-12-22 · Lampe à ramasser, B2 sombre, signal du sas et cour B4
- **Demandes du propriétaire** : trouver la lampe dans le couloir et assombrir B2 ; rendre lisibles le sas B3 et sa platine ; reprendre le rendu de la cour B4.
- **Lampe** : posée sur le banc du couloir, facultative. Sans elle, F est sans effet. Prise une fois, elle reste acquise pour la session. Détail : [spec 26](specs/26_lampe_torche.md).
- **B2** : ambiance et exposition abaissées, repères faibles sur le passage et la sortie. Infectés et distances de capture inchangés.
- **Sas** : `BP_SasSignal` (rouge, ambre, vert, état écrit), jauge et libellés sur `BP_ExitPanel`, invite de paiement remontée. Détail : [spec 08](specs/08_objets_ambiance.md).
- **Cour et B4** : pins du prologue à la place des cônes, projecteur de face à 500 lm, compteur visible dès l'entrée. Détail : [spec 21](specs/21_epilogue_releve.md).
- **Tests sur le vrai projet** : avant la jauge, 51 cas sur 52. `exit_walk_test S=night1` a échoué une fois (porte non reverrouillée, sept instances en marche), puis réussi 3 fois sur 3 ; cause non établie. Après la jauge, 11 cas ciblés sur 11, quatre visites `finition_tour.py` (1280 et 920) et une partie complète `jouer.ps1` : 5 sauvés, réserve 15. Tous ces essais sont pilotés par script.
- **Hasard confirmé** : en B5 au niveau 3 d'infection, G2 est perdu et son ordre est refusé (`g2_perdu_test.py`). `jouer.py` coupe donc la propagation, en mémoire seulement ; `HASARD=1` la garde. L'équilibrage du jeu ne change pas.
- **Défaut connu, non corrigé** : G2 perdu, l'écran affiche encore « Envoyez G2 : il attend en B5 » et « L'autre groupe attend votre ordre ». `g2_perdu_test.py` reste en FAIL jusqu'à la correction (d'après `explo_step17d.py` et `explo_step18a.py`, `GM.UpdateArrived` ne distingue pas un groupe perdu d'un groupe en attente).
- **Paquet Windows** : `Lockdown-Build-Exploration-13`, fabriqué depuis `a504c73`. BUILD SUCCESSFUL ; menu et nuit ouverts hors écran, sans erreur fatale. 12 erreurs de pipeline graphique au lancement, comme dans le paquet 12 ; cause non cherchée. Partie non jouée dans le paquet.
- **Non vérifié** : marche par une personne, sons non écoutés, manette, fluidité.
