# 17 · Instructions au joueur et recherche des survivants par indices

> **En réserve.** La [spec 18](18_exploration_version_demain.md) fait foi pour la livraison du 22 décembre. Ce document décrit une version plus large, non retenue pour demain.

Version du 21 décembre 2026. Complète la [spec 16](16_exploration_ressources.md) : le joueur explore les six zones, et le jeu lui dit ce qui vient de se passer et quoi faire ensuite. Données : [DT_Hints](../../data/DT_Hints.csv), colonnes `HintCooldownSeconds`, `IdleHintSeconds`, `ClueRevealRange` ajoutées à [DT_Balance](../../data/DT_Balance.csv). Mode B, variante `ExploMode`. Le mode A n'est pas touché.

## 1. Principe

Deux idées :

1. **Retrouver les survivants sans radio.** Leur position n'est pas affichée : elle se découvre par trois niveaux (Inconnu, Indice, Confirmé). La radio reste un moyen de les envoyer à B4, pas de les trouver.
2. **Un moteur d'instructions.** Chaque événement important produit une phrase courte, à l'écran et dans un journal : ce que tu viens de gagner, ce qu'il manque, où aller. Les phrases sont dans une table, pas dans les Blueprints.

## 2. Trouver les survivants : trois niveaux

| Niveau | Sens | Comment on y arrive | Affichage |
|---|---|---|---|
| Inconnu | On ne sait rien de ce groupe | Départ | « G1 : position inconnue » |
| Indice | On sait vers où chercher | Entrer dans une zone voisine du groupe (`ClueRevealRange` = 1 liaison), ramasser un disque d'archive, écouter un appel radio de `DT_Events` | « G1 : signal faible vers B3 » |
| Confirmé | On est dans la zone du groupe | Entrer dans sa zone | « G1 retrouvé en B3 · 2 personnes » |

Les indices viennent de l'environnement, pas d'un menu :

