# Audit de jouabilité — LOCKDOWN.EXE (mode B, salle 3D)

Audit en lecture seule, du 16 décembre 2026, branche `dev`. Point de vue : un joueur qui n'a jamais vu le jeu. Aucun fichier du projet n'a été modifié ; ce document est le seul fichier ajouté (non commité).

Sources : `docs/GDD.md`, `docs/specs/06` à `08`, `docs/journal.md`, graphes réels de 15 Blueprints (extraits par `UnrealEditor-Cmd` + Python), acteurs de `L_Night1_3D`, arbres des widgets `WBP_Intro`, `WBP_End`, `WBP_Main3D`, `DT_Balance`, `DT_Events`, `DT_Emails`, captures existantes de `%TEMP%\lockdown_s4`, et **sept séries de simulation** (≈ 100 parties). Scripts et sorties, hors Git : `%TEMP%\audit\` (`bp_dump.txt`, `level_dump.txt`, `widgets.txt`, `props.txt`, `sim.py`, `sim_*.txt`).

---

## (a) Résumé

1. **Cause trouvée des leviers « REFUSÉ »** : c'est l'énergie, et le déclencheur est le disjoncteur. L'intro invite à « couper ou rallumer les caméras » ; une pression sur E allume six caméras à 6 u/s, l'énergie passe de 90 à 0 en 16 s (mesuré), puis tous les leviers et tous les talkies sont refusés. Défaite certaine, sans que le joueur comprenne pourquoi. Les caméras n'affichent rien en mode B : le coût n'achète rien.
2. **Un joueur sans expérience perd presque toujours** : 3 victoires sur 30 parties (10 %, jamais plus de 3 survivants) avec six comportements de débutant. 8 parties sur 30 sont perdues **avant** l'ouverture de B4 (70 s) : le joueur n'a jamais eu le droit d'agir.
3. Le verrou ne dure que **8 s** pour **10 u** (`DoorHoldSeconds`, `DoorEnergyCost`), et l'intro ne le dit pas. Le « départ guidé conseillé » dépense 10 u pour 8 s de protection.
4. Aucun **objectif permanent** : l'écran mural dit « NUIT EN COURS » ; les 70 premières secondes n'ont aucune action utile évidente, et le compte à rebours de la relève est caché dans le titre du panneau RADIO.
5. L'**infection n'est plus affichée** sur l'écran mural (le panneau PORTES/zones est masqué) : depuis le poste, le joueur ne sait pas quelle porte fermer.
6. Les **événements** ne se distinguent pas à l'oreille : appel entrant, ordre, perte, mail, porte, aube utilisent tous `SFX_DoorRelay` (0,17 s), seule la hauteur change. Survivants, portes et lumières des autres zones sont hors de vue depuis le poste.
7. Textes trop petits : étiquettes de levier et de talkie (6 à 7 cm), aide murale (8,5 cm) ; le motif de refus est **tronqué à 34 caractères**.
8. **Échap quitte le jeu** sans confirmation (`PC_Lockdown`, `WBP_Main3D.OnPreviewKeyDown`) ; au terminal, Échap est le réflexe naturel pour annuler.
9. Correctif le plus rentable, **sans toucher un Blueprint** : `ExitOpenSeconds` 70 → 45 et `DoorHoldSeconds` 8 → 20 dans `DT_Balance`. Simulation (8 parties par ligne) : le débutant passe de 1/5 à **8/8 survivants au moins**, 6/8 en 5/5 sur le profil A.
10. Plan de 4 jours en (e) ; ce que je n'ai pas pu vérifier (entrées réelles, sons écoutés, lisibilité en jeu) en (f).

---

## (b) Parcours du joueur, minute par minute

Les temps de jeu viennent d'une partie simulée instrumentée (`sim_timeline.txt`, `sim_naive2.txt`) et des graphes. Distances : zones de 1 200 cm de côté, marche à 400 cm/s (`BP_FPPawn`), donc l'aile se traverse en moins de 10 s.

| Temps | Ce qui se passe | Ce que le joueur voit | Confusion |
|---|---|---|---|
| Avant | Lancement. **`GameDefaultMap` = `L_Night1` (mode A)** (`DefaultEngine.ini`) : l'exécutable lance l'ancien écran, pas la salle 3D (le journal le note : `LockdownExe.exe /Game/Maps/L_Night1_3D`). | Un joueur qui double-clique l'exécutable ne voit pas le jeu testé. | Décision propriétaire. |
| Intro | `WBP_Intro` : titre, une ligne d'objectif, trois consignes de 25 à 30 mots (≈ 650 caractères), deux boutons. | Texte 24 px, lisible. | Vocabulaire de spécification (« relève », « G1/G2 », « B4 », « tableau électrique du mur ouest »). Rien sur : l'écran mural est devant soi, les verrous durent 8 s, les groupes perdent du moral, les appels radio. « Partie guidée, conseillé » n'apprend rien (voir P0-3). |
| 0:00 | `BeginShift` : énergie 90 (guidé), `B2` déjà infectée niveau 1, B2–B3 verrouillée 8 s. Le joueur apparaît en B1 à 4,4 m de l'écran mural, face à lui. Premier appel radio **à t = 0**. | Écran : « NUIT EN COURS », énergie, « Aube dans 180 s », deux boutons « Guider G1/G2 vers B4 », un appel à trois réponses. | Le bouton « Guider… » est le plus gros élément et il est **refusé** jusqu'à 70 s (« B4 reste fermée… »). Message réel, mais seulement dans une ligne de 24 px. |
| 0:06 – 0:50 | Appels 2 à 5 (t = 6, 18, 33, 48 s). Infection : B1 niveau 1 à 12 s, B2 niveau 3 à 24 s (partie de référence). | Le texte de l'appel change ; un clic de 0,17 s. | Aucune échéance d'appel, aucune explication de l'effet sur la survie. Un appel sans réponse **bloque les suivants**. |
| 0:10 – 0:30 | Le joueur essaie ce qu'on lui a dit : un levier, le tableau électrique, le talkie. | **Tableau électrique : six caméras allumées, énergie en chute libre.** Talkie : denied (0,27 s), étiquette inchangée. | P0-1 et P0-4. |
| 0:24 – 0:60 | L'infection gagne B3, B4, B5 (parties de référence). | Seule la lumière de la zone change (rouge, clignotement à 3). Depuis B1 on ne voit que `LumZone_B1`. Sur l'écran : rien (panneau des zones masqué). | P0-3. Le joueur découvre l'infection quand un groupe disparaît. |
| 1:10 | `ExitOpenSeconds` = 70 s : B4 s'ouvre. | Titre du panneau : « RADIO · RELÈVE ARRIVÉE » ; porte B3–B4 qui coulisse (visible seulement sur place) ; clic de 0,17 s. | Pas de signal fort. C'est **le** moment du jeu. |
| 1:11 – 1:30 | Ordres : chaque tentative coûte 3 u, **même refusée** ; la chance d'obéir = le moral. Moral typique à ce moment : 20 à 40 %. | « G2 refuse. Réessayez au prochain pas. » puis « On vous écoute à nouveau. » | Le joueur ne sait pas que le moral est une probabilité ni qu'il paie chaque essai. |
| 1:20 – 1:30 | Dans la partie de référence : G2 et G1 « Contact perdu » (zone mortelle sur le trajet), défaite à 84 s. | `WBP_End` plein écran « DÉFAITE », alarme 1,7 s. | Il reste 96 s de nuit qui ne seront jamais jouées. |
| Si victoire | Évacuation à ≈ 1:15–1:30, puis **attente jusqu'à 3:00**. | Rien à faire ; appels restants ; aube à 180 s. | Temps mort de 90 à 100 s après le seul moment décisif. |
| 3:00 | `Dawn` → `DawnDecision`. Si trois signaux relayés : choix de fin **sur l'écran mural**, sans écran de fin. | Texte « Quelle consigne laissez-vous… » + deux boutons, en bas à droite de l'écran mural. | Aucun signal d'attente si le joueur est ailleurs. Sinon `WBP_End` (« VICTOIRE » dès un survivant). |

---

## (c) Tableau des événements

Légende « portée » : poste = visible depuis B1 devant l'écran ; zone = seulement dans la zone concernée.

| Événement | Signal actuel (preuve) | Ce qui manque | Correctif proposé (petit) |
|---|---|---|---|
| Début de nuit | `RadioMessage` « Guidez G1 et G2 vers B4… » (écran, 24 px) ; clic 2D pitch 1,1 ; bandeau « NUIT EN COURS » (`GM.BeginShift`, `WBP_Main3D.RefreshStory`). | Objectif chiffré et phase en cours. | Bandeau par phase (voir P0-3). |
| Relève proche | Compte à rebours « Relève dans X s » dans `RadioTitle` (28 px) ; rien d'autre. | Alerte à 10 s, lumière, son. | Même fonction de phase : « Relève dans 10 s » en jaune + `SW_UI_Hover`. |
| B4 ouverte (70 s) | Titre « RELÈVE ARRIVÉE » ; porte B3–B4 animée + `SW_Door_Open` positionnel ; clic 2D pitch 1,0 (`ExpireExitDoor`). | Signal lisible depuis tout le niveau. | `SW_Sys_PowerUp` 2D à `ExpireExitDoor` ; bandeau vert « B4 OUVERTE — GUIDEZ G1 ET G2 ». |
| Appel radio entrant | Texte dans `CallPrompt` ; clic 0,17 s pitch 1,45 (`PollRadio`) ; la DEL du talkie ne réagit **pas** aux appels. | Distinction sonore ; pas d'échéance ; hors écran, manqué. | `SW_Radio_Static` (0,6 s) à la place du clic ; DEL du talkie qui clignote jusqu'à la réponse. |
| Perte de moral | Nombre « moral 65 % » (30 px) ; aucun effet 3D (la spec 07 prévoit posture selon moral : non implémenté, animations idle/marche/mort seulement). | Lien moral → chance d'obéir. | Afficher « chance d'obéir 40 % » sur le bouton « Guider ». |
| Infection d'une zone | Lumière de zone vers le rouge ; `SW_Radio_Static` vol 0,25 (niveaux 1–2), `SW_Alarm` vol 0,3 (niveau 3), positionnels (`BP_ZoneLight.Refresh`). Écran mural : rien (zones masquées). | Vue d'ensemble. | Rendre visible un mini-plan : six lignes `B1 ●` colorées (6 `TextBlock` déjà présents dans `MapContents`, à rendre `Visible` et à remplir depuis `GS.BxInfection`). |
| Groupe perdu | Texte « G1 · perdu », message « Contact perdu », clic pitch 0,55, `SW_Alarm` 2D vol 0,5, survivants qui tombent (zone), DEL rouge. | Cause (quelle zone) ; vue d'ensemble. | Message « Contact perdu en B3 (infection 3) ». |
| Énergie basse | `LowAlarmed` : `SW_Alarm` vol 0,35 à 25 % (`WBP_Main3D.RefreshState`). | Aucune réaction de la salle. | `BP_ZoneLight` : lire `GS.Energy`, intensité × 0,4 sous 25 % (une seule lecture de plus dans `Refresh`). |
| Énergie nulle | Textes « Énergie insuffisante… » ; caméras coupées (`CheckPower`). | La salle ne change pas ; la spec 06 §10 prévoit lumières d'urgence. | Voir ci-dessus ; message court et rouge au poste. |
| Porte verrouillée | Porte animée + `SW_Door_Close` (zone) ; lampe rouge du levier ; étiquette « B2-B3 : VERROUILLÉE » (7 cm). | Durée restante. | Voir P0-3 ; minuteur d'étiquette à 1 s (pas de Tick). |
| Verrou expiré (8 s) | Porte rouverte + `SW_Door_Open` ; étiquette repasse à « OUVERTE ». | **Aucune alerte** alors que c'est la mécanique centrale. | Clic 2D `SW_UI_Hover` + clignotement de la lampe 2 s avant expiration. |
| Porte refusée | `SW_Lever_Denied` 0,10 s ; étiquette 1,5 s « B3-B4 : REFUSÉ - Énergie insuffisante pour le verro » (`Left` 34 caractères). | Raison lisible. | Remplacer par codes courts : « ÉNERGIE 0 », « HORS DE PORTÉE ». |
| Survivants en marche | Manny anime vers B4 ; `SW_Radio_Static` au départ. | Rien depuis le poste. | Message écran « G1 en route (B3 → B4) » déjà présent : le mettre en bandeau. |
| Évacuation | Survivant masqué + `SW_Sys_PowerUp` pitch 1,4 en B4 ; message « Évacuation confirmée en B4 » ; DEL bleue. | Signal depuis le poste. | `SW_Sys_PowerUp` 2D au passage de statut. |
| Aube | Clic 2D ; `WBP_End`. Pas de lumière d'aube (spec 04 §9 « lumière blanche progressive » absente). | Moment solennel. | `BP_ZoneLight` : bascule vers blanc chaud à `Finished`. |
| Fin | `WBP_End` (victoire dès 1 évacué ; défaite si 0) ; choix de fin sur l'écran mural si ≥ 3 signaux. | Annonce du choix ; crédits CC BY exigés par le journal absents. | Bandeau « UN CHOIX VOUS ATTEND À L'ÉCRAN MURAL » ; ligne de crédits sur `WBP_End`. |

**Sons.** Durées mesurées (`props.txt`) : `SFX_DoorRelay` 0,17 s ; `SW_Lever_Denied` 0,10 s ; `SW_UI_Denied` 0,27 s ; `SW_Radio_Static` 0,6 s ; `SW_Alarm` 1,7 s ; `SW_Siren` 41 s (plus utilisée). Aucun son trop long. **Neuf événements de gameplay distincts partagent le même clic** (`SetDoorLocked`, `PollRadio`, `PollMail`, `OrderG1/G2`, `ResolveG1/G2`, `ExpireExitDoor`, `Dawn`, `BeginShift`) : à l'oreille, tout se ressemble.

---

## (d) Problèmes classés

### P0 — bloquent un nouveau joueur

**P0-1. Le disjoncteur vide l'énergie et provoque la défaite (cause des « REFUSÉ »).**
- Preuve : `sim_naive2.txt`. Joueur qui suit l'intro : disjoncteur à 10 s → énergie 90, 78, 66… **0 à 26 s** (`CameraEnergyCost` 1 u/s × 6). Leviers à 25, 40, 55 s : `ok=False`, « Énergie insuffisante pour le verrouillage ». Ordres à 72 s : « Énergie insuffisante pour transmettre ». Défaite à 78 s. `BP_Breaker.Interact` → `GM.ToggleCameras` (graphe `ToggleCameras`) ; `DT_Balance.CameraEnergyCost` = 1 ; l'écran mural ne montre plus les caméras (`ZoneViewPanel` Collapsed). Les leviers B3-B4, B3-B6, B5-B6 sont les derniers visités : l'hypothèse du journal est confirmée.
- Complément : les leviers sont bien dans leurs volumes de zone (géométrie lue dans `level_dump.txt` : volumes de 1 120 cm de côté, les sept leviers à 36 cm à l'intérieur du volume de la zone qui doit les actionner) ; je n'ai donc trouvé aucun refus par « hors de portée ».
- Correctif (S, < 1 h) : (1) `WBP_Intro.Body1` : supprimer la phrase sur les caméras. (2) `GM.BillCameras` : au début, `Branch(GS.ControlMode = 1)` → sortir sans débiter (mode B : les caméras sont sans effet). (3) `BP_Breaker.Refresh` : texte « DISJONCTEUR · SANS EFFET (réservé) ». Plus tard : lui donner un rôle (P2-1).

**P0-2. Équilibrage : 70 s d'attente et 8 s de verrou donnent une défaite quasi certaine.**
- Preuve (`sim_mc.txt`, 5 parties par ligne, actions instantanées) :

| Comportement | Victoires (≥ 1 survivant) | Fin moyenne |
|---|---|---|
| Rien (départ libre) | 0/5 | 102 s |
| Départ guidé, aucun ordre | 0/5 | 84 s |
| Guidé + 1 ordre par groupe à 72 s | 1/5 (2 survivants) | 128 s |
| Guidé + ordres répétés dès 72 s | 1/5 (3) | 88 s |
| Libre + ordres répétés | 1/5 (3) | 92 s |
| Guidé + ordres + réponse aux appels (choix 1) | 0/5 | 70 s |

  Total 3/30. **8 parties sur 30 se terminent avant 72 s.** Joueur « expert » (re-verrouiller B2–B3 en continu, énergie finale 6–40) : 3/8 à 4/8 victoires (`sim_smart.txt`) ; le journal du 14/12 mesurait 80 % pour une politique voisine : l'écart vient de l'échantillon et du hasard, la conclusion reste qu'il faut jouer parfaitement pour gagner. Réponses aux appels : choix 1 = « Relayer » (−12 u) : un débutant qui répond aux appels se désarme.
- Mesure du remède (`sim_varA/B/C.txt`, 8 parties, modification **en mémoire** de `DT_Balance`, rien d'enregistré) :

| `DoorHoldSeconds` / `ExitOpenSeconds` | Débutant (guidé + ordres répétés à l'ouverture) | « Expert » (un re-verrou) |
|---|---|---|
| 8 / 70 (actuel) | ≈ 1/5 (5 parties) | 4/8 |
| 8 / 45 | 6/8 | 8/8 |
| 20 / 70 | 2/8 | 3/8 |
| **20 / 45** | **8/8** (6 en 5/5) | 6/8 |

- Correctif (XS, 15 min) : `data/DT_Balance.csv` puis `DT_Balance.uasset` : `ExitOpenSeconds` = 45, `DoorHoldSeconds` = 20. Mettre à jour `story_test.py` (ordres à `ExitOpenSeconds + 2` au lieu de 72 s ; le texte « environ une minute » de l'intro devient « environ 45 secondes »). Ordre de grandeur de la durée de nuit : voir P1-6. Réserves : 8 parties par ligne, actions instantanées, aucune marche ni lecture.

**P0-3. Pas d'objectif permanent, mécanique centrale cachée, infection invisible.**
- Preuve : `widgets.txt` : `StatusBanner` « NUIT EN COURS » (34 px), invariable ; `MapPanel` et `ZoneB2`… en `COLLAPSED` (journal du 16/12, « écran simplifié ») ; `RadioTitle` seul porte « Relève dans X s » (`RefreshState`, nœud `Append` « RADIO · Relève dans »). `WBP_Intro.Body1` ne mentionne pas la durée du verrou (8 s) ni le fait que B2 est déjà infectée à t = 0 (`GM` `EventGraph`/`StartRescue`).
- Correctif (M, 3–4 h), tout dans `WBP_Main3D.RefreshState` (déjà abonné à `OnStateChanged`, donc sans Tick) :
  1. `StatusBanner` calculé par phase, avec les variables déjà lues (`Remaining`, `NightStart`, `ExitOpenSeconds`) : avant l'ouverture, « 1/3 · RETENEZ L'INFECTION — relève dans N s (verrou = 8 s) » ; après : « 2/3 · GUIDEZ G1 ET G2 VERS B4 » ; si évacués : « 3/3 · TENEZ JUSQU'À L'AUBE ». Trois `Select String`.
  2. Rendre visible une ligne par zone (`B1 ● 0/3` … `B6`), couleur selon `GS.BxInfection` (blanc, jaune, orange, rouge) dans `MapContents` (widgets déjà créés).
  3. `WBP_Intro` : remplacer les trois blocs par quatre lignes courtes : « Objectif : faire sortir G1 (2) et G2 (3) par B4 avant l'aube. / Étape 1 : verrouillez les portes pour ralentir l'infection — un verrou dure 8 s et coûte 10. / Étape 2 : quand l'écran affiche RELÈVE ARRIVÉE, cliquez Guider G1 et G2 (3 u l'essai). / Écran mural en face de vous ; E ou clic pour agir. »

**P0-4. Talkie et bouton « Guider » invitent à agir alors que l'ordre est refusé en silence avant l'ouverture.**
- Preuve : `BP_RadioHandset.Refresh` : « E : GUIDER VERS B4 » tant que le statut vaut 0, sans condition de relève ; `AfterOrder` joue `SW_UI_Denied` et ne change rien ; la raison (« B4 reste fermée… ») est écrite dans `GS.RadioMessage`, donc seulement sur l'écran mural (`GM.RequestMove`).
- Correctif (S, 1–2 h) : dans `BP_RadioHandset.Refresh` (lié à `OnStateChanged`), calculer comme `WBP_Main3D` : si statut 0 et `(GetTimeSeconds − GM.NightStart) < GM.ExitOpenSeconds` → texte « B4 FERMÉE · relève dans N s », DEL orange clignotante ; sinon texte actuel. Même condition pour griser les boutons « Guider » de `WBP_Main3D` (`SetIsEnabled`).

### P1 — gênants, à traiter

**P1-1. Échap quitte le jeu sans confirmation.** Preuve : `PC_Lockdown.EventGraph` (`InputKey Escape` → `RequestQuit` → `QuitGame`) et `WBP_Main3D.OnPreviewKeyDown`. En mode saisie du terminal c'est la touche naturelle pour annuler. Correctif (S) : Échap → si `Typing` alors `ToggleTyping`, sinon afficher un `WBP_Pause` (ou un second appui dans les 2 s) avant `QuitGame`.

**P1-2. Textes trop petits.** Preuve : `level_dump.txt` : étiquettes de levier `world_size` 7, talkies 6, disjoncteur 10, `AideMurale` 8,5 à (962, 75, 260), en haut à droite de l'écran. Capture `j3_desk.png` : l'étiquette du talkie est illisible à 3 m. Ordre de grandeur : à 4,4 m (point de départ), un texte de 7 cm sous-tend 0,9° (≈ 18 px sur un écran 1080p, limite) ; sur l'écran mural, 1 px de widget = 0,36 cm, donc 24 px = 8,8 cm, lisible. Les légendes de 14 à 16 px (cases de portes) sont masquées. Correctif (S) : `world_size` 14 pour leviers et talkies ; `AideMurale` déplacée sur le mur nord, face au point de départ, taille 14, ou remplacée par une ligne d'écran.

**P1-3. Motif de refus tronqué.** Preuve : `BP_DoorLever.Interact` : `Left(RadioMessage, 34)` ; « Énergie insuffisante pour le verrouillage. » (42 caractères) devient « …le verro ». Correctif (XS) : porter à 60 et raccourcir les chaînes (« Énergie insuffisante. »).

**P1-4. Sons indistincts.** Voir (c). Correctif (S) : `PollRadio` → `SW_Radio_Static` 2D ; `ExpireExitDoor` → `SW_Sys_PowerUp` ; `ResolveG*` (perte) → `SW_Alarm` 0,5 ; `PollMail` → `SW_UI_Hover` ; garder `SFX_DoorRelay` pour verrous et ordres. Remplacement de six références d'asset dans le GM.

**P1-5. Appels radio sans échéance, sans effet clair sur la survie.** Preuve : `DT_Events` : 12 appels de la minute 0 à 2,75 ; six avant l'ouverture à 70 s. `CallPending` reste vrai jusqu'à la réponse (`PollRadio`, `CompleteCall`) : un appel ignoré bloque les suivants ; seuls les relais (−12 u) comptent pour la fin ; la simulation montre que répondre « choix 1 » dégrade la survie. Le premier appel (« B5 · On entend des cris… ») arrive à t = 0 sans lien avec l'urgence. Correctif (S) : décaler les trois premiers appels après l'ouverture (`Minute` 0, 0,1, 0,3 → 1,3 ; 1,5 ; 1,7) et préciser dans l'intro que les appels sont facultatifs (« bonus de moral ou d'énergie »).

**P1-6. Temps mort et durée de nuit.** Preuve : l'aube est à 180 s quoi qu'il arrive ; après une évacuation à 80 s, 100 s sans décision. Correctif (XS) : `NightLengthSeconds` 180 → 120 avec `ExitOpenSeconds` 45 (à re-mesurer) ou fin anticipée : dans `ResolveG1/G2`, si les deux statuts ne valent ni 0 ni 1, appeler `Dawn`. Un seul `Branch`.

**P1-7. Moral = probabilité d'obéir, caché.** Preuve : `OrderG1` : tirage `RandomFloat × 100 ≥ moral` ; énergie débitée avant le tirage. Moral typique à l'ouverture : 20–40 %. Correctif (S) : texte du bouton « Guider G1 vers B4 · chance 40 % » (valeur déjà lue pour `GroupReadout`).

**P1-8. Survivants, évacuation, aube : rien au poste.** Voir (c). Correctif (S) : le bandeau de phase (P0-3) passe en jaune 3 s sur chaque changement de statut ; `GM` joue un son 2D (P1-4).

**P1-9. Verrou de B3–B4 (sortie) possible et non signalé en mode B.** Le levier de B3–B4 verrouille la sortie (`ExitDoorLocked`) ; seul le briefing de `WBP_Main3D`, masqué, le déconseille. Correctif (XS) : étiquette du levier « B3–B4 · SORTIE — ne pas verrouiller » ; `GM` refuse sans coût si la relève est arrivée.

**P1-10. Terminal.** `BP_FPPawn` : Tab → `Typing` (bloque déplacement et regard), `ForwardKey` convertit `Get Key Display Name` en caractère. Aucun indicateur visible hors de l'indice de l'écran ; lettre doublée perdue non reproduite (cause probable : deux appuis de la même touche dans une même image, non confirmée). Correctif (S) : retirer le terminal de l'intro (le joueur n'en a pas besoin) ; ajouter un cadre jaune « SAISIE — Entrée valider, Tab quitter » quand `Typing` ; à terme `EditableText` natif.

**P1-11. Crédits CC BY non affichés.** Le journal du 16/12 (jour 3) demande d'afficher en jeu les crédits de James.Harness, readmftah517, CraigG124 ; aucune chaîne correspondante dans `WBP_Intro` ni `WBP_End`. Correctif (XS) : une ligne de 18 px au pied de `WBP_End`.

**P1-12. Carte par défaut = mode A.** `GameDefaultMap` = `L_Night1`. Correctif (XS) : `GameDefaultMap=/Game/Maps/L_Night1_3D` (décision du propriétaire). Aussi : `LockdownExe.uproject` modifié, bloque l'empaquetage (journal jour 4).

### P2 — à faire s'il reste du temps

- **P2-1. Donner un sens au disjoncteur.** Aujourd'hui sans effet utile en mode B. Idée minimale : « coupure d'urgence » : toutes les portes verrouillées 8 s pour 15 u, ou « réserve » : +8 u une seule fois. Un `Branch` dans `GM.ToggleCameras` renommé.
- **P2-2. Lumière d'aube et lumières d'urgence** (spec 04 §9, spec 06 §10) : non implémentées dans `BP_ZoneLight`.
- **P2-3. Noms de zones au plafond** (`Nom_B1`… à z = 480, 55 cm, intro : « sont au plafond ») : orientation et lisibilité non vérifiées. Idée : flèches « → B2 » au-dessus des cadres de portes.
- **P2-4. Posture des survivants selon le moral** (spec 07) : absente.
- **P2-5. Survivants qui traversent une porte verrouillée** (journal jour 2) : conséquence visible sans lien avec la règle.
- **P2-6. Mode A** : `WBP_Main` modifié non commité ; son briefing demande d'« envoyer les deux ordres radio dès le départ », ce qui est faux depuis la relève à 70 s (`WBP_Main3D.GuideLine2`, copie masquée). Non joué dans cet audit.

---

## (e) Plan d'action jusqu'au 20 décembre minuit

Tailles : XS < 1 h, S 1–2 h, M 3–5 h, L ≈ 1 jour. Le jour 4 (20/12) est réservé à la recette humaine et à l'empaquetage.

| # | Quand | Contenu | Taille | Risque |
|---|---|---|---|---|
| 1 | 17/12 matin | **Débloquer** : P0-1 (disjoncteur sans coût en mode B, texte d'intro), P0-2 (`DT_Balance` 20 s / 45 s, `story_test` et textes « environ une minute »), P1-3 (troncature). Relancer `story_test` P=0/1, `j3_test` obj. | S | Faible ; données surtout |
| 2 | 17/12 après-midi | **Dire quoi faire** : P0-3 (bandeau de phase, ligne d'infection par zone, intro en 4 lignes), P0-4 (étiquette de talkie, boutons grisés). | M | Moyen (graphe `RefreshState` dense) |
| 3 | 18/12 | **Rendre les événements perceptibles** : P1-4 (sons), P1-7 (chance d'obéir), P1-8 (bandeau jaune), P1-9, P1-2 (tailles), P2-2 (aube et énergie basse dans `BP_ZoneLight`). | M–L | Faible |
| 4 | 19/12 matin | **Garde-fous** : P1-1 (Échap), P1-10 (indicateur de saisie, terminal retiré de l'intro), P1-5 (appels), P1-6 (fin anticipée ou 120 s), P1-11 (crédits), P1-12 (carte par défaut, `.uproject`). | M | Faible |
| 5 | 19/12 après-midi et 20/12 | **Recette humaine** : trois testeurs qui n'ont jamais vu le jeu, sans aide, 2 parties chacun, notes ; relancer `sim.py S=mc` (voir `%TEMP%\audit`), corriger les deux plus gros blocages, empaqueter depuis une copie propre, mettre à jour `docs/journal.md`. Cible : 70 % des débutants atteignent l'aube en 2 parties. | L | Dépend des retours |

Dépendance : l'étape 1 change l'équilibrage, donc la mesure `sim.py` (étape 5) doit utiliser les nouvelles valeurs.

---

## (f) Ce que je n'ai pas pu vérifier

- **Aucune entrée réelle** (consigne : pas de simulation de clavier ou de souris) : Entrée sur l'intro, visée à 250 cm, E contre clic, Tab, saisie du terminal, lettre doublée, focus.
- **Sons non écoutés** : durées lues dans les assets, pas le volume ni l'atténuation de `PlaySoundAtLocation` (je ne sais pas si l'alarme de `BP_ZoneLight` s'entend depuis B1).
- **Lisibilité en jeu** : jugée sur des calculs d'angle et sur des captures anciennes (`s6_wall2.png`, `j3_desk.png`, `j3_red2.png`, `j2_intro.png`, antérieures à la suppression du cube « Bureau » et au dernier texte d'intro). Pas de nouvelle capture.
- **Simulation** : actions instantanées (pas de marche, pas de lecture, `SetPlayerZone` forcé pour les leviers), 5 à 8 parties par ligne, hasard non fixé ; les écarts de quelques parties ne sont pas significatifs. Le sens du résultat (défaite dominante avec 70 s / 8 s) est net ; les pourcentages exacts non. Le mode A n'a pas été joué.
- **Propagation de l'infection** : seule la graine aléatoire par défaut a été utilisée ; la mortalité avant 72 s (8/30) peut varier.
- **Éditeur** : j'ai lancé `UnrealEditor-Cmd` en séquence (aucun résidu : plus aucun processus `UnrealEditor-Cmd` à la fin). L'éditeur graphique du propriétaire (PID 38232) était ouvert et n'a pas été touché ; les lectures portent sur les fichiers sur disque, qui peuvent différer de modifications non enregistrées. `git status` identique avant/après.
- **Orientation et lisibilité des noms de zone au plafond**, rendu de l'écran mural avec les lumières rouges, contraste du texte vert foncé sur les boutons verts (visible sur `s6_wall2.png`, à confirmer en jeu).
