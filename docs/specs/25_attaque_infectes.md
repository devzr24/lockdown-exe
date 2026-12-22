# 25 · Attaque des infectés

Demande du propriétaire, 2026-12-22 : « oui commence par l'attaque avec reprise au poste B1 ». Elle remplace la règle « ni attaque » de la [spec 08](08_objets_ambiance.md). Les infectés restent sur place : la poursuite reste exclue.

![Capture](../captures/attaque_920_rouge.png)
![Bords rouges à l'approche](../captures/attaque_920_approche.png)

## 1. Règle
- À moins de 1 m d'un infecté visible, le joueur est attrapé.
- Il reprend au poste B1, avec 30 s de moins avant l'aube. Sauvés, énergie, batteries prises et sas sont conservés.
- Si le temps tombe à zéro, la nuit finit normalement : épilogue si quelqu'un est sauvé, sinon bilan.
- Actif en Exploration, de `BeginShift` à la fin de la nuit. Jamais au prologue, à l'épilogue, au bilan, en pause, avec un infecté caché, ni avec les réglages `Night1`.

## 2. Variables
Ces valeurs sont dans le GameMode et non dans `DT_Balance` : ajouter des colonnes aurait modifié la structure `S_Balance`, lue aussi par `Night1` et le mode A.

| Où | Nom | Type | Défaut | Rôle |
|---|---|---|---|---|
| `GM_Lockdown` | `CatchDistance` | Real | 100 | distance de capture (cm) |
| | `HeartDistance` | Real | 350 | début des battements (cm) |
| | `CatchPenaltySeconds` | Real | 30 | temps retiré ; le texte « 30 s perdues » de `WBP_Sequence` est à changer avec lui |
| | `CatchFadeSeconds` | Real | 1,8 | de la capture à la reprise |
| | `CatchGraceSeconds` | Real | 6 | protection après la reprise |
| | `CatchPointX`, `Y`, `Z`, `Yaw` | Real | 420, 430, 92, 12 | point de reprise |
| | `CatchSafeUntil`, `Threat`, `ThreatDistance` | Real, Actor, Real | 0, vide, 99999 | internes : fin de protection, infecté le plus proche |
| `GS_Lockdown` | `Caught` | Bool | false | capture en cours |
| | `CaughtCount` | Int | 0 | nombre de captures |
| | `DangerLevel` | Int | 0 | 0 à 3, selon la distance |
| `WBP_Sequence` | `Capturing` | Bool | false | dernière valeur de `Caught` affichée |
| `WBP_Hud` | `DangerVu` | Int | 0 | dernier danger affiché |

## 3. Fonctions et ordre des nodes
**`BP_Infecte.Guetter`** (minuteur de 0,1 s lancé au `BeginPlay`, sans Tick) : si `Present`, distance au sol jusqu'au joueur, sinon 99999 → `GM.ReportInfected(Who, Distance)`. Il ne décide rien.

**`GM.ReportInfected`**
1. Garder l'infecté le plus proche.
2. `DangerLevel` = 0 hors de la nuit, sinon 1 à 3 par tiers entre 350 et 100 cm ; notifier seulement s'il change.
3. Nuit active, distance < `CatchDistance` et protection finie → `CatchPlayer`.

**`GM.CatchPlayer`** : `Caught` vrai (bloque toute autre capture) → danger à 0 → `ReleaseManualExit` (coupe la commande du sas) → `DisableInput` → avancer l'aube : `NightStart` − 30 s, minuteur `Dawn` relancé, `Remaining` mis à jour → minuteur `ResumeAfterCatch` → notifier. L'aube ne peut pas tomber pendant le fondu.

**`GM.ResumeAfterCatch`** : placer le joueur au poste, arrêter son élan, lancer la protection → temps écoulé : `Dawn` ; sinon message de 6 s → `EnableInput` → `Caught` faux → notifier.

Aucun nouveau dispatcher : `OnStateChanged` suffit.

## 4. Retour visuel et sonore
| Moment | Visuel | Son |
|---|---|---|
| Approche | bords rouge sombre (`M_UI_Danger`), qui pulsent avec le cœur | `SW_Coeur` : 1 s, 0,75 s puis 0,52 s entre deux battements, volume 0,35 / 0,65 / 1 |
| Capture | voile rouge, puis noir et texte | `SW_Infecte_Cri` |
| Reprise | le noir se lève en 0,8 s, message dans le HUD | — |

- **Effets réduits** : pas de voile rouge, passage direct au noir ; bords fixes et plus pâles.
- **Sans le son** : les bords rouges disent la même chose que le cœur.
- `WBP_Sequence` gère la capture par la caméra (`Refresh`, `CaptureNoir`) ; `WBP_Hud` gère le cœur (`Battre`, `Relacher`) et se masque pendant la capture.
- Les deux sons sont synthétiques (`tools/assets/att_son.py`).

## 5. Placement
`Infecte_B2_Foyer`, visible dès le début, était à 44 cm de la ligne batterie B2 – porte B3 : il passe de (2180, 800) à (2200, 1000), soit 2,2 m. Les six autres n'ont pas bougé. Mesure : aucun objet à moins de 2,9 m d'un infecté, aucun trajet à moins de 2,2 m. L'infecté de B1 est à 4,8 m du point de reprise. `Infecte_B2_Zombie`, ajouté en (2050, 170), est à 3 m du levier B2-B3 et à 4,3 m du trajet.

## 6. Montage et essais
Sur une copie, dans l'ordre : `att_step0.py` (sons, `GLB_DIR`), `att_step1.py` (GameState, GameMode), `att_step2.py` (`BP_Infecte`), `att_step3.py` (`WBP_Sequence`, `WBP_Hud`), `att_step4.py` (carte), puis `coeur_step1.py`.
- `att_test.py` : C=base (distances, capture, conservation, protection), C=garde (cas sans capture, sas interrompu), C=zero et C=zero1 (temps à zéro), C=dist (écarts mesurés).
- `coeur_test.py` : niveaux, rythme, bords, Effets réduits.
- `touches_test.py` (jeu réel) : commandes coupées pendant le fondu, rendues ensuite.
- `att_tour.py` (jeu réel, `REDUIT=1`) : captures. `jouer.py` joue une partie entière avec une capture.
