# Survivants 3D, écran de départ et écran de fin (mode B)

Mode B seulement (`L_Night1_3D`). Le mode A (`WBP_Main`) n'est pas touché.

## Principe
Les acteurs et les widgets ne décident rien : ils lisent `GS_Lockdown` et appellent `GM_Lockdown` (`BeginShift`, `Replay`). Aucun Event Tick : minuteurs (`K2_SetTimer`) et dispatcher `OnStateChanged`.

## BP_Survivor (un acteur par personne, 5 dans la salle)
Mannequin Manny d'Epic (contenu du modèle UE 5.8, copié sous `Content/Characters/Mannequins`), animations `MM_Idle`, `MF_Unarmed_Walk_Fwd`, `MM_Death_Back_01`. Matériaux `MI_Surv_G1` (orange), `MI_Surv_G2` (bleu), `MI_Surv_Dead` (rouge sombre).

| Variable | Type | Défaut | Rôle |
|---|---|---|---|
| GroupId (modifiable) | String | G1 | groupe lu dans le GS (`Group` = G1, `SecondGroup` = G2) |
| Via, Exit (modifiables) | Vector | — | passage de porte puis point d'arrivée dans B4 |
| AliveMat (modifiable) | MaterialInterface | — | teinte du groupe |
| Speed (modifiable) | Real | 150 | cm/s, valeur visuelle (pas d'équilibrage) |
| Mode | Int | 0 | 0 attente, 1 en marche, 2 mort, 3 évacué |
| Leg, Arrived, St, Home, State | Int, Bool, Int, Vector, GS | | état interne de l'animation |

Fonctions : `GetStatus` (octet `Status` du groupe → entier), `GetTarget`, `Face`, `Refresh`, `WalkStep`, `Evacuate`, `ResetPose`.
Ordre : `BeginPlay` → mémorise `Home`, teinte, idle, lie `GS.OnStateChanged` → `Refresh`. `Refresh` : statut 2 → mort (animation, teinte rouge, sirène) ; statut 1 ou 3 → départ de la marche (radio, minuteur 0,02 s `WalkStep`) ; statut 0 avec `Mode` ≠ 0 → retour au départ. `WalkStep` avance vers `Via` puis `Exit` ; arrivé, si statut 3 → `Evacuate` (cache l'acteur, son de mise sous tension).

## WBP_Intro (écran de départ)
Plein écran, ajouté par `PC_Lockdown.ShowScreens` (mode B seulement). Trois consignes : marcher, verrouiller une porte au levier (E / clic), guider par radio ou terminal. Boutons `StartGuided` (→ `GM.BeginShift(true)`) et `StartFree` (→ `BeginShift(false)`) ; puis `PC.EnterGameMode`.
**Touche Entrée (jour 3).** `FocusStart` (fonction du widget) donne le focus clavier au bouton `StartGuided` ; `PC_Lockdown.ShowScreens` l'appelle après `EnterUiMode` (via un cast du widget créé). Entrée (ou Espace) active donc la partie guidée. Non vérifiable par script (pas de Slate rendu en `-nullrhi`) : à tester à la main.

## WBP_End (écran de fin)
Plein écran, collapsé au départ, lié à `OnStateChanged`. Affiché quand `Finished` et non `FinalDecision` (le choix de fin reste sur l'écran mural). Évacués = tailles des groupes au statut 3 ; perdus = total − évacués ; victoire si évacués > 0 ; « aube atteinte » si `Remaining` ≤ 0,5. Bouton `ReplayButton` → `GM.Replay`.

## PC_Lockdown
`EnterUiMode(Focus)` (entrée interface seule, curseur visible), `EnterGameMode`, `ShowScreens` (crée `WBP_End` puis `WBP_Intro`).

## GM_Lockdown.Replay
Corrigé : rouvre `/Game/Maps/L_Night1_3D` si `ControlMode` = 1, sinon `/Game/Maps/L_Night1` (avant, le mode B rejouait la carte du mode A).

## Juice
Survivants : marche animée, radio à l'ordre accepté, sirène et teinte rouge à la mort, son de mise sous tension à l'évacuation. Écrans : clic à l'appui des boutons ; fin : mise sous tension (victoire) ou sirène grave (défaite).

## Essais (`%TEMP%\lockdown_s4`)
`j2_test.py` (S=walk : 5 survivants attendent, marchent, sont cachés, remis au départ après Replay ; S=dead : tous en mode 2), `j2_ui_test.py` (S=win / S=lose : intro, départ guidé énergie 90, écran de fin, Rejouer recharge la carte 3D avec intro). Captures : `j2_shot.py` via `rshot.ps1 -Sc intro|end|surv_wait|surv_walk|dead`.
