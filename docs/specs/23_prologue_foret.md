# 23 · Prologue « Le sentier vers B1 »

**État : monté et testé le 2026-12-21 dans `L_Night1_3D`.** Présent dans le paquet Windows 13.

![Départ du sentier](../captures/marche20_1600_depart.png)
![Interphone et invite](../captures/prologue_920_interphone.png)

Le joueur part à pied d'une forêt de pins, de nuit. Il suit un sentier d'environ 20 secondes, reçoit un appel radio, sonne à l'interphone de l'entrée B1, traverse un couloir d'hôpital et trouve le briefing au poste. La nuit démarre ensuite comme avant.

## 1. Périmètre
- Mode 3D, ligne de réglages Exploration (`GM.ExploMode` vrai). Avec `Night1`, le briefing s'ouvre directement et le joueur est dans la cour.
- Joué une fois par session de jeu : « Rejouer » revient au briefing. Fermer puis relancer le jeu rejoue le sentier.
- Le chrono et la simulation ne démarrent qu'à `BeginShift`.
- Sans `BP_PrologueStart` dans la carte, le briefing s'ouvre directement.
- `L_MainMenu` et le mode A (`WBP_Main`) ne changent pas, sauf le texte des crédits du menu.

## 2. Déroulé
| `SeqState` | Moment | Objectif affiché | Suite |
|---:|---|---|---|
| 1 | Sentier, porte fermée | Suivre le sentier jusqu'à l'entrée B1 | Interphone |
| 2 | Interphone validé, porte ouverte | Prendre la lampe sur le banc, puis rejoindre le poste ; « Rejoindre le poste » une fois la lampe prise (facultative, [spec 26](26_lampe_torche.md)) | Zone `Poste` |
| 3 | Briefing (`WBP_Intro`) | aucun | Bouton du briefing, donc `BeginShift` |
| 0 | Nuit | HUD de nuit | |

Les valeurs 4 à 6 appartiennent à l'épilogue ([spec 21](21_epilogue_releve.md)).

| Déclencheur | Réplique (sous-titre et grésillement) |
|---|---|
| Zone `RadioForet`, une seule fois, en état 1 | « Vous m'entendez ? On est cinq dans l'aile. Le sas B4 est hors tension. » |
| Interphone, en état 1 | « Vous êtes à B1 ? Entrez. Le poste est au bout du couloir. » |

## 3. Variables
| Où | Nom | Type | Défaut | Rôle |
|---|---|---|---|---|
| `GS_Lockdown` | SeqState | Integer | 0 | étape publiée, sans décision |
| | SeqSubtitle, SeqObjective | String | vide | textes affichés par `WBP_Sequence` |
| `GM_Lockdown` | SeqSubtitleSeconds | Real | 7,0 | durée d'une réplique |
| | SeqRadioDone | Boolean | false | l'appel n'est joué qu'une fois |
| `GI_Lockdown` | PrologueSeen | Boolean | false | sentier déjà joué dans cette session |
| `PC_Lockdown` | BriefingShown | Boolean | false | un seul briefing |
| `BP_SeqZone` | EventName (modifiable) | String | vide | nom transmis au GameMode |
| `BP_PrologueDoor` | OpenYaw (modifiable) | Real | 100 | angle ouvert |
| | Closed | Boolean | false | état affiché |

`SeqSubtitleSeconds` est un réglage de mise en scène, sans effet sur la partie : il reste sur le GameMode et non dans `DT_Balance`.

## 4. Fonctions et ordre des nodes
**`GM.StartPrologue`**, appelée à la fin de `PC.ShowScreens`
1. Sortir si `Ready` est faux, si la nuit a commencé ou si `SeqState` ≠ 0.
2. Chercher `BP_PrologueStart`, lire `GI.PrologueSeen`.
3. Hors Exploration, repère absent ou sentier déjà joué : `SeqState` = 3, notifier.
4. Sinon : téléporter le joueur au repère, orienter la vue, écrire l'objectif, `SeqState` = 1, notifier.

**`GM.SequenceEvent(Name)`** : seul point d'entrée des zones et de l'interphone
- `RadioForet` : état 1 et `SeqRadioDone` faux → réplique.
- `Interphone` : état 1 → état 2, objectif, réplique.
- `Poste` : état 2 → état 3, `PrologueSeen` vrai, textes vidés.
- Tout autre cas est sans effet. `Poste` avant l'interphone est donc ignoré.

**`GM.ClearSubtitle`** : minuteur de `SeqSubtitleSeconds` ; sans effet dès l'état 4.

**`GM.BeginShift`** : remet `SeqState` à 0, vide les textes et écrit `PrologueSeen`, même s'il est appelé directement. Si le cast vers `GI_Lockdown` échoue, la nuit démarre quand même.

**`GM.UpdateFocusPrompt`** : « E · Appeler » sur l'interphone, en état 1 seulement.

**`PC.ShowBriefing`** : crée `WBP_Intro` (ZOrder 9), passe en mode interface, donne le focus. Appelée quand le GameState publie l'état 3.

## 5. Événements et dispatchers
Aucun nouveau dispatcher : tout passe par `GS.OnStateChanged`. Pas d'Event Tick.

