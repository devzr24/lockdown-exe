# 24 · Plan de l'aile dans le HUD

**État : intégré le 2026-12-22**, avec l'accord du propriétaire. Présent dans le paquet Windows 13.

![Départ : joueur en B1, objectif en B3](../captures/plan_920_depart.png)
![G1 évacué : joueur en B4, objectif en B5](../captures/plan_920_cible_B5.png)

Un petit plan, en bas à gauche, montre où est le joueur et où aller. Deux rangées, dans le même sens que le schéma du briefing : B6 B5 B4 en haut, B1 B2 B3 en bas. L'ordre inverse du premier montage a été corrigé le 2026-12-22.

## 1. Affichage
- Zone du joueur : case verte pleine. Zone de l'objectif : contour ambre. Les deux se cumulent.
- L'infection n'est pas affichée, pour garder la surprise.
- Visible en Exploration, de `BeginShift` à la fin de la nuit. Caché pendant le prologue, l'épilogue, le bilan et avec les réglages `Night1`.
- Place : au-dessus de la bande du message radio, sans la toucher même en fenêtre étroite (920 × 720).

## 2. Variables
| Où | Nom | Type | Défaut | Rôle |
|---|---|---|---|---|
| `GS_Lockdown` | `ObjectiveZoneId` | Int | 0 | Zone de l'objectif, 0 = pas de cible claire |
| `WBP_Hud` | `PlanExplo` | Canvas Panel | caché | Le plan |
| `WBP_Hud` | `PlanIci1` à `6`, `PlanBut1` à `6` | Border | cachés | Case du joueur, contour de l'objectif |

## 3. Règle (GameMode)
`ObjectiveZoneId` est écrit juste après `ObjectiveText`, avec les mêmes conditions ; le plan et le texte disent donc la même chose.

| Fonction | Situation (Exploration) | Texte | Zone |
|---|---|---|---:|
| `SetPhase` | Phase 1 | Remettez le sas B4 en service… | 3 |
| `SetPhase` | Phase 2 | Sas en service, G1 ou G2 au choix | 0 |
| `SetPhase` | Phase 3 | Aube | 0 |
| `UpdateArrived` | G1 évacué, pas G2 | Envoyez G2 : il attend en B5 | 5 |
| `UpdateArrived` | G2 évacué, pas G1 | Envoyez G1 : il attend en B3 | 3 |
| `UpdateArrived` | Un groupe perdu, l'autre évacué | G2 est perdu. Plus personne à envoyer : attendez l'aube | 0 |
| `UpdateArrived` | Un groupe perdu, l'autre attend, sas en service | G2 est perdu. Envoyez G1 : il attend en B3 | zone de l'autre groupe |

Message radio après une perte : « 2 sur 5 en sécurité. Contact perdu avec G2. » Essai : `g2_perdu_test.py` (S=g2, g1, g2_avant, g1_avant, g2_puis, aucun, sas).

## 4. Mise à jour (WBP_Hud)
- `Refresh`, en tête : visibilité de `PlanExplo` = `ExploActive` et `ShiftStarted` et non `Finished` et `SeqState` = 0 ; puis chaque case selon `PlayerZoneId` et `ObjectiveZoneId`. Aucun calcul de règle dans le widget.
- Événement `OnZoneChanged`, lié à `GS.OnPlayerZoneChanged` (délié dans `Destruct`) → `Refresh`. Nécessaire car un changement de zone n'émet pas `OnStateChanged`. Pas de Tick. Aucun dispatcher nouveau.

## 5. Retour visuel et sonore
- Visuel : la case verte et le contour ambre changent aussitôt.
- Son : aucun son propre au plan. Le joueur change souvent de zone, un signal répété gênerait ; les changements d'objectif ont déjà leurs sons (sas, évacuation).

## 6. Montage et essais
Sur une copie, dans l'ordre : `tools/tests/plan_step1.py` (GameState, GameMode), puis `plan_step2.py` (HUD, refuse de s'appliquer deux fois) et `plan_step3.py` (sens du briefing).
- `plan_test.py` C=G1 et C=G2 : six zones, cible à chaque étape avec une vraie évacuation, masquage, infection sans effet.
- `hud_layout_test.py` : contrôle aussi le cadre du plan. Captures : `plan_tour.py`.
