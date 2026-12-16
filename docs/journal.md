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
