# 21 · Épilogue « La relève à B4 » (un seul plan)

**État : étape 1 (décor) montée et réglée sur captures le 2026-12-21, avec `tools/tests/epi_step1.py`. Aucun Blueprint n'est fait : la scène ne se joue pas encore.** Les durées du §2 restent des calculs.

![Nuit, cinq silhouettes provisoires](../captures/epi_nuit_5.png)

Après la nuit et avant le bilan, un plan fixe montre les survivants confirmés sortir du sas B4 et se regrouper dans la cour. La relève confirme par radio, puis `WBP_End` s'ouvre. Durée : 8 à 10 s selon l'effectif.

## 1. Périmètre

- `L_Night1_3D`, nuit Exploration (`GS.ExploActive` vrai). `Night1` et le mode A (`WBP_Main`) gardent leur fin actuelle.
- La scène se joue si au moins un groupe est au statut `Evacuated` (3). Sinon, le bilan s'ouvre directement, comme aujourd'hui.
- `GM_Lockdown` et `GS_Lockdown` ne sont pas modifiés. La scène lit un résultat déjà figé et ne change ni statut, ni compteur, ni texte du bilan.
- Hors périmètre : couloir d'hôpital, insert sur le serveur, voix enregistrée, `pine_tree_01`.

## 2. Déroulé

| Repère | Image | Son |
|---|---|---|
| 0 s | Fondu depuis le noir (0,3 s). Cour vide, pluie, sas fermé, voyant vert. | Vent |
| 0,3 à 1,3 s | Le sas s'ouvre. La lumière intérieure tombe sur l'asphalte. | `SW_Door_Open` |
| dès 0,5 s | Les silhouettes sortent une par une, toutes les 0,6 s, et rejoignent leur place. | Vent |
| dernière arrivée | La dernière silhouette pivote vers le sas (0,3 s), puis tous restent immobiles. | |
| + 0,3 s | Sous-titre de la relève, tenu 3 s. | `SW_Radio_Static` au début |
| + 3,3 s | Fondu au noir (0,3 s), puis `WBP_End`. | Son actuel du bilan |

Durées attendues, à 150 cm/s sur le trajet du §5 :

| Sauvés | Groupes | Dernière arrivée | Fin de la scène |
|---:|---|---:|---:|
| 5 | G1 et G2 | 6,6 s | 10,2 s |
| 3 | G2 | 5,8 s | 9,4 s |
| 2 | G1 | 4,8 s | 8,4 s |

Le sous-titre dépend de la dernière arrivée, pas d'un temps absolu.

### Répliques

| Sauvés | Sous-titre |
|---:|---|
| 5 | « B4, ici la relève. Les cinq sont avec nous. » |
| 3 | « B4, ici la relève. Trois personnes prises en charge. » |
| 2 | « B4, ici la relève. Deux personnes prises en charge. » |

Le sort des absents est laissé au bilan. À 2 ou 3 sauvés, les places vides restent vides : ne pas recentrer le groupe ni la caméra.

### Nuit ou aube

`Dawn` = temps écoulé ≥ `GM.NightLengthSeconds` − 0,5, avec temps écoulé = `GetTimeSeconds` − `GM.NightStart`, calculé une seule fois au lancement.

**Ne pas utiliser `EvacDirect` ni `Remaining`.** `EvacDirect` ne vaut vrai qu'à 5 sur 5. Or `CheckEarlyEnd` termine aussi la nuit avant l'aube quand un groupe est évacué et l'autre mort et que l'énergie est sous `RelayCost` (12). `Remaining` retombe à 0 à la fin directe ([coordination](../coordination_claude_codex.md)).

| Cas | Lumière |
|---|---|
| Nuit | Projecteur chaud et lumière du sas dominants |
| Aube | Même base, projecteur réduit de moitié, contre-jour froid derrière les pins |

## 3. Blueprints

### `BP_EpilogueStage` (nouveau, Actor, un exemplaire dans `L_Night1_3D`)

Il porte la caméra, la porte, les silhouettes, les lumières et les sons. Il exécute la scène et ne décide rien. Pas de Tick.

Les silhouettes sont des composants propres à la scène. Ne pas déplacer les `BP_Survivor` : ils réagissent à `OnStateChanged` et gèrent déjà leur arrivée.

