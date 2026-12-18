# Fiches Unreal · Étape A (fondations)

Version du 17 décembre 2026. Référence : `docs/specs/09_parcours.md`, `docs/guide_rendu_20_decembre.md` (jeudi 17). À exécuter dans l'éditeur par la personne habilitée ; les `.uasset` ne sont pas modifiés depuis le dépôt.

Les noms de nœuds et de variables ci-dessous viennent de l'extraction des Blueprints du 16/12 à 19 h 14 (`%TEMP%\audit\bp_dump.txt`). Ils peuvent précéder des modifications faites depuis dans l'éditeur : vérifier chaque nom à l'ouverture.

## Point de reprise (preuves)

| Élément | Constat | Preuve |
|---|---|---|
| `DT_Balance.uasset`, `S_Balance.uasset` | Non modifiés depuis le dernier commit : la table compilée ne contient pas encore 120 s ni `DawnChoiceSeconds`. | `git status` : ces deux fichiers ne figurent pas parmi les `M` ; seule `data/DT_Balance.csv` est modifiée. `grep DawnChoiceSeconds` sur `S_Balance.uasset` : aucune occurrence. |
| `E_NightPhase`, `E_FinalChoice` | N'existent pas. | `Content/Data` : seuls `E_ControlMode`, `E_DoorSource`, `E_GroupStatus`. |
| `OnPhaseChanged`, `SetPhase`, `ChoiceOpen`, `ChoiceRemaining` | Absents de `GS_Lockdown` et `GM_Lockdown`. | Recherche de ces noms dans les deux `.uasset` et dans l'extraction : aucune occurrence. |
| `RelayCount`, `RequiredSignals`, `RelaySignal`, `CompleteCall` | Existent déjà dans le GameState et le GameMode. `RelaySignal` débite `RelayCost` une fois, refuse sans énergie en gardant l'appel ouvert, ajoute 1 à `RelayCount`. | Graphe `RelaySignal` de l'extraction. |
| Disjoncteur sans coût en mode B, motif de refus à 52 caractères | Fait (commit `1d76992`), à revérifier en jeu. | `docs/journal.md`, entrée « Audit étape 1 ». |
| Ouverture de B4 à 45 s | **Il n'y a aucun événement à 45 s.** `ExitOpenSeconds` n'est lu que par `RequestMove` (refus avant le délai), `InitMorale` (copie depuis la table) et `WBP_Main3D.RefreshState` (texte). `ExpireExitDoor` est l'expiration du verrou de la sortie, pas l'ouverture. | Graphes `RequestMove`, `ExpireExitDoor`, `InitMorale`. La spec 09 §6 est corrigée en conséquence (fonction `OpenExit`). |
| Choix de fin actuel | Sur l'écran mural : `Dawn` appelle `DawnDecision`, qui appelle `ChooseEnding` ; deux boutons de `WBP_Main3D` appellent `ChooseEnding(Sacrifice)`. Les textes de fin (« RÉSEAU REPRIS », « ÉVACUATION… ») sont déjà dans `ChooseEnding`. | Graphes `Dawn`, `DawnDecision`, `ChooseEnding`, `EventGraph` de `WBP_Main3D`. À réutiliser à l'étape B ; ne pas les réécrire. |
| `story_test.py` | Script absent du dépôt et de `%TEMP%\lockdown_s4` (seuls des journaux `story0.log`, `story1.log` y sont). Recette P=0 / P=1 à refaire à la main (guide, jeudi, tâche 5). | Listing de `%TEMP%\lockdown_s4`. |

Première étape incomplète : **A1, les données**. Ensuite A2 à A5, dans l'ordre.

## Fiche A1 · Données

1. `/Game/Data/S_Balance` : ajouter `DawnChoiceSeconds` (Integer), en dernier champ. Compiler, enregistrer.
2. `/Game/Data/DT_Balance` : réimporter `data/DT_Balance.csv` (type de ligne `S_Balance`).
3. Ouvrir la ligne `Night1` et lire : `NightLengthSeconds` 120, `DawnChoiceSeconds` 30, `ExitOpenSeconds` 45, `DoorHoldSeconds` 20, `RelayCost` 12, `RequiredSignals` 3.
4. `GM_Lockdown` : ajouter la variable `DawnChoiceSeconds` (Integer, 30) ; dans `InitMorale`, la renseigner depuis le `Break S Balance` comme `ExitOpenSeconds` (même motif de nœuds).

