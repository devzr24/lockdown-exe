# Salle de contrôle, objets utilisables et ambiance (mode B)

Mode B seulement (`L_Night1_3D`). Le mode A (`WBP_Main`) n'est pas touché.

## Principe
Les acteurs ne décident rien : ils lisent `GS_Lockdown` (lié à `OnStateChanged`, sans Tick) et appellent `GM_Lockdown`. Le pawn vise (trace de `LeverReach` = 250 cm), puis appelle `Interact` sur l'acteur touché ; touche E ou clic gauche, comme pour les leviers. Les coûts viennent de `DT_Balance` (`CameraEnergyCost`, `RadioEnergyCost`) : aucune valeur d'équilibrage nouvelle. Les couleurs, durées de pulsation et tailles de texte ci-dessous sont des valeurs visuelles, pas d'équilibrage.

## BP_ControlDesk (décor)
Bureau, chaise, ordinateur, clavier et armoire du modèle « 90s stylized office » (11 pièces ; dossiers, téléphone et cactus-cable retirés) plus un moniteur CRT (`crt_monitor`) à droite du clavier, avec une lumière verte `CrtGlow`. Aucune logique. Collision : une boîte `Block` sur le plateau, le reste sans collision. Placé contre le mur ouest de B1 (115, 800), face à l'est. Remplace le cube « Bureau » (supprimé : il cachait le bas de l'écran mural, donc le terminal).

## BP_Breaker (disjoncteur)
Tableau électrique du modèle « Modular Industrial Electrical Switchboard » (6 pièces), collé au mur ouest de B1 (62, 330, 150). Boîte `Hit` (visibilité bloquée), texte `Label`, voyant `Voyant` (lumière).

| Variable | Type | Défaut |
|---|---|---|
| State | GS_Lockdown | — |
| Rules | GM_Lockdown | — |

Fonctions : `Refresh` (voyant vert si au moins une caméra est active, rouge sinon ; texte « CAMÉRAS ACTIVES/COUPÉES · ÉNERGIE n »), `Interact`.
Ordre : `BeginPlay` → lit GS et GM, lie `OnStateChanged` → `Refresh`. `Interact` → `GM.ToggleCameras()` → sortie `On` : vrai = son `SW_Sys_PowerUp`, faux = `SW_Sys_PowerOff`, plus `SW_Lever_Pull` (hauteur 0,8).

**GM_Lockdown.ToggleCameras() → On.** Variable `CamWanted` (Bool). Si au moins une caméra est active, toutes sont coupées ; sinon toutes sont demandées. Il appelle `Watch1` à `Watch6` (`Wanted` = `CamWanted`), donc mêmes règles et même débit (`CameraEnergyCost` par caméra et par seconde) que l'écran ; refusé hors partie ou énergie à 0 (le GM garde la règle). Sortie `On` = au moins une caméra active après les appels.
**Décision ouverte (propriétaire).** Ce sens du disjoncteur est provisoire : en mode B, l'écran mural n'affiche plus les caméras, donc elles ne coûtent que de l'énergie. Autres sens possibles : coupure d'urgence d'une zone, « réserve » d'énergie.

## BP_RadioHandset (combiné radio)
Talkie du modèle « sci-fi walkie-talkie » (échelle 0,35), posé sur le bureau. Deux instances : `Radio_G1` (G1) et `Radio_G2` (G2). Boîte `Hit`, texte `Label`, DEL `Led`.

| Variable | Type | Défaut |
|---|---|---|
| GroupId (modifiable) | String | G1 |
| Destination (modifiable) | String | B4 |
| State, Rules | GS, GM | — |