| Variable | Type | Défaut | Rôle |
|---|---|---|---|
| WalkSpeed (modifiable) | Real | 150 | cm/s, comme `BP_Survivor.Speed` |
| ExitGap (modifiable) | Real | 0,6 | secondes entre deux sorties |
| FirstExitDelay (modifiable) | Real | 0,5 | avant la première sortie |
| LineDelay (modifiable) | Real | 0,3 | entre la dernière arrivée et le sous-titre |
| LineHold (modifiable) | Real | 3,0 | tenue du sous-titre |
| MaxDuration (modifiable) | Real | 14 | sécurité : fin forcée |
| StartPoint, ViaPoint (modifiables) | Vector | voir §5 | départ caché, puis seuil |
| Marks (modifiable) | Vector (tableau) | voir §5 | cinq places, dans l'ordre de sortie |
| Active | Integer (tableau) | vide | indices des silhouettes à jouer |
| Legs | Integer (tableau) | 0 | étape de chaque silhouette : 0 cachée, 1 vers le seuil, 2 vers sa place, 3 arrivée |
| NextExit | Integer | 0 | prochaine silhouette à faire sortir |
| ArrivedVisual | Integer | 0 | silhouettes arrivées |
| Playing | Boolean | false | scène en cours |

Ces durées sont des réglages de mise en scène, sans effet sur la partie : elles restent sur l'acteur, comme `BP_Survivor.Speed`, et non dans `DT_Balance`.

| Fonction | Entrées | Rôle |
|---|---|---|
| Play | G1Saved (Bool), G2Saved (Bool), Dawn (Bool), Reduced (Bool) | prépare et lance |
| ApplyLook | Dawn, Reduced | lumières et pluie |
| ReleaseNext | | fait sortir la silhouette suivante |
| WalkStep | | avance les silhouettes (minuteur 0,02 s) |
| OnAllArrived | | pivot de la dernière, puis minuteur `LineDelay` |
| StartLine | | son radio, `OnLineStarted`, minuteur `LineHold` |
| Stop | | arrête tous les minuteurs et les sons, éteint les lumières ; sans effet si `Playing` est faux |

Dispatchers : `OnLineStarted`, `OnStageFinished`.

**Ordre des nodes principaux**
1. `BeginPlay` → silhouettes cachées → lumières éteintes.
2. `Play` → `Playing` vrai → remplir `Active` (G2 : indices 0 à 2 ; G1 : indices 3 et 4) → `ApplyLook` → lumières allumées → minuteur d'ouverture du sas → minuteurs `ReleaseNext`, `WalkStep` et `MaxDuration`.
3. `ReleaseNext` → afficher la silhouette au `StartPoint` → animation de marche → étape 1 → si `NextExit` atteint la longueur de `Active`, arrêter ce minuteur.
4. `WalkStep` → For Each `Active` → `VInterpTo_Constant` vers `ViaPoint` puis `Marks` → orienter vers la cible → à l'arrivée : `MM_Idle`, étape 3, `ArrivedVisual` + 1 → si `ArrivedVisual` = longueur de `Active` : arrêter le minuteur → `OnAllArrived`.
5. `StartLine` → `LineHold` écoulé → `Stop` → `OnStageFinished`.
6. `MaxDuration` écoulé → `Stop` → `OnStageFinished`.

### `WBP_Epilogue` (nouveau)

| Widget | Type | Rôle |
|---|---|---|
| Fade | Image noire plein écran | fondus d'entrée et de sortie (animations UMG de 0,3 s) |
| LineText | TextBlock | sous-titre, centré en bas |
| SkipText | TextBlock | « E · Passer », en bas à droite, visible dès que le passage est permis |

Police `F_ShareTechMono`. Marges et taille du sous-titre reprises de `WBP_Hud.SubtitleText`. Pas de tiret demi-cadratin : il s'est déjà affiché en carré avec un `TextRender`.

Fonctions : `ShowLine(Saved : Integer)` choisit la réplique, `ShowSkip`, `FadeIn`, `FadeOut`.

### `PC_Lockdown`

| Variable | Type | Défaut | Rôle |
|---|---|---|---|
| EpilogueState | Integer | 0 | 0 pas joué, 1 en cours, 2 terminé |
| SkipAllowed | Boolean | false | vrai après 1 s |
| Stage | BP_EpilogueStage (réf.) | vide | acteur trouvé au lancement |
| EpilogueWidget | WBP_Epilogue (réf.) | vide | |

Dispatcher : `OnEpilogueDone`.

`RequestEpilogue() → Playing (Boolean)` :
1. `EpilogueState` = 1 → renvoyer vrai. `EpilogueState` = 2 → renvoyer faux.
2. Lire `GS.ExploActive` et les statuts de `Group` et `SecondGroup`. Calculer l'effectif sauvé avec les tailles des groupes au statut 3, comme `WBP_End`.
3. Hors Exploration, effectif 0 ou `BP_EpilogueStage` absent → `EpilogueState` = 2 → renvoyer faux. **Le bilan s'ouvre donc toujours, même si la scène manque.**
4. `EpilogueState` = 1 → calculer `Dawn` → ignorer déplacement et regard → masquer `WBP_Hud` → créer `WBP_Epilogue` (ZOrder 8) → lier les dispatchers → `SetViewTargetWithBlend` (durée 0) vers la scène → `Stage.Play` → minuteur de 1 s pour `SkipAllowed` → renvoyer vrai.