**Test.** Compiler sans erreur. En PIE, `Print String` temporaire de `DawnChoiceSeconds` et `NightLengthSeconds` au `BeginShift` : 30 et 120. Supprimer le `Print String` ensuite.

## Fiche A2 · Énumérations

Créer dans `/Game/Data` :
- `E_NightPhase` : Briefing, Contain, Evacuate, Dawn, Ended.
- `E_FinalChoice` : None, Preserve, Sacrifice.

**Test.** Les deux apparaissent comme types de variable.

## Fiche A3 · GS_Lockdown

| Variable | Type | Défaut |
|---|---|---|
| Phase | E_NightPhase | Briefing |
| ObjectiveText | Text | vide |
| ChoiceOpen | Boolean | faux |
| ChoiceRemaining | Integer | 0 |
| FinalChoice | E_FinalChoice | None |

Dispatcher : `OnPhaseChanged` (sans paramètre), à côté de `OnStateChanged`.
À réutiliser tels quels : `RelayCount`, `RequiredSignals`, `FinalDecision`, `Epilogue`, `Finished`, `Outcome`.

**Test.** Compilation ; `Replay` rouvre la carte, donc les défauts reviennent seuls.

## Fiche A4 · GM_Lockdown, phases

**`SetPhase(NewPhase : E_NightPhase)`**
1. Branch `NewPhase` ≠ `GS.Phase` ; sinon sortir.
2. `Set GS.Phase` = `NewPhase`.
3. `Set GS.ObjectiveText` selon la phase (`Select`) : Briefing « », Contain « Fermez les portes », Evacuate « B4 ouverte : guidez G1 et G2 », Dawn « Aube », Ended « ». Le temps restant est ajouté par l'écran, pas ici.
4. Appeler `GS.OnPhaseChanged`, puis `NotifyStateChanged`.

**`BeginShift`** (existant) : après `Set ShiftStarted`, ajouter `SetPhase(Contain)` ; ajouter `Set Timer by Function Name` : `OpenExit`, durée `ExitOpenSeconds`, sans boucle (même motif que le minuteur `Dawn` déjà présent).

**`OpenExit`** (nouvelle fonction)
1. Branch : `GS.Finished` faux, sinon sortir.
2. `SetPhase(Evacuate)`.
3. `PlaySound2D` `SW_Sys_PowerUp` (hauteur 1,0), puis `NotifyStateChanged`.

**`Dawn`** (existant) : ajouter `Clear Timer by Function Name` `OpenExit` avec les quatre déjà présents (`AdvanceNight`, `Dawn`, `ExpireDoorIfDue`, `ExpireExitDoor`) ; appeler `SetPhase(Dawn)` avant `DawnDecision`.

**Test A4.** Rester sur l'intro : `Phase` = Briefing, rien ne bouge. Appuyer sur Entrée : `Phase` = Contain. À `ExitOpenSeconds` (45 s) : `Phase` = Evacuate, le son part, et un ordre radio est accepté à cet instant (refusé deux secondes avant). Relever dans le journal l'heure de jeu réelle de l'ouverture.

## Fiche A5 · Disjoncteur et refus (revérification)

Le correctif existe (commit `1d76992`). Vérifier en jeu : énergie stable pendant 20 s en mode B sans autre action (le disjoncteur appuyé une fois) ; un levier refusé à 0 d'énergie affiche un motif complet ; mode A inchangé (le disjoncteur débite toujours les caméras).

## Fiche A6 · Parcours de sortie du jour

Lancer depuis le point d'entrée normal : `LockdownExe.exe /Game/Maps/L_Night1_3D` (ou `L_Night1_3D` dans l'éditeur). Jouer : intro → Entrée → B4 s'ouvre à 45 s → bilan (laisser mourir ou évacuer les groupes) → Rejouer. Noter carte, mode, résultat et erreur éventuelle dans `docs/journal.md`.

**Non couvert par l'étape A.** Aube à 120 s : le minuteur `Dawn` existe déjà et lit `NightLengthSeconds`, donc il suivra la nouvelle valeur après la réimportation. La fin anticipée, le choix physique de 30 s et la lecture seule de l'écran mural sont à l'étape B et C.