- **Voyant de zone voisine** : en entrant dans une zone adjacente, la porte vers la zone du groupe clignote et une voix étouffée se fait entendre, sonore et directionnelle.
- **Disque d'archive** : un disque lu donne la zone d'un groupe encore inconnu (un indice par disque, dans l'ordre G1 puis G2).
- **Appel radio** (existant) : le texte d'un appel peut nommer une zone (ex. « On entend des cris en B5 »).
- **Marquage au sol** : une fois un groupe confirmé, les chevrons de `BP_GuideMarker` (spec 10) montrent le chemin vers B4.

Une fois le groupe confirmé, il peut être escorté (spec 16) ou envoyé par radio. L'escorte est la façon d'amener le groupe sans dépendre du moral ; la radio est plus rapide et plus risquée.

## 3. Moteur d'instructions

### Variables

| Propriétaire | Variable | Type | Défaut |
|---|---|---|---|
| GS_Lockdown | CurrentHint | Struct (HintId, Text, Priority, Seconds) | vide |
| GS_Lockdown | Journal | Array of String | vide (les 30 dernières phrases) |
| GS_Lockdown | GroupKnowledge | Map Name → Int (0 inconnu, 1 indice, 2 confirmé) | G1=0, G2=0 |
| GS_Lockdown | LastClue | String | « aucun » |
| GM_Lockdown | HintOnceDone | Set of Name | vide |
| GM_Lockdown | HintCooldownActive | Boolean | false |
| GM_Lockdown | CurrentStep | E_ObjectiveStep | Explore |

`E_ObjectiveStep` : Explore, FindGroup, Escort, Evacuate, Dawn.

### Fonctions (GameMode)

- `PostHintEvent(Trigger, Context)` : point d'entrée unique. Appelée depuis les fonctions existantes de la spec 16 (`RequestPickup`, `OnPlayerEnteredZone`, `RequestEscort`, `OnGroupEnteredZone`, `PlayerFaint`, `RequestDoorToggle`, `OpenExit`, `Dawn`, `TickExposure`) et au `BeginShift`.
- `SelectHint(Trigger, Context)` : lit `DT_Hints`, garde les lignes du même `Trigger` dont la `Condition` est vraie, ignore celles de `HintOnceDone` si `Once`, prend la `Priority` la plus haute. Retourne la ligne ou rien.
- `FormatHint(Row, Context)` : remplace les jetons : `{amount}`, `{energy}`, `{max}`, `{signals}`, `{required}`, `{zone}`, `{group}`, `{size}`, `{arrived}`, `{penalty}`, `{door}`, `{path}`, `{nearestLootZone}`, `{unexploredZone}`, `{lastClue}`. Un jeton sans valeur fait abandonner la phrase (jamais d'accolade affichée).
- `ShowHint(Row)` : refusée si `HintCooldownActive` et si la `Priority` est inférieure à celle de `CurrentHint`. Sinon écrit `CurrentHint`, ajoute au `Journal`, ajoute l'id à `HintOnceDone` si `Once`, diffuse `OnHintChanged`, lance un minuteur de `Seconds` (effacement) et un minuteur de `HintCooldownSeconds`.
- `UpdateStep` : recalcule `CurrentStep` à chaque changement d'état : Explore (au moins un groupe inconnu), FindGroup (groupe à l'état Indice), Escort (groupe `Following`), Evacuate (B4 ouverte, groupes vivants hors de B4), Dawn. Écrit l'objectif affiché (ligne fixe en haut).
- `TickIdle` : minuteur de `IdleHintSeconds`, redémarré à chaque `ShowHint` ou action du joueur. S'il expire, `PostHintEvent(OnIdle, Step=CurrentStep)` : rappelle l'objectif courant.
- `RevealGroup(GroupId, Level, Clue)` : monte `GroupKnowledge` (jamais d'une valeur supérieure à une valeur inférieure), met à jour `LastClue`, appelle `PostHintEvent(OnGroupHint ou OnGroupFound)`.
- `NearestLootZone` : parmi les zones où `LootTaken` ne couvre pas tous les slots actifs, la plus proche du joueur dans le graphe. Si aucune, la phrase est abandonnée.

Aucun Event Tick. Tout passe par `PostHintEvent` et deux minuteurs.

### Dispatchers

| Dispatcher | Émis quand | Écouteurs |
|---|---|---|
| OnHintChanged | `ShowHint` ou effacement | `WBP_Hud` (bandeau), journal |
| OnObjectiveChanged | `UpdateStep` | `WBP_Hud` (ligne fixe), plaque B4 |
| OnGroupKnowledgeChanged(GroupId) | `RevealGroup` | plan du mur, `WBP_Hud` |

### Priorité des phrases

Grandes priorités : événement qui change la partie (90) > conséquence directe d'une action (85, 80) > ramassage et confirmation (70, 75) > ambiance de zone (60) > rappel (40). Un message de priorité inférieure ne remplace jamais un message plus important encore affiché.

## 4. Interface

| Élément | Contenu | Règle |
|---|---|---|
| Ligne d'objectif (haut, fixe) | « Objectif : retrouver G1 · signal faible vers B3 » | Lue dans `GS` ; ne disparaît jamais |
| Bandeau d'instruction (centre-bas, 4 à 6 s) | `CurrentHint.Text` | Texte ≥ 24 px à 720p ; un seul à la fois |
| Journal (touche J, en pause seulement) | Les 30 dernières phrases | Lecture seule |
| Plan du mur | `?` zone inconnue, point d'interrogation au groupe niveau Indice, silhouette au niveau Confirmé | Lecture seule |
| Jauges | Énergie `n/max`, exposition (si > 0), badge, trousses, disques | Texte net, pas de parasites |

Les instructions du joueur ne deviennent jamais une action : ce sont des textes. Toute action passe par le GameMode.

## 5. Exemples de séquence

1. `BeginShift` → H01 : « Cinq personnes sont piégées dans l'aile. Explore les zones pour les retrouver. »
2. Entrée en B2 → H02 : « B2 · foyer de l'infection. »
3. Ramassage d'une batterie → H10 : « Énergie rechargée : +10. Réserve 80/100. »
4. Énergie sous le seuil → H20 : « Énergie basse. Cherche une batterie en B3. »
5. Entrée en B2 (voisine de B3) → `RevealGroup(G1, Indice)` → H30 : « G1 : signal faible du côté de B3. »
6. Entrée en B3 → `RevealGroup(G1, Confirmé)` → H31 : « G1 retrouvé en B3. 2 personnes. Presse E pour qu'ils te suivent. »
7. Escorte → H32 : « G1 te suit. Mène-les à B4 par B3 → B4. »
8. Arrivée → H36 : « G1 est à B4. 2 sur 5 sont sauvés. »

## 6. Retour visuel et sonore (juice)

| Événement | Visuel | Son |
|---|---|---|
| Instruction affichée | bandeau qui glisse et s'efface | bip bref selon la colonne `Sound` |
| Indice de groupe | porte voisine qui clignote | voix étouffée, directionnelle |
| Groupe confirmé | silhouettes s'allument sur le plan | `SW_Sys_PowerUp` |
| Rappel (inactivité) | objectif fixe qui pulse une fois | `SW_UI_Hover` |
| Perte de contact | texte rouge | `SW_Alarm` 0,5 |

`GS.ReduceEffects` : plus de clignotement ni de glissement, le bandeau apparaît et disparaît net.

## 7. Tests

1. Chaque `Trigger` de `DT_Hints` produit la bonne phrase avec ses jetons remplacés (aucune accolade visible).
2. `Once` : H01 n'apparaît qu'une fois, même après redémarrage de la nuit (le GS est réinitialisé au rejeu).
3. Cooldown : deux ramassages rapprochés ne produisent qu'un bandeau ; un message de priorité plus haute remplace l'ancien.
4. Énergie : ramassage à pleine réserve → H11 avec la zone suivante ; sous le seuil → H20.
5. Indices : passer de B1 à B2 donne l'indice de G1 ; entrer en B3 le confirme ; `GroupKnowledge` ne redescend jamais.
6. Inactivité : 30 s sans action rappellent l'objectif correspondant à `CurrentStep`.
7. Porte B5–B6 sans badge → H21 ; énergie insuffisante → H22.
8. Groupe paniqué, distancé, bloqué, perdu : chaque cas produit H34, H33, H35, H37.
9. Le journal garde 30 phrases et jette les plus anciennes.
10. Lisibilité à 720p : le bandeau ne masque ni le réticule ni les jauges.
11. `ExploMode` faux : aucun appel au moteur, aucun bandeau.
12. Sans aide, trois joueurs : relever s'ils comprennent où aller sans poser de question ; compter les inactivités qui déclenchent un rappel.

## 8. Ordre de réalisation

1. `E_ObjectiveStep`, variables du GS, `DT_Hints`, `FormatHint` testé avec un seul trigger.
2. Bandeau du HUD et ligne d'objectif.
3. Câbler `PostHintEvent` aux fonctions de la spec 16 (une à la fois, en ajoutant son test).
4. `GroupKnowledge`, `RevealGroup`, plan avec `?`.
5. Inactivité, journal, ajustement des priorités.
