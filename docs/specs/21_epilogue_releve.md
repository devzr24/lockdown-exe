# 21 · Épilogue « La relève à B4 » (jouable)

**État : monté et testé le 2026-12-21 dans `L_Night1_3D`.** Présent dans le paquet Windows 13.

Cette version remplace le plan fixe prévu au départ (caméra imposée, `BP_EpilogueStage`, `WBP_Epilogue`, passage par une touche). Rien de ce plan n'a été programmé ; sa description reste dans l'historique Git (`57610ae`).

![Marche vers le sas](../captures/epilogue_920_marche_sas_b4.png)
![Cinq personnes dans la cour](../captures/epilogue_920_cour_cinq.png)

Après la nuit, le joueur garde la main. Il rejoint la cour à pied par B4, retrouve les personnes évacuées, entend la relève, puis le bilan s'ouvre.

## 1. Périmètre
- Mode 3D (`GS.ControlMode` = 1), si au moins une personne est arrivée à B4. Sinon, le bilan s'ouvre directement.
- La condition ne dépend pas de la ligne de réglages : l'épilogue vaut aussi pour `Night1` en 3D. Ce cas n'a pas de test dédié.
- Le mode A garde sa fin actuelle.
- L'épilogue lit un résultat figé. Il ne change ni statut, ni énergie, ni infection, ni heure de fin.

## 2. Déroulé
| `SeqState` | Moment |
|---:|---|
| 4 | Sas ouvert, objectif « Rejoindre la cour par B4 », HUD de nuit masqué |
| 5 | Arrivée dans la cour : réplique de la relève, 2,5 s (6 s avant le 2026-12-22) |
| 6 | Bilan (`WBP_End`) |

Si la nuit se termine loin de B3, un fondu au noir replace le joueur en B3, face à la plaque du sas. S'il est déjà en B3, il n'y a pas de fondu.

| Sauvés | Sous-titre |
|---:|---|
| 5 | « B4, ici la relève. Les cinq sont avec nous. » |
| 3 | « B4, ici la relève. Trois personnes prises en charge. » |
| 2 | « B4, ici la relève. Deux personnes prises en charge. » |

Seules les personnes évacuées sont dans la cour : G1 compte deux civils, G2 trois. Ce sont les mêmes modèles que dans l'aile.

## 3. Variables
| Où | Nom | Type | Défaut | Rôle |
|---|---|---|---|---|
| `GS_Lockdown` | SeqState | Integer | 0 | étape publiée (1 à 3 : [prologue](23_prologue_foret.md)) |
| | SeqSubtitle, SeqObjective | String | vide | textes affichés |
| | SeqFade | Boolean | false | écran noir |
| | RescuedCount | Integer | 0 | tailles des groupes au statut Evacuated |
| `GM_Lockdown` | NightEnd | Real | 0 | heure réelle de fin, lue par le bilan |
| | SeqFadeSeconds | Real | 0,5 | durée du fondu |
| | SeqArriveSeconds | Real | 2,5 | entre l'arrivée et le bilan |
| `BP_SeqZone` | EventName (modifiable) | String | vide | `CourB4` pour la cour |
| `BP_Rescued` | GroupId (modifiable) | String | G1 | groupe de la personne |
| | IdleAnim | AnimationAsset | MM_Idle | animation d'attente |
| `BP_Survivor` | DeadMat (modifiable) | Material | MI_Surv_Dead | vide : la personne garde ses vêtements |

Les deux durées sont des réglages de mise en scène, sans effet sur la partie : elles ne sont pas dans `DT_Balance`.

## 4. Fonctions et ordre des nodes
**`GM.StartEpilogue`**, appelée par `ChooseEnding` avant chaque notification
1. Calculer `RescuedCount`.
2. Sortir si le mode n'est pas 3D, si personne n'est sauvé ou si `SeqState` ≥ 4.
3. `SeqState` = 4, `ExitDoorLocked` faux, objectif.
4. Si `PlayerZoneId` ≠ 3 : `SeqFade` vrai, puis `PlaceForEpilogue` après `SeqFadeSeconds`.

