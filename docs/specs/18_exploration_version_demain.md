# 18 · Exploration, version du 22 décembre (fait foi)

Valide par Codex le 21 décembre 2026 avec cinq arbitrages (§1). Cette spec **prime** sur les specs 16 et 17 (gardées en réserve : exposition, badge, disques, trousses, indices à trois niveaux, journal) et, pour `ExploMode` seulement, sur les règles de relais et de signaux de la [spec 09](09_parcours.md). Scénario : [scenario_exploration_codex.md](../scenario_exploration_codex.md). Données : [DT_Balance](../../data/DT_Balance.csv) (ligne `Night1_Explo`), [DT_Items](../../data/DT_Items.csv), [DT_Loot](../../data/DT_Loot.csv), [DT_Hints](../../data/DT_Hints.csv). Le jeu actuel reste intact quand `ExploMode` est faux. Version de repli : tag `v-avant-exploration`.

## 1. Arbitrages de Codex retenus

1. **Verrou à 10 et sas alimenté définitivement** pour le premier essai. Pas de double paiement.
2. **Le panneau du sas est avant la porte fermée.** La batterie du chariot est **de l'autre côté**, en B4. La commande manuelle est toujours disponible, même avec assez d'énergie : le joueur peut payer 20 s pour garder sa réserve.
3. **Pas de suivi à pied.** Le joueur va jusqu'au groupe et presse E : « E · Envoyer vers le sas ». Si le sas est éteint ou la porte bloquée, le groupe confirme qu'il attend et part dès que le passage est libre. Un sauvetage compte quand le groupe atteint réellement B4.
4. **B6 s'ouvre au premier survivant sorti. Les commandes du choix ne deviennent actives qu'à l'aube ou quand le sort des deux groupes est réglé** (évacué ou mort). Rien ne se termine pendant que G2 attend.
5. **Le scénario prime sur les anciennes données.** 300 s, 20 d'énergie de départ, propagation 0,04. Ni relais, ni signaux, ni badge, ni disques en `ExploMode`.

## 2. Valeurs (ligne `Night1_Explo`, à mesurer)

| Réglage | Valeur | Note |
|---|---|---|
| NightLengthSeconds | 300 | valeur d'essai |
| StartEnergy / MaxEnergy | 20 / 100 | |
| DoorEnergyCost | 10 | verrou, 25 s |
| RestoreExitCost | 30 | nouveau |
| ManualExitSeconds | 20 | nouveau |
| SpreadProbability | 0,04 | valeur d'essai |
| ExitOpenSeconds | 9999 | non utilisé en `ExploMode` (le sas s'ouvre par l'énergie) |
| DawnChoiceSeconds | 45 | 30 s ne suffisent pas pour aller de B4 à B6 (environ 25 m, 15 à 20 s de marche) |
| Batteries | B2 +25, B4 +15, B5 +25 | positions fixes, voir `DT_Loot` |

Énergie : 20 + 25 (B2) = 45, verrou B3 −10 = 35 en arrivant à B4, sas −30 = 5. Un deuxième verrou avant le sas laisse 25 : commande manuelle. Après le sas, la batterie de B4 (+15) puis celle de B5 (+25) financent le retour.

## 3. Variables

| Propriétaire | Variable | Type | Défaut |
|---|---|---|---|
| GM_Lockdown | ExploMode | Boolean | lue dans `DT_Balance` |
| GS_Lockdown | ExitPowered | Boolean | false |
| GS_Lockdown | ManualExitRemaining | Real | 0 |
| GS_Lockdown | PreparedGroups | Set of Name | vide |
| GS_Lockdown | ArrivedCount | Int | 0 |
| GS_Lockdown | LootTaken | Set of Name | vide |
| GS_Lockdown | PlayerZone | Name | B1 |
| GS_Lockdown | ChoiceUnlocked | Boolean | false (existe sous `ChoiceOpen`, le réutiliser) |
| BP_Pickup | SlotId | Name | None, par instance |
| BP_RescuePoint | GroupId | Name | None (G1, G2) |
| BP_ExitPanel | — | — | lit `ExitPowered` et `ManualExitRemaining` |

Réglages ajoutés à `DT_Balance` : `ExploMode`, `MaxEnergy`, `RestoreExitCost`, `ManualExitSeconds`.

