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

## Prochaines étapes
- Décision du propriétaire sur la refonte du rythme (voir PASSATION.md, section « Blocage 4.1 »).
- Ensuite : 4.2 lisibilité, préparation de la corruption (MPC_Corruption), juice, tests finaux et packaging.