**`GM.PlaceForEpilogue`** : place le joueur au `TargetPoint` de B3 et lève le fondu. Si le repère manque, le fondu est levé quand même.

**`GM.SequenceEvent('CourB4')`** : en état 4 et hors fondu → état 5, réplique, minuteur `SeqArriveSeconds` vers `FinishEpilogue`.

**`GM.FinishEpilogue`** : état 5 → état 6, notifier.

**`GM.Dawn`** écrit `NightEnd`.

**`WBP_End.Refresh`** attend tant que `SeqState` vaut 4 ou 5. « Aube atteinte » compare `NightEnd` à la durée de la nuit, donc la marche ne compte pas. `FocusReplay` redonne le focus à « Rejouer » 0,05 s après l'ouverture.

## 5. Événements et dispatchers
Aucun nouveau dispatcher : `GS.OnStateChanged` suffit. Pas d'Event Tick.

- `BP_SeqZone` transmet l'entrée du joueur au GameMode.
- `BP_Rescued` devient visible et solide si `SeqState` ≥ 4 et si son groupe est évacué.
- `WBP_Sequence` affiche objectif, sous-titre et invite, et pilote le fondu par la caméra. Il est créé par `PC.ShowScreens` (ZOrder 4).
- `WBP_Hud` est masqué de l'état 1 à l'état 5.

## 6. Décor
La scène se joue dans la cour de la [spec 22](22_trajet_b4_cour.md). Acteurs ajoutés, tag `LK_Epi_Jeu`, dossier `Epilogue_jouable` : coin d'hôpital en B4, repère `Epi_Depart` (2560, 600), zone `Epi_Zone_Cour` (y 3565), cinq civils, un projecteur sur le portique.

L'ancien décor séparé `LK_Epilogue`, à (12000, 1200, 0), n'est plus utilisé. Il reste dans la carte, lumières éteintes, tant que le propriétaire n'a pas accepté sa suppression.

## 7. Juice
- **Visuel :** ouverture du sas, projecteur sur les visages, civils animés avec un décalage entre eux.
- **Sonore :** `SW_Radio_Static` au début de la réplique.
- **Non fait :** pluie, ciel d'aube et ambiance dans la cour.
- **Sans son :** la réplique est sous-titrée.

## 8. Ordre de montage
Éditeur fermé, copie de sauvegarde avant chaque script.

1. `tools/author/seq_step1.py` à `seq_step9.py`.
2. `tools/assets/glb_civils.py`, `glb_civils_rig.py`, puis `tools/author/imp_glb.py` : civils.
3. `tools/author/civ_step1.py` à `civ_step4.py` : squelette, vêtements, carte, animation.
4. `tools/author/hopital_mat.py`, puis `tools/tests/exit_step3.py` et `exit_step4.py` avec `EXIT_SAVE=1`.

## 9. Comment tester
| `seq_epi_test.py` | Cas |
|---|---|
| `C=all` | 5 sauvés, joueur en B3 |
| `C=cour` | 5 sauvés, joueur déjà dehors |
| `C=g1` | 2 sauvés, joueur loin |
| `C=g2` | 3 sauvés, après le choix final |
| `C=miss` | personne, bilan direct |
| `C=all PARCOURS=1` | du sentier au bilan |

Le test marche réellement de B3 à la cour, vérifie que l'énergie, l'infection et le chrono sont figés, puis clique sur « Rejouer ».

**Non vérifié :** paquet, manette, `Night1` en 3D, partie complète jouée par une personne.

## Finition de la cour et de B4 (2026-12-22)
- Les arbres en cônes de la cour sont masqués et remplacés par des instances de `Pin_A` à `Pin_D`, aux mêmes places, sans collision (`cour_step1.py`).
- `Epi_Projecteur_Civils` : 500 lm au lieu de 1300, pour garder les visages lisibles.
- `Compteur_B4` est passé sur le mur clair du fond, en (3230, 2318, 262), échelle 1,8 : visible dès l'entrée de B4 (`cour_step2.py`). Comptage inchangé.
- Essai : `finition_tour.py C=cour`.