`FinishEpilogue()`, appelée par `OnStageFinished` et par le passage :
1. `EpilogueState` ≠ 1 → sortir (évite un double appel). Sinon `EpilogueState` = 2.
2. `Stage.Stop` → `FadeOut` → retirer `WBP_Epilogue` → `OnEpilogueDone`.

La caméra reste sur la cour, sous le bilan. `Replay` recharge la carte et remet tout à zéro.

`SkipEpilogue()` : si `EpilogueState` = 1 et `SkipAllowed` → `FinishEpilogue`. Touches : E, Entrée, Échap, clic gauche, bouton bas de la manette. Pendant la scène, Échap passe l'épilogue et n'appelle pas `OpenPause`. Les autres touches de jeu sont sans effet.

Le délai de 1 s est nécessaire : le 5 sur 5 se déclenche juste après l'appui sur E qui envoie le dernier groupe.

Passer la scène n'est pas une action de jeu : cela reste dans le PC, comme la pause.

### `WBP_End.Refresh`

Une seule insertion, juste après la condition existante (`Finished`, pas `FinalDecision`, pas `Shown`) et **avant** `Shown` = vrai :

`PC.RequestEpilogue` → Branch : vrai → sortir ; faux → suite actuelle inchangée.

Dans `Construct`, lier `PC.OnEpilogueDone` à `Refresh`. Le rappel trouve `EpilogueState` = 2 et ouvre le bilan. Plusieurs `OnStateChanged` pendant la scène ne la relancent pas.

## 4. Assets

| Élément | Source | État |
|---|---|---|
| Asphalte, béton, pins, lampe, voyant | `Environment/Exterior/Materials/M_Ext*` | présents |
| Clôture, interphone | `Exterior/Fence`, `Exterior/Intercom` | présents |
| Porte, sol et murs intérieurs | Megakit (`Platforms/Door_DarkMetal`, `Walls`) | présents |
| Pluie | `M_ExtRain` | présent ; licence de la texture à vérifier avant diffusion |
| Ciel | `M_ExtSkyCour` (nuit), `M_ExtSkyAube` (aube) | présents |
| Lampe, soubassement | `M_ExtLampNuit`, `M_ExtSoubassement` | présents |
| Silhouettes | Même maillage et mêmes teintes que les `BP_Survivor` de la carte (`MeshAsset`, `MI_Surv_G1`, `MI_Surv_G2`) | présents |
| Animations | `MF_Unarmed_Walk_Fwd`, `MM_Idle` | présentes |
| Sons | `SW_Door_Open`, `SW_Radio_Static`, `SW_Amb_Joth_Depths` | présents |

Aucun import. Le crédit de l'interphone Eltis (Yo.Ri, CC BY 4.0) figure déjà dans les crédits.

## 5. Décor et cadrage

La cour de B4 n'existe que dans `L_MainMenu`, et celle de `L_Night1_3D` est devant B1. Il faut donc monter un petit décor séparé dans `L_Night1_3D`, hors de vue : origine proposée (12000, 1200, 0). Acteurs tagués `LK_Epilogue`, dossier `Epilogue`, script rejouable sur le modèle de `court_step1.py`.

Repère local : porte centrée en (0, 0, 0), façade à Y = 0, cour vers −Y. La droite de l'écran est vers −X.

| Élément | Réglage de départ |
|---|---|
| Caméra | (120, −900, 170), tangage −3°, yaw 90°, FOV 60°, 16:9 contraint |
| Façade | X de −450 à 300 (à 700, elle cachait les pins, le ciel et la clôture), haut. 500, **avec une ouverture réelle de 180 × 260** (pas le bloc plein du menu) |
| Porte | Megakit, coulisse de 190 vers +X derrière la façade en 1 s |
| Plaque « SAS B4 », interphone | Plaque claire, texte sombre ; interphone comme `court_step1.py` |
| Auvent | Tôle ondulée en formes simples sur deux poteaux (x ±190, y −225) |
| Intérieur | Boîte de 500 × 300 derrière l'ouverture, murs unis blancs et soubassement vert (`M_ExtSoubassement`), une lumière (les panneaux Megakit plaçaient un pilier au milieu de l'ouverture) |
| Départ caché `StartPoint` | (170, 150, 0), derrière le jambage |
| Seuil `ViaPoint` | (0, 20, 0) |
| Projecteur | Au-dessus de la porte, plus une lumière chaude large couvrant X de −50 à 350 vers Y = −320 |
| Clôture, pins, ciel | Clôture sur le bord gauche du cadre ; pins et ciel visibles au-dessus et à gauche de la façade |
| Pluie | Plan `M_ExtRain` refait face à cette caméra, entre elle et le groupe |