| Acteur ou widget | Rôle |
|---|---|
| `BP_PrologueStart` | repère de départ |
| `BP_SeqZone` | entrée du joueur → `GM.SequenceEvent(EventName)` |
| `BP_Intercom` | `Interact` → son, puis `GM.SequenceEvent('Interphone')` ; voyant orange en état 1, vert ensuite |
| `BP_PrologueDoor` | fermée et bloquante en état 1, ouverte et sans collision sinon |
| `BP_FPPawn.PointerPress` | cast `BP_Intercom` ajouté après `BP_ChoiceSwitch` |
| `WBP_Sequence` | objectif, sous-titre, invite ; `WBP_Hud` masqué de l'état 1 à l'état 5 |

## 6. Décor
Acteurs tagués `LK_Prologue`, dossier `Prologue`, noms en `Pro_`.

| Élément | Réglage |
|---|---|
| Sentier | 237 m de décor, tracé dans `pathgeo.py` ; joueur à 400 cm/s, 600 en courant ([spec 25](25_attaque_infectes.md), section 8), sans limite d'endurance |
| Départ | à 153 m de la cour (`pathgeo.DEPART`), depuis le 2026-12-22 : environ 40 s en marchant, à la demande du propriétaire ; plaque « ENTRÉE B1 » et limite invisible déplacées avec lui |
| Végétation | pins (4 modèles), herbes (2) et rochers (2) en instances, sans collision ; limites invisibles à 360 cm du tracé |
| Balises | une tous les 19 m, lumière chaude |
| Lune | directionnelle, canal d'éclairage 1 seulement : l'intérieur n'est pas éclairé |
| Cour B1 | acteurs `LK_Court` et `Joueur` reculés une seule fois de (80, −1262), tag `LK_CourReculee` |
| Façade | y −1322, porte en x 280, ouverture de 118 cm |
| Portail | ouvert, x 322 à 518 |
| Entrée | auvent en tôle, plaque « ENTRÉE B1 », interphone en (380, −1328, 140) |
| Couloir | `SM_Couloir_B1`, environ 12 m, relie la façade à l'ouverture d'origine de B1 |
| Zones | `RadioForet` en (820, −3040), `Poste` en (210, 420) |

`SM_Couloir_B1` est une copie du module du pack, ouverte aux deux bouts ; l'original n'est pas modifié. L'ancien auvent, les anciennes plaques, les pins coniques et les anciens panneaux de ciel de la cour sont masqués, pas supprimés.

## 7. Juice
- **Visuel :** ombres de lune, balises, herbes qui bougent, voyant orange puis vert, porte qui s'ouvre.
- **Sonore :** `SW_Radio_Static` à chaque réplique, `SW_UI_Click` à l'interphone, `SW_Door_Open` à l'ouverture.
- **Non fait :** ambiance de forêt. Aucun son de vent en forêt n'est disponible dans le projet.
- **Sans son :** chaque réplique est sous-titrée.

## 8. Ordre de montage
Éditeur fermé, copie de sauvegarde avant chaque script, essai sur une copie du projet d'abord.

1. `tools/author/seq_step1.py`, `seq_step3.py`, `seq_step5.py` à `seq_step7.py` : socle commun avec l'épilogue.
2. `seq_step10.py` : `BP_PrologueStart`, `BP_Intercom`, `BP_PrologueDoor`.
3. `seq_step11.py` à `seq_step14.py` : GameInstance et GameMode, visée, invite, PlayerController.
4. `seq_step15.py` : `PrologueSeen` dans `BeginShift`. `seq_step16.py` : crédits.
5. `tools/assets/glb_textures.py`, puis `glb_foret.py` : textures et maillages de forêt.
6. `tools/tests/pro_step1.py` avec `GEO=1` : import, matériaux, couloir.
7. `tools/tests/pro_save.py` : acteurs de la carte. Rejouable. `pro_step2.py` seul ne sauvegarde pas.
8. `tools/tests/marche_step1.py` : place le départ à 40 s de l'interphone. À relancer après l'étape 7.

## 9. Comment tester
| Script | Vérifie |
|---|---|
| `seq_pro_test.py` | logique complète, invite, porte, un seul briefing |
| `seq_pro_test.py C=direct` | `BeginShift` appelé en forêt |
| `seq_pro_test.py C=seen` | sentier déjà joué |
| `seq_pro_test.py C=walk` | vraie marche du départ au poste, temps chronométré ; `COURSE=1` : en courant |
| `seq_epi_test.py C=all PARCOURS=1` | du sentier au bilan |
| `court_test.py` | passage libre et limites de la cour |
| `pro_game.py` (en jeu) | captures à 920 × 518 |

**Mesuré par `C=walk` :** sentier en 37,8 s, appel radio à 34,7 s, briefing à 49,2 s de jeu ; en courant : 25,4 s, 23,3 s et 36,7 s. Dans les parties jouées par `jouer.py`, l'interphone est atteint en 40,4 s en marchant et 27,4 s en courant. La marche est simulée par des commandes de déplacement, avec un temps accéléré à l'exécution ; les durées sont en temps de jeu.

**Non vérifié :** paquet, manette, marche par une personne, repérage sans les balises.