## 4. Fonctions du GameMode

- `BeginShift` (existante) : en `ExploMode`, ne lance pas le minuteur `OpenExit`. Initialise `ExitPowered` à faux, ferme B3–B4, active la propagation selon le départ existant. Message H01.
- `OnPlayerEnteredZone(ZoneId)` : écrit `PlayerZone`. Message de première entrée si défini.
- `RequestPickup(SlotId)` : refusée hors partie ou si `SlotId` ∈ `LootTaken`. Lit `DT_Loot`, puis `DT_Items`. `Energy = min(Energy + Amount, MaxEnergy)`. Si la réserve est déjà pleine, l'objet reste au sol, message H03. Sinon ajoute à `LootTaken`, message H02, `SW_Sys_PowerUp`.
- `RestoreExit()` : refusée si `ExitPowered`. Si `Energy < RestoreExitCost` : refus, message H10. Sinon débite, `ExitPowered` = vrai, déverrouille B3–B4, `SetPhase(Evacuate)`, `SW_Sys_PowerUp` + `SW_Door_Open`, message H11, puis `ReevaluatePrepared`.
- `BeginManualExit()` : refusée si `ExitPowered`. `ManualExitRemaining = ManualExitSeconds`, minuteur de 0,5 s qui décrémente et diffuse `OnStateChanged`. À 0 : même effet que `RestoreExit` sans débit.
- `CancelManualExit()` : arrête le minuteur, remet `ManualExitRemaining` à 0 (touche relâchée ou joueur éloigné).
- `RequestLocalSend(GroupId)` : conditions : partie en cours, `PlayerZone` = zone du groupe, portée respectée, statut `Alive`, pas déjà dans `PreparedGroups`. Sans tirage de moral, sans coût radio. Ajoute à `PreparedGroups`, puis `ReevaluatePrepared`. Si le sas est éteint : message H07. Si une porte du trajet est verrouillée : H08.
- `ReevaluatePrepared` : appelée à `ExitPowered` vrai, à chaque changement de porte et à chaque pas de simulation. Pour chaque groupe préparé encore `Alive`, si `ExitPowered` et trajet libre : transition commune vers `Moving` (celle qu'utilise `RequestMove`), message H09, retire de `PreparedGroups`.
- `OnGroupEnteredZone(GroupId, ZoneId)` : appelée par `BP_Survivor`. Si `ZoneId` = B4 et `ExitPowered` : `Evacuated`, `ArrivedCount += Size` une seule fois, message H12, puis `RefreshChoice`.
- Mort d'un groupe : retire de `PreparedGroups`, message H13, `RefreshChoice`.
- `RefreshChoice` : si les deux groupes sont résolus (évacué ou mort) : si `ArrivedCount` > 0 ouvre le choix (`ChoiceOpen`, minuteur `DawnChoiceSeconds`), message H15 ; sinon `Finish` (bilan, « Silence radio »). À `Dawn` : même règle.
- `RequestDoorToggle` (existante) : pour B5–B6 en `ExploMode`, refusée avec H14 tant que `ArrivedCount` = 0.
- `RequestFinalChoice` (existante) : inchangée, refusée si `ChoiceOpen` est faux.
- Relais et signaux : `RelaySignal` et les appels `DT_Events` sont désactivés en `ExploMode`.

## 5. Acteurs (nouveaux ou modifiés)

- **BP_Pickup** : lit sa ligne de `DT_Loot` au `BeginPlay`, mesh = cylindre primitif émissif (à remplacer). `Interact` → `GM.RequestPickup(SlotId)`. Il se détruit s'il est dans `LootTaken`.
- **BP_ExitPanel** (B3, côté joueur, avant la porte) : texte « SAS B4 · HORS TENSION · E : remettre en service (−30) · maintenir E : commande manuelle (20 s) ». Un appui bref → `RestoreExit`. Maintien → `BeginManualExit`, relâchement → `CancelManualExit`. Lit `ExitPowered` et `ManualExitRemaining` par `OnStateChanged`. Modèle : tableau électrique déjà importé.
- **BP_RescuePoint** (près de G1 en B3 et de G2 en B5) : texte « E · Envoyer vers le sas ». `Interact` → `GM.RequestLocalSend(GroupId)`. Affiche « attend » si le groupe est dans `PreparedGroups`.
- **BP_Survivor** (existant) : marche sur `Moving` (déjà en place), appelle `OnGroupEnteredZone` à l'entrée dans B4.
- **BP_ExitCounter** (plaque de B4) : « n sur 5 à la sortie » (`ArrivedCount`).
- **BP_ZoneVolume** (existant) : appelle `OnPlayerEnteredZone`.
- Pas d'Event Tick d'interface : Bind Event à `OnStateChanged`, rafraîchissement au `BeginPlay`, déliage à `EndPlay`.

## 6. Interface

Ligne d'objectif en haut : « Trouve de l'énergie · rejoins les survivants · ouvre le sas ». Bandeau de message de 5 s, un seul à la fois (table `DT_Hints`, priorités simples : le plus prioritaire remplace). HUD : énergie `n/100`, temps, `n sur 5`. Le panneau mural est retiré **si le temps le permet** : sinon il reste en lecture seule.

## 7. Retours visuels et sonores

| Action | Visuel | Son |
|---|---|---|
| Batterie ramassée | « +25 » et jauge | `SW_Sys_PowerUp` |
| Réserve pleine | message | `SW_UI_Denied` |
| Sas remis en service | voyant vert, porte B3–B4 qui coulisse | `SW_Sys_PowerUp` + `SW_Door_Open` |
| Commande manuelle | barre de progression sur le panneau | grincement répété, `SW_Lever_Pull` au début |
| Groupe préparé | texte « attend » | phrase radio courte |
| Arrivée à B4 | silhouettes visibles, compteur +n | un signal par groupe |
| B6 refusée | plaque qui clignote | `SW_Lever_Denied` |

`GS.ReduceEffects` coupe les clignotements.

## 8. Tests

1. `ExploMode` faux : jeu actuel inchangé (B4 à 45 s, relais, appels) et mode A inchangé.
2. Départ : énergie 20, sas éteint, B3–B4 fermée.
3. Batterie B2 : 20 → 45. À 100 : refus et objet conservé.
4. Sas : avec 35, `RestoreExit` → 5, définitif ; avec 25, refus et message ; commande manuelle de 20 s possible aussi avec 35 ; relâcher avant 20 s annule.
5. G1 en B3 : `RequestLocalSend` à portée accepte, hors zone refuse, doublon refuse.
6. Sas éteint : G1 reste en `Alive` dans `PreparedGroups`, message « attend ». À `ExitPowered` : il part sans autre action.
7. Porte verrouillée sur le trajet : il attend, message avec le nom de la porte ; porte libérée : il part.
8. Arrivée : `Evacuated` une seule fois, `ArrivedCount` = 2, plaque « 2 sur 5 ».
9. B6 : refusée avant toute arrivée, ouverte après la première. Commandes de choix refusées tant qu'un groupe est vivant et avant l'aube.
10. Deux groupes résolus avec au moins une arrivée : choix ouvert, minuteur de 45 s ; sans arrivée : bilan « Silence radio » immédiat.
11. Sans choix à 0 : serveur préservé. Bilan : sortis + aile + perdus = 5.
12. Mesure de l'équilibrage (Codex §5) : après G1, atteindre G2 avant la fin de la nuit, une fois avec le sas alimenté et une fois en commande manuelle.

## 9. Ordre de réalisation et coupes

1. Données et variables (`DT_Balance`, GS, GM) : jeu actuel intact.
2. `BP_Pickup` + `RequestPickup` + bandeau.
3. `BP_ExitPanel` + `RestoreExit` + commande manuelle.
4. `BP_RescuePoint` + `RequestLocalSend` + `ReevaluatePrepared` + arrivée.
5. B6 conditionnée et `RefreshChoice`.
6. Décor : un repère fort par zone (bureau, couloir et armoire éclairée, silhouettes sous la lampe du palier, chariot dans la lumière du sas, rayonnages, baie). Puis le menu mural retiré.

Si une étape échoue au test, on s'arrête : le jeu actuel reste jouable avec `ExploMode` faux et l'ancienne version est dans le tag et le zip.