Places `Marks`, dans l'ordre de sortie (la plus éloignée du sas d'abord, pour éviter les croisements) :

| Indice | Silhouette | Position |
|---:|---|---|
| 0 | G2 | (310, −330, 0) |
| 1 | G2 | (235, −300, 0) |
| 2 | G2 | (160, −340, 0) |
| 3 | G1 | (65, −290, 0) |
| 4 | G1 | (−10, −320, 0) |

- L'auvent actuel (260 × 80 cm au plus) est trop petit pour cinq personnes : le groupe se tient dans la lumière, pas dessous.
- Partir des intensités de `court_step1.py`, pas de celles du menu : les deux cartes n'ont pas la même exposition.
- Lumières éteintes hors de la scène. Aucune collision nécessaire.

**Alternative à trancher avant l'étape 2.** Depuis la [spec 22](22_trajet_b4_cour.md), une vraie cour existe derrière B4. Y jouer l'épilogue supprimerait ce décor séparé, mais il manque un vantail au seuil, le ciel d'aube et la pluie.

## 6. Juice et confort

- **Visuel :** ouverture du sas et nappe de lumière sur l'asphalte, pluie dans le faisceau, dernier regard vers le sas, contre-jour d'aube.
- **Sonore :** porte, vent à 0,3 pendant la réplique, grésillement radio. Pas d'effet de réussite pendant la scène : `WBP_End` joue déjà le sien.
- **Effets réduits (`GS.ReduceEffects`) :** pluie masquée. Fondus et lumières inchangés, sans clignotement.
- **Sans son :** la réplique est toujours sous-titrée.
- **Couleur :** G1 et G2 se distinguent aussi par leur position et leur nombre.

## 7. Ordre de montage

Éditeur fermé, sauvegarde du `.uasset` visé avant chaque script, un changement par script.

1. Décor dans `L_Night1_3D`, sans Blueprint. Capture à 1280 × 720 pour valider le cadre.
2. `BP_EpilogueStage`, posé dans la carte.
3. `WBP_Epilogue`.
4. `PC_Lockdown` : fonctions, dispatcher et touches.
5. `WBP_End` : insertion dans `Refresh` et liaison dans `Construct`. **C'est l'étape qui active la scène.**

Retour arrière : restaurer `WBP_End` suffit à retrouver la fin actuelle.

## 8. Comment tester

### Script `epilogue_test.py` (PIE, ligne `Night1_Explo`)

| Cas | Attendu |
|---|---|
| 5 sur 5 | Cinq silhouettes, réplique « Les cinq », puis bilan avec 5 / 0 / 0 |
| G1 seul, puis aube | Deux silhouettes, `Dawn` vrai |
| G2 seul, puis aube | Trois silhouettes, `Dawn` vrai |
| G1 évacué, G2 mort, énergie < 12 | Deux silhouettes, `Dawn` **faux** |
| Personne à B4 | Aucune scène, bilan immédiat |
| Tous morts | Aucune scène, bilan immédiat |
| Passage à 0,5 s puis à 1,5 s | Refusé, puis bilan ouvert une seule fois |
| `NotifyStateChanged` appelé trois fois pendant la scène | Scène non relancée, bilan toujours masqué |
| `BP_EpilogueStage` retiré | Bilan immédiat |
| Rejouer après la scène | Carte rechargée, `EpilogueState` = 0, joueur mobile |
| Ligne `Night1` | Aucune scène, fin inchangée |

Régressions : `end_texts_test.py`, `explo_test17.py`, `explo_test18.py`, `menu25_test.py`, `b_test.py`, `d_endtest.py`. Les tests qui lisent `WBP_End` juste après un 5 sur 5 devront appeler `SkipEpilogue` ou attendre la fin de la scène.

### À la main, dans le paquet

- À 1280 × 720 et 920 × 518 : les silhouettes se comptent d'un coup d'œil, pieds visibles au-dessus du sous-titre, plaque « SAS B4 » lisible.
- Aucune silhouette n'apparaît dans l'ouverture avant de sortir. Pieds sans glissement marqué.
- Clavier, souris et manette : passage de la scène, puis focus sur « Rejouer » au bilan.
- Première image de la scène : pas de texture floue ni de saccade visible.

## 9. À régler avant ou avec cette spec

- **Textes du bilan et « Aube atteinte ».** Corrigés dans `WBP_End` le 2026-12-21 (`end_step26a.py`, [journal](../journal.md)). `WBP_End` utilise le même calcul d'aube que le §2.
- **G2 annoncé évacué, puis 2 sur 5.** Cas relevé sur Exploration-7 et non rejoué sur -8. L'épilogue le rendrait plus visible.
