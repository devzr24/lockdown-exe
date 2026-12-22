# 25 · Attaque des infectés

Demande du propriétaire, 2026-12-22 : « oui commence par l'attaque avec reprise au poste B1 ». Elle remplace la règle « ni attaque » de la [spec 08](08_objets_ambiance.md). Deuxième demande, le même jour : les infectés bougent, poursuivent et sont plus nombreux (section 7), et le joueur peut courir (section 8).

![Capture](../captures/attaque_920_rouge.png)
![Bords rouges à l'approche](../captures/attaque_920_approche.png)

## 1. Règle
- À moins de 1 m d'un infecté visible, le joueur est attrapé.
- Il reprend au poste B1, avec 30 s et 10 unités de réserve en moins (jamais sous zéro). Sauvés, batteries prises et sas sont conservés. Sans assez de réserve, le sas s'ouvre toujours à la main, gratuitement.
- Si le temps tombe à zéro, la nuit finit normalement : épilogue si quelqu'un est sauvé, sinon bilan.
- Actif en Exploration, de `BeginShift` à la fin de la nuit. Jamais au prologue, à l'épilogue, au bilan, en pause, avec un infecté caché, ni avec les réglages `Night1`.

## 2. Variables
Ces valeurs sont dans le GameMode et non dans `DT_Balance` : ajouter des colonnes aurait modifié la structure `S_Balance`, lue aussi par `Night1` et le mode A.

| Où | Nom | Type | Défaut | Rôle |
|---|---|---|---|---|
| `GM_Lockdown` | `CatchDistance` | Real | 100 | distance de capture (cm) |
| | `HeartDistance` | Real | 350 | début des battements (cm) |
| | `CatchPenaltySeconds` | Real | 30 | temps retiré ; le texte « 30 s et 10 unités perdues » de `WBP_Sequence` est à changer avec lui |
| | `CatchEnergyLoss` | Real | 10 | réserve retirée ; même texte à changer |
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

**`GM.CatchPlayer`** : `Caught` vrai (bloque toute autre capture) → danger à 0 → `ReleaseManualExit` (coupe la commande du sas) → `DisableInput` → avancer l'aube : `NightStart` − 30 s, minuteur `Dawn` relancé, `Remaining` mis à jour → minuteur `ResumeAfterCatch` → `Energy` = max(0, `Energy` − `CatchEnergyLoss`) → `CheckPower` → notifier. L'aube ne peut pas tomber pendant le fondu.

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

## 7. Marche et poursuite
Demande du propriétaire, 2026-12-22 : des infectés qui marchent dans leur zone, qui poursuivent, et plus de deux. Le joueur doit pouvoir s'échapper.

**Règle**
- Au repos, l'infecté marche lentement autour de son point, avec des pauses de 0,8 à 3 s.
- Il poursuit le joueur qui est dans la même salle et assez près : 3,5 m, 4 m si la lampe est allumée, 6 m s'il court.
- Il abandonne à plus de 7,5 m, si le joueur change de salle ou s'il est à moins de 2,5 m du poste B1.
- Il ne quitte jamais sa salle. Il contourne les murs et les meubles, ou s'arrête devant.
- Il est plus lent que le joueur : 250 cm/s contre 400 en marchant.
- Seulement en Exploration, la nuit. Avec les réglages `Night1` : les huit infectés d'origine, immobiles. Pendant l'épilogue : tous cachés.

| Où | Variable | Type | Défaut |
|---|---|---|---|
| `GM_Lockdown` | `SpotDistance`, `SpotLampDistance`, `RunSpotDistance` | Real | 350, 400, 600 |
| | `LoseDistance`, `SafePostDistance` | Real | 750, 250 |
| | `ChaseSpeed`, `WanderSpeed` | Real | 250, 70 |

**Ordre des nodes**
- `GM.InfectedChase(ZoneId, Distance, Chasing)` → `Chase` : nuit active, protection finie, même zone, distance sous la limite, joueur hors de l'abri du poste. Seul endroit où la poursuite est décidée.
- `BP_Infecte.Guetter` (minuteur de 0,1 s) : `ReportInfected` → `InfectedChase` → si la réponse change, son et lueur → choisir le but.
- `BP_Infecte.Avancer(Dt)` (Event Tick, réservé au déplacement 3D, seulement si l'infecté est présent) : vitesse → sonde devant lui → s'il y a un obstacle, glisser le long, puis seconde sonde → avancer → animation accordée à la vitesse.

**Retour** : lueur rouge et râle plus aigu et plus fort pendant la poursuite ; cœur et bords rouges inchangés.

## 8. Course
**Règle**
- `Maj` maintenue, ou un clic du stick gauche (jusqu'à l'arrêt) : 600 cm/s au lieu de 400.
- La nuit, l'endurance dure environ 5 s et revient en 8 s. À zéro, le joueur est essoufflé : il marche jusqu'à 30 % d'endurance.
- Sans limite sur le sentier et pendant l'épilogue. Pas de course pendant le briefing, une capture, le bilan, ni avec les réglages `Night1`.
- Ouvrir la pause ou être attrapé met fin à la course ; il faut appuyer de nouveau.

| Où | Variable | Type | Défaut |
|---|---|---|---|
| `GM_Lockdown` | `WalkSpeed`, `RunSpeed` | Real | 400, 600 |
| | `RunSeconds`, `RunRecoverSeconds`, `RunAgainAt` | Real | 5, 8, 0,3 |
| | `RunRaw`, `RunWanted`, `RunSticky`, `RunWinded`, `RunNow`, `RunActive` | Real, Bool | internes |
| `GS_Lockdown` | `Running`, `Winded` | Bool | false |
| | `Stamina` | Real | 1 ; publiée par paliers de 5 % |

**Ordre des nodes**
- `BP_FPPawn` : touche → `GM.SetRunWanted(Wanted, Sticky)`. Rien d'autre n'est décidé dans le pawn.
- `GM.RunTick` (minuteur de 0,1 s, arrêté quand l'endurance est pleine) : course permise ? → endurance → essoufflement → publier et notifier seulement si une valeur change.
- `BP_FPPawn.CourseSuivre` (`OnStateChanged`) : vitesse de marche ou de course, puis `CourseBruit`.
- `PC.OpenPause` : `SetRunWanted(false)` avant la pause, car la touche relâchée pendant la pause n'arrive jamais au jeu.

| Moment | Visuel | Son |
|---|---|---|
| Course | jauge « Endurance » sous la réserve, la nuit seulement | `SW_Pas` tous les 0,31 s, `SW_Souffle` de plus en plus fort |
| Essoufflé | jauge rouge, « Essoufflé » | `SW_Souffle` seul, plus fort et plus grave |

L'écran Commandes (menu et pause) mentionne `Maj` et le clic du stick gauche. Les deux sons sont synthétiques (`tools/assets/course_son.py`).

![Jauge d'endurance](../captures/course_920_jauge.png)
![Écran Commandes](../captures/course_920_commandes.png)
![Infecté en poursuite](../captures/mob_920_poursuite.png)

## 9. Montage et essais de la marche et de la course
Sur une copie, dans l'ordre : `mob_step1.py` à `mob_step3.py`, `run_step0.py` (`SONS` = dossier des .wav) à `run_step4.py`, `mob_step4.py` (carte), `mob_step5.py` (recalcul du mélange `BS_Infecte`), `mob_step6.py` (cadence des pas).
- `mob_test.py` : C=marche (salles, murs, meubles, jambes et appui des pieds), C=suite (repérage, vitesse, abandon, abri), C=fuite (les treize, un par un : on s'échappe en marchant), C=garde (cachés, pause, épilogue, `Night1`).
- `course_test.py` : C=nuit (vitesses, endurance, capture), C=hors (sentier, briefing, pause, `Night1`, bilan).
- `course_touches.py`, par `touches.ps1 -Script course_touches.py` : vraies frappes Z, Maj et F.
- `mob_tour.py` : images de la marche et de la poursuite. `jouer.py` : parties complètes (`COURIR`, `LAMPE`, `TOUR`, `HASARD`).
- `att_test.py` et `coeur_test.py` tiennent les infectés sur place, en mémoire, pour vérifier les distances.

**Difficulté relevée** (demande du propriétaire, 2026-12-22, après une partie réussie) : `dur_step1.py` ajoute la perte de 10 unités et porte la poursuite de 230 à 250 cm/s. À 260, `mob_test.py C=fuite` échouait une fois sur deux en B4 ; à 250, le joueur s'échappe en marchant dans les 13 cas. `VIT=` essaie une autre vitesse, en mémoire.