Fonctions : `GetStatus` (statut du groupe en entier : 0 vivant, 1 en marche, 2 mort, 3 évacué), `Refresh`, `Interact`, `AfterOrder`.
`Interact` → `GM.RequestMove(GroupId, Destination)` (coût `RadioEnergyCost`, mêmes règles que le bouton de l'écran) → son `SW_Radio_Static` (volume 0,6) → minuteur 0,4 s → `AfterOrder` : si le statut est resté 0, l'ordre a été refusé, son `SW_UI_Denied`.
`Refresh` : texte « RADIO G1 · E : GUIDER VERS B4 / EN ROUTE / PERDU / ÉVACUÉ » ; DEL orange (attente), verte (en route), rouge (perdu), bleue (évacué).

## Pawn (BP_FPPawn.PointerPress)
Après la trace : levier → `Interact` ; sinon disjoncteur → `Interact` ; sinon combiné → `Interact` ; sinon appui sur l'écran mural. Dans les trois cas d'objet, `LeverHandled` est vrai : le relâchement qui suit est ignoré. Le pawn ne décide rien.

## BP_ZoneLight (ambiance liée à l'état)
Remplace les six `PointLight` `Lumiere_B1` à `B6` (mêmes positions ; 250 cd, rayon 1 400, sans ombres). Instance : `ZoneId` (B1…B6), `BaseIntensity` (250).

| Variable | Type | Défaut |
|---|---|---|
| ZoneId, BaseIntensity (modifiables) | String, Real | B1, 250 |
| LastInf | Int | 0 |
| Pulsing, Dim | Bool | false |
| State | GS_Lockdown | — |

Couleur : mélange linéaire de blanc froid (0,85 ; 0,93 ; 1,0) vers rouge (1,0 ; 0,06 ; 0,04) selon `t = max(infection de la zone / 3, CorruptionLevel / 3 × 0,5)`. Une zone à 3 clignote doucement (minuteur de 0,5 s, intensité × 0,3 puis × 1) ; le clignotement est coupé si `GS.ReduceEffects` est vrai. Sons, à chaque hausse de l'infection de la zone, une seule fois : niveau 3 → `SW_Alarm` (volume 0,3, 1,7 s) ; niveau 1 ou 2 → `SW_Radio_Static` (volume 0,25, hauteur 1,3). Aucun Event Tick.

## BP_Infecte (silhouettes de décor)
Demande du propriétaire, intégrée le 2026-12-22. L'infecté montre l'état d'une zone et attrape le joueur qui passe à moins de 1 m ([spec 25](25_attaque_infectes.md)). Depuis le même jour, il marche dans sa salle et poursuit le joueur repéré ([spec 25](25_attaque_infectes.md), section 7). Il ne bloque pas le joueur (aucune collision). Il lit l'infection publiée par `GS_Lockdown` et signale sa distance au GameMode, qui décide.

| Variable | Type | Défaut |
|---|---|---|
| ZoneId (modifiable) | String | B2 |
| Seuil (modifiable) | Int | 3 |
| Present | Bool | false |
| State | GS_Lockdown | — |
| Rules | GM_Lockdown | — |
| Explo (modifiable) | Bool | false : vrai pour les cinq infectés propres à l'Exploration, cachés avant la nuit et avec les réglages `Night1` |
| Rayon (modifiable) | Real | 300 : écart maximal autour de son point, par axe (cm) |
| Maison, But, Dir | Vector | point d'attache, prochain but, direction |
| Chasse, Voit | Bool | false : poursuite en cours, réponse du GameMode |
| Attend, Limite, Vit, Allure | Real | 0, 0, 0, 1 : pauses, vitesse actuelle, allure propre (0,9 à 1,08) |

Composants : `Corps` (maillage animé, `BS_Infecte` : mélange de `AS_Infecte_Attente` et `AS_Infecte_Marche`, sans collision), `Rale` (son `SW_Infecte_Rale` en boucle, volume 0,7, atténué entre 1,2 m et 12,2 m), `Lueur` (100 lm, rayon 2,6 m, canal d'éclairage 1 : elle n'éclaire que l'infecté).

Ordre de `Refresh` (lié à `OnStateChanged`, sans Tick) : infection de `ZoneId` → comparer à `Seuil` → `SetActorHiddenInGame` → si l'état change, mettre à jour `Present` → vrai : paramètre `Debut` du matériau à l'heure du jeu (fondu de 2,5 s calculé dans `M_Infecte`), puis `Play` à un instant tiré au hasard entre 0 et 6 s ; faux : disparition immédiate, `FadeOut` du son en 0,6 s.

Treize instances (balise `LK_Infectes`). Cinq sont propres à l'Exploration (balise `LK_Infectes_Mob`, `mob_step4.py`) : `B2_Milieu`, `B3_Fond` et `B5_Fond` au seuil 1, `B4_Entree` et `B6_Entree` au seuil 0. Cinq infectés sont donc visibles au début de la nuit. Les huit d'origine : une par zone de B1 à B6 au seuil 3, plus deux en B2 au **seuil 1**, donc visibles dès le début de la nuit : `Infecte_B2_Foyer` (2200, 1000) et `Infecte_B2_Zombie` (2050, 170). Seuil réglable sur chaque instance.

`Infecte_B2_Zombie` utilise le modèle C (`SKM_Infecte_C`, 45 000 triangles, 2 matériaux `M_Infecte_C` : `M_Infecte` plus une texture `Relief`). Source : ZOMBIE 3D MODEL FREE d'Oscar Creativo (CC BY 4.0), mis à la pose de Manny, allégé, peau assombrie, pantalon déchiré peint. Montage : `tools/assets/zom_make.py`, puis `zom_step1.py` (`GEO=1 TRI=45000`), `zom_step2.py` (crédits) et `inf_step3.py` ; captures par `zom_tour.py`.

Montage, sur une copie : `inf_step1.py` (`GEO=1`), `inf_step2.py`, `inf_step4.py`, `inf_step3.py` (`INF_SAVE=1`). Essais : `inf_test.py` (`SON=1` pour exiger le râle en lecture), captures par `inf_tour2.py` et `inf_tour3.py`.

![Infecté du foyer, en B2](../captures/infectes_920_foyer_B2.png)
![Les deux infectés de B2, vus de l'entrée](../captures/zombie_920_entree_B2.png)
![Le zombie de B2 à la lampe](../captures/zombie_920_lampe.png)

## Retour visuel et sonore
| Action / état | Visuel | Son |
|---|---|---|
| Disjoncteur actionné | voyant vert / rouge, texte du panneau | mise sous tension / hors tension + levier |
| Ordre radio accepté | DEL verte, « EN ROUTE » | statique radio |
| Ordre radio refusé | DEL inchangée | refus (`SW_UI_Denied`) |
| Infection d'une zone | lumière de la zone vire au rouge, clignote à 3 | statique (1-2), alarme courte (3) |
| Infecté présent (seuil atteint) | silhouette en fondu de 2,5 s, lueur pâle, marche lente | râle en boucle, atténué par la distance |
| Infecté en poursuite | marche rapide vers le joueur, lueur rouge | râle plus aigu et plus fort |
| Corruption élevée | toutes les zones tirent vers le rouge | — |

## Essais (`%TEMP%\lockdown_s4`)
- `j3_test.py` S=obj : état initial (caméras coupées), `Interact` direct du disjoncteur (6 caméras actives puis coupées), même chose par `PointerPress` du pawn visant le disjoncteur, puis visée de `Radio_G1` et `Radio_G2` après 72 s : statut 1 des deux groupes, énergie −3 par ordre, textes mis à jour.
- `j3_test.py` S=lights (`SpreadProbability` = 1 en mémoire) : six lumières de zone, zones à 3 en rouge et en pulsation, zones saines en blanc.
- Captures : `j3_desk.png`, `j3_breaker.png`, `j3_red2.png` (`shot.ps1 desk|red`).

## À tester à la main
Visée réelle du disjoncteur et des combinés (E, clic), lisibilité des textes à distance, volume des sons (non écoutés), clignotement des zones à 3, râle des infectés (jamais écouté).

## Signal du sas B4 (`BP_SasSignal`, 2026-12-22)
Un seul acteur, `Signal_Sas`, au-dessus de la porte de B3 : lampe Megakit, plaque d'état et bouton du paiement. Il lit `GS.ExitPowered` et `GS.ManualExitRemaining` par `OnStateChanged` (pas de Tick) et ne décide rien. Sons inchangés.

| État | Lampe | Plaque | Bouton |
|---|---|---|---|
| hors tension, ou maintien relâché | rouge | FERMÉ · HORS TENSION | rouge |
| maintien manuel | ambre | OUVERTURE EN COURS · n S | rouge |
| ouvert | vert | OUVERT · PASSAGE LIBRE | vert |

- **Platine (`BP_ExitPanel`)** : « E · ALIMENTER · 30 UNITÉS » et « MAINTENIR E · 20 s », valeurs lues dans `DT_Balance`. Pendant le maintien : décompte, « RELÂCHER : ANNULER » et jauge ambre (`Jauge` sur `JaugeFond`), remplie selon 1 − `ManualExitRemaining` / `ManualExitSeconds`. Au relâchement, jauge vide. Sas ouvert : « EN SERVICE » et « PASSAGE OUVERT » sur les deux plaques. Montage : `sas_step5.py`.
- **Invite de paiement** : `GS.FocusHigh`, écrit par `GM.UpdateFocusPrompt` quand la platine payante est visée et le sas fermé. `WBP_Hud.Refresh` remonte alors l'invite au-dessus des deux plaques et efface l'aide du bas.
- `SigLum_B4` (vert fixe), son support et l'ancien bouton sont masqués, pas supprimés.
- Montage : `sas_step1.py` à `sas_step4.py`. Essai : `finition_tour.py C=sas` et `C=manuel`.
