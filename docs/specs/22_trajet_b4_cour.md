# 22 · Trajet B4 → cour de service (première version jouable)

Le joueur sort de B4 à pied, passe sous un auvent et arrive dans une cour de service. Décor, collisions, éclairage et balisage dans `L_Night1_3D`. `L_MainMenu` ne change pas.

**Depuis le 2026-12-21**, l'[épilogue jouable](21_epilogue_releve.md) se termine dans cette cour. L'entrée B1 a été reculée par le [prologue](23_prologue_foret.md). Les deux captures ci-dessous datent de la première version, avant les plaques en tôle.

![Au seuil, sous l'auvent](../captures/trajet_920_04_seuil_sous_auvent.png)
![Depuis la cour, vers B4](../captures/trajet_920_05_cour_vers_B4.png)

## Variables, fonctions, événements, dispatchers
Aucun pour le trajet lui-même, pas de Tick. L'épilogue ajoute une zone `BP_SeqZone` et des civils `BP_Rescued`, décrits dans la spec 21. Le passage dépend de la porte existante `Porte_b3-b4` : la logique du sas et les conditions d'évacuation sont inchangées. Dans la cour, `PlayerZoneId` reste à 4 (dernière zone traversée).

## Tracé
B4 n'avait aucune sortie extérieure. Le mur nord est ouvert à x 2811–2991 (180 × 262 cm), presque en face de la porte B3–B4.

| Tronçon | Emprise | Contenu |
|---|---|---|
| Seuil | y 2340–2460 | cadre en béton, asphalte de plain-pied |
| Passage | x 2731–3071, y 2460–3060 | auvent, mur en béton à l'est, grillage à l'ouest |
| Cour | x 2300–3500, y 3060–3900 | grillage sur trois côtés, mur d'arrivée dans l'axe, pins, ciel |

Acteurs tagués `LK_Sortie` (décor) et `LK_Sortie_Sig` (plaques, lumières), dossier `Sortie_B4`.

**Acteurs existants modifiés**
- `MurN` raccourci à x 0–2811 ; le reste est refait par `Sortie_Bloc_MurN_Est` et `Sortie_Bloc_Linteau`.
- `K_N7_WallAstra_Straight` masqué et remplacé par sa partie est.
- `Deco_B4_Panneau_Danger` et `Deco_B4_Panneau_Acces` écartés de 20 cm du cadre.
- `Deco_Chariot_B4` et `Batterie_B4` déplacés ensemble de 185 cm vers l'est, contre le mur.

## Balisage
Plaques en tôle peinte usée (`Exterior/Signs`, textures générées par `tools/assets/plaque_tex.py`).

| Plaque | Place | Lue depuis |
|---|---|---|
| B2 · COULOIR | au-dessus de la porte B1–B2 | B1 |
| SAS B4 → | mur est de B3 (3532, 600) | l'entrée de B3, avant le virage |
| SAS B4 · SORTIE | suspendue au cadre du sas B3–B4 | B3 |
| COUR DE SERVICE ↑ | au-dessus du seuil nord | B4 |
| COUR DE SERVICE | mur d'arrivée | le passage |
| SALLE SERVEURS · B6 | suspendue à la porte B5–B6 | B5 |
| SAS B4 ↑, SAS B4 | portique du passage, façade | la cour, en se retournant |

`BP_ExitPanel` est habillé d'un pupitre en tôle éclairé (bouton rouge, levier jaune) posé par `exit_step3.py`. Son écran noir est retiré par `tools/author/aff_step1.py`.

Les leviers, les batteries, les radios, les panneaux G1/G2, le compteur de B4 et les deux commandes de B1 portent la même tôle, avec leur texte dynamique (`plq_bp.py`).

Les flèches sont faites de barres, pas de caractères.

## Collisions
- Auvent sans collision ; ses quatre pieds ont chacun un bloc invisible. 242 cm libres entre les pieds, 240 cm sous le point bas du toit.
- Volumes invisibles `Sortie_Limite_*` le long des grillages.

## Juice
- Visuel : lumière chaude sous l'auvent et sur le mur d'arrivée, lumière froide dans la cour, voyant vert à l'interphone, reflets sur l'asphalte.
- Sonore : **non fait**. À prévoir : `SW_Amb_Joth_Depths` dans la cour.

## Ordre de montage (éditeur fermé, sauvegarde avant chaque script)
1. `tools/tests/exit_step1.py` : import de l'auvent sous `Environment/Exterior/Shelter`.
2. `tools/tests/exit_step2.py` avec `EXIT_SAVE=1` : ouverture, sols, murs, auvent, collisions.
3. `tools/author/plaque_mat.py` et `aff_step3.py` (matériaux des plaques), puis `tools/tests/exit_step3.py` avec `EXIT_SAVE=1` : plaques et lumières.
4. `tools/tests/exit_step4.py` avec `EXIT_SAVE=1` : coin d'hôpital, zone et civils de l'épilogue.
5. `tools/author/exit_step27.py` : crédit de l'auvent dans `WBP_MainMenu` et `WBP_End`.

Rejouer l'étape 2 ne retire pas les acteurs de l'étape 3.

## Comment tester
- `exit_walk_test.py`, `S=explo` et `S=night1` : sas fermé bloquant, marche B3 → cour → B3, hauteur constante, limites de la cour ; en Nuit 1, reverrouillage bloquant.
- `view_shot.ps1 -Script exit_shot.py` : cinq captures à 920 × 518, en PIE, caméra du joueur, sans HUD.
