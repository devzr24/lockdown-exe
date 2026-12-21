# 16 · Exploration des six zones, ressources et escorte (mode B, variante « Exploration »)

> **En réserve.** La [spec 18](18_exploration_version_demain.md) fait foi pour la livraison du 22 décembre. Ce document décrit une version plus large, non retenue pour demain.

Version du 21 décembre 2026. Proposition à tester : elle ne remplace ni la spec 09 ni le mode A. Elle répond à l'audit P0 ([audit_refonte_parcours_3d.md](../audit_refonte_parcours_3d.md)) : les décisions se prennent en B1, donc B3, B5 et B6 ne servent à rien. Ici, **chaque zone contient quelque chose dont le joueur a besoin**.

Données : [DT_Balance (ligne `Night1_Explo`)](../../data/DT_Balance.csv) · [DT_Items](../../data/DT_Items.csv) · [DT_Loot](../../data/DT_Loot.csv) · [DT_AssetSlots](../../data/DT_AssetSlots.csv).

## 1. La logique du jeu en une page

**But.** Cinq personnes sont piégées. Fouiller l'aile, les retrouver, les mener à B4 avant l'aube, sans épuiser la réserve d'énergie ni se faire contaminer.

**Trois ressources.**

| Ressource | Rôle | Se gagne | Se perd |
|---|---|---|---|
| Énergie du poste (0 à `MaxEnergy`) | Verrous de portes, ordres radio, caméras, relais | Batteries et cellules trouvées dans les zones | Actions du joueur |
| Exposition du joueur (0 à `ExposureMax`) | Danger de traverser une zone infectée | Temps passé en zone saine (récupération) ou trousse | Temps en zone infectée niveau 2 ou 3 |
| Moral des groupes (0 à 100, existant) | Un groupe sous 30 refuse de suivre | Trousse médicale remise au groupe, présence du joueur | Menace, porte bloquée (existant) |

**Boucle.**

1. **Explorer (0 à `ExitOpenSeconds`).** Le joueur part de B1 avec `StartEnergy` réduit (70). Il visite les zones, fouille les casiers, ramasse batteries, badge et disques. Une zone non visitée est « ? » sur le plan : seul son nom est connu, pas son infection. Les caméras (existantes) révèlent une zone à distance, contre de l'énergie.
2. **Contenir.** Il verrouille des portes pour ralentir l'infection. Un verrou se pose où se trouve le levier, donc il faut y aller.
3. **Retrouver.** G1 est en B3, G2 en B5. Viser un groupe et presser E : « Venez avec moi ». Le groupe suit le joueur à `EscortSpeed`. Deux moyens d'amener un groupe à B4 :
   - **Escorte** (sûre, lente) : le joueur marche avec eux, rouvre les portes devant, fait attendre ou repart. Le groupe subit l'infection de la zone où il se trouve (règles existantes).
   - **Ordre radio** (rapide, risquée) : conservée telle quelle (`RequestMove`, tirage de moral, `RadioEnergyCost`). Exige que B4 soit ouverte et le trajet libre.
4. **Évacuer.** Un groupe qui entre dans le volume B4 passe à `Evacuated`. Un compteur « n sur 5 à la sortie » est visible sur la plaque de B4.
5. **Aube et choix.** Inchangés (spec 09 §6) : le seuil `RequiredSignals` ouvre le choix serveur/B6, décidé dans la salle B6. Les signaux viennent maintenant des **disques d'archive** trouvés (gratuits) ou des relais radio (12 u).

**Pourquoi chaque zone compte.**

| Zone | Ce qu'on y trouve | Raison d'y aller |
|---|---|---|
| B1 · Accueil | Poste, talkies, décontamination, 1 batterie | Base. Point de retour et de réapprovisionnement radio. |
| B2 · Couloir (foyer) | **Badge B6**, 1 disque, 2 batteries | Zone la plus infectée : récompense la plus forte, risque réel. |
| B3 · Escalier | **G1**, trousse médicale, 1 batterie | Premier groupe, premier levier. |
| B4 · Sortie | Plaque de comptage, 1 cellule | Objectif. La cellule récompense l'arrivée. |
| B5 · Archives | **G2**, 1 disque, 2 batteries | Deuxième groupe, danger de conduit B1–B5. |
| B6 · Serveurs | 1 disque, 1 cellule, **choix final** | Fermée par le badge. Décision de fin. |

## 2. Données

### Énumérations et structures

| Nom | Type | Valeurs ou champs |
|---|---|---|
| E_ItemType | Enum | Energy, Medkit, Badge, Intel |
| E_GroupStatus | Enum (existant) | Alive, Moving, Dead, Evacuated **+ Following** (ajout) |
| S_Item (DT_Items) | Struct | ItemId, DisplayName, Type, Amount, Mesh, Sound, Pickup text |
| S_LootSlot (DT_Loot) | Struct | SlotId, ZoneId, ItemId, Chance, Guaranteed |
| S_Zone (existant) | Struct | + `Explored` (Bool, faux), + `Searched` (Int, 0) |

### Variables

| Propriétaire | Variable | Type | Défaut |
|---|---|---|---|
| GS_Lockdown | MaxEnergy | Int | lue dans DT_Balance |
| GS_Lockdown | Exposure | Real | 0 |
| GS_Lockdown | HasBadge | Boolean | false |
| GS_Lockdown | MedkitCount | Int | 0 |
| GS_Lockdown | IntelCount | Int | 0 (ajoute à `RelayCount`, voir §3) |
| GS_Lockdown | PlayerZone | Name | B1 |
| GS_Lockdown | ExploredZones | Set of Name | {B1} |
| GS_Lockdown | LootTaken | Set of Name | vide (SlotId déjà pris) |
| GS_Lockdown | FollowingGroups | Set of Name | vide |
| GS_Lockdown | ArrivedCount | Int | 0 |
| GM_Lockdown | ExploMode | Boolean | lue dans DT_Balance |
| GM_Lockdown | LootSeed | Int | aléatoire à `BeginShift`, écrit dans le journal |
| BP_Pickup | SlotId, ItemId | Name | None, par instance |
| BP_Searchable | SlotId | Name | None, par instance |
| BP_Survivor | FollowTarget | Actor | None |

Valeurs d'équilibrage dans `DT_Balance` (ligne `Night1_Explo`) : `ExploMode`, `MaxEnergy`, `SearchSeconds`, `ExposureMax`, `ExposureLvl2PerSec`, `ExposureLvl3PerSec`, `ExposureRecoverPerSec`, `FaintEnergyPenalty`, `MedkitExposureRelief`, `MedkitMoraleGain`, `PanicMorale`, `EscortSpeed`, `EscortJoinRange`. Aucune valeur en dur.

## 3. Fonctions du GameMode (GM_Lockdown)

Toutes les règles sont ici. Le pawn et les acteurs appellent le GM et lisent le GS.

- `OnPlayerEnteredZone(ZoneId)` *(existe en projet, à vérifier sur les six volumes)* : écrit `PlayerZone`. Si la zone n'est pas dans `ExploredZones`, l'ajoute, joue la révélation (§6), diffuse `OnStateChanged`. Si le badge est requis et absent, ne bloque pas : c'est la porte qui bloque.
- `RequestPickup(SlotId)` : refuse si `SlotId` ∈ `LootTaken` ou hors partie. Lit `ItemId` dans `DT_Loot`, puis `DT_Items`. Selon `Type` :
  - Energy : `Energy = min(Energy + Amount, MaxEnergy)`. Si l'énergie était déjà pleine, l'objet reste au sol et le retour dit « Réserve pleine ».
  - Medkit : `MedkitCount + 1`.
  - Badge : `HasBadge = true`.
  - Intel : `IntelCount + 1` puis `Signals + 1` (même variable que `RelayCount`, sans coût).
  Ajoute `SlotId` à `LootTaken`, retourne le résultat (Pris, Plein, Refusé) pour le retour sonore.
- `RequestSearch(SlotId)` : pour un `BP_Searchable`. Le pawn tient E `SearchSeconds`. À la fin, le GM révèle le contenu fixé à `BeginShift` par `BuildLoot` (déterministe avec `LootSeed`, pas de tirage au moment de la fouille). Il retourne l'objet ou « Vide ».
- `BuildLoot` : à `BeginShift`, pour chaque ligne de `DT_Loot` : si `Guaranteed` ou `RandomFloatInRange(0,1) < Chance` (flux de `LootSeed`), le slot est actif. Garantit au moins `LootEnergyFloor` unités d'énergie sur la carte (voir DT_Balance) : sinon active des slots de secours.
- `UseMedkit(Target)` : si `MedkitCount > 0`. `Target` = joueur (`Exposure − MedkitExposureRelief`) ou groupe adjacent (`Morale + MedkitMoraleGain`, plafonné à 100). Décrémente le compteur.
- `RequestEscort(GroupId)` : refusée si le groupe est Dead ou Evacuated, si le joueur est à plus de `EscortJoinRange` ou si `Morale < PanicMorale` (retour « Paniqué · trousse ou radio »). Sinon statut `Following`, ajoute à `FollowingGroups`.
- `StopEscort(GroupId)` : touche dédiée (X) ou ordre radio accepté. Statut `Alive`, le groupe reste sur place.
- `OnGroupEnteredZone(GroupId, ZoneId)` : appelée par le survivant (suit le joueur) ou le trajet radio. Écrit `ZoneId` dans `S_Group`. Si `ZoneId` = B4 et B4 ouverte : transition commune vers `Evacuated`, `ArrivedCount += Size`, retire de `FollowingGroups`. Une seule fois par groupe.
- `TickExposure` (minuteur de 1 s, pas d'Event Tick) : lit l'infection de `PlayerZone`. Niveau 2 : `+ExposureLvl2PerSec`. Niveau 3 : `+ExposureLvl3PerSec`. Niveau 0 ou 1 : `−ExposureRecoverPerSec`, minimum 0. Si `Exposure ≥ ExposureMax` : appelle `PlayerFaint`.
- `PlayerFaint` : `Energy − FaintEnergyPenalty` (minimum 0), joueur replacé en B1, `Exposure` = 50 % de `ExposureMax`, badge conservé. Les groupes suivant le joueur repassent `Alive` sur place. Diffuse `OnPlayerFainted`.
- `RequestDoorToggle` (existante) : ajout d'un contrôle pour la porte B5–B6 : refusée avec le motif « Badge requis » tant que `HasBadge` est faux.
- `RelaySignal`, `Dawn`, `RequestFinalChoice`, `Finish` : inchangées. `Finish` ajoute `ArrivedCount`, `IntelCount`, zones explorées (sur 6) au bilan.

`ExploMode` faux : tout ce qui précède est désactivé, le jeu reste celui de la spec 09.

## 4. Événements et dispatchers (GS_Lockdown)

| Dispatcher | Émis quand | Écouteurs |
|---|---|---|
| OnStateChanged (existant) | après chaque mutation | HUD, plaques, lumières |
| OnZoneExplored(ZoneId) | première entrée dans une zone | plan du mur, plaque de zone |
| OnItemPicked(ItemType, Amount) | ramassage accepté | HUD (toast), PC (son) |
| OnPlayerFainted | `PlayerFaint` | PC (fondu), HUD |
| OnGroupFollowing(GroupId, Bool) | début ou fin d'escorte | HUD, `BP_Survivor` |

Chaque acteur se lie au `BeginPlay` (Bind Event), rafraîchit une fois, se délie à `EndPlay`. Aucun Event Tick d'interface.

## 5. Acteurs

- **BP_Pickup** : mesh issu de `DT_Items.Mesh` au `BeginPlay` (ligne lue par `ItemId`). Boîte `Hit` (canal de visée), texte `Label` = `DisplayName`. `Interact` → `GM.RequestPickup(SlotId)`. S'il est déjà dans `LootTaken` au `BeginPlay`, il se détruit (rejeu).
- **BP_Searchable** (casier, caisse, armoire) : `Interact` en maintenant E → barre de progression `SearchSeconds` (minuteur du PC, interrompu si le joueur lâche E ou s'éloigne) → `GM.RequestSearch`. Une fois fouillé : texte « Vide ».
- **BP_Survivor** (existant) : `OnGroupFollowing` → si vrai, `AI MoveTo` vers le joueur toutes les 0,5 s par minuteur (pas d'Event Tick), arrêt à 150 cm. Si le groupe est à plus de 1 500 cm du joueur, il s'arrête et le HUD affiche « Groupe distancé ». À l'entrée dans un volume de zone : `GM.OnGroupEnteredZone`. Il ne décide rien.
- **BP_ExitCounter** (plaque de B4) : lit `ArrivedCount`, affiche « n sur 5 à la sortie ».
- **BP_ZoneVolume** (six, existants ou à créer) : `OnComponentBeginOverlap` → pawn → `GM.OnPlayerEnteredZone`. Même volume pour `OnGroupEnteredZone` (acteur de classe `BP_Survivor`).
- **BP_LockedDoorPlate** (B5–B6) : texte « Accès restreint · badge », passe au vert quand `HasBadge`.

## 6. Interface et retours (juice)

Le HUD affiche : énergie `n/MaxEnergy`, barre d'exposition (visible seulement si > 0), badge, trousses, disques, `n sur 5 à la sortie`, un seul objectif. Le plan du mur (lecture seule) montre `?` pour les zones inconnues, la couleur d'infection seulement pour les zones explorées ou sous caméra.

| Événement | Visuel | Son |
|---|---|---|
| Première entrée dans une zone | nom de zone en grand 2 s, plan complété | note d'ambiance courte |
| Ramassage énergie | barre d'énergie qui monte, « +10 » | `SW_Sys_PowerUp` hauteur 1,3 |
| Réserve pleine | « Réserve pleine », objet reste | `SW_UI_Denied` |
| Fouille | barre de progression à l'objet | grincement métal répété |
| Badge, disque, trousse | toast avec l'icône | bip distinct par type |
| Groupe rejoint | silhouettes qui se tournent vers le joueur, « Ils vous suivent » | phrase radio courte |
| Groupe paniqué | texte rouge « Paniqué · trousse ou radio » | `SW_Radio_Static` |
| Exposition > 50 % | bords de l'écran rouges, vignette | respiration, battement |
| Évanouissement | fondu noir 2 s | alarme étouffée |
| Arrivée à B4 | silhouettes visibles sur place, compteur +n | un signal par groupe |
| Porte B5–B6 refusée | plaque clignote | `SW_Lever_Denied` |

`GS.ReduceEffects` coupe vignette et clignotements.

## 7. Intégrer les assets téléchargés

Principe : **aucun acteur ne contient un mesh en dur**. Un asset change en modifiant une ligne de table, pas un Blueprint.

1. **Objets ramassables** : la colonne `Mesh` de `DT_Items` (soft reference). Remplacer un modèle = modifier le chemin.
2. **Décor par zone** : [DT_AssetSlots](../../data/DT_AssetSlots.csv) liste, par zone, les emplacements (`BP_PropSlot` posés dans la carte) avec la catégorie et l'asset proposé, issus de [l'audit §3](../audit_refonte_parcours_3d.md#3-assets-à-mettre-au-service-du-parcours) et de [passation_assets_claude.md](../passation_assets_claude.md). `BP_PropSlot` lit sa ligne au `BeginPlay` et applique le mesh.
3. **Procédure d'import** (par asset, dans l'éditeur) : importer la source dans `/Game/LOCKDOWN/Environment/<Zone>/` ; régler échelle et pivot ; créer la collision simple ; régler le canal de visée (`Hit` seulement pour les ramassables) ; ajouter la ligne de crédit dans [credits_assets.md](../credits_assets.md) **avant** de livrer ; renseigner la ligne de `DT_AssetSlots` ou `DT_Items`.
4. **Contrôle** : un asset non crédité ou de licence incertaine (voir l'alerte sur `90s_stylized_office.glb` dans la passation) reste en primitives.

Je ne peux pas modifier les `.uasset` : l'import, la pose des `BP_PropSlot` et des volumes sont à faire dans l'éditeur, avec les tables ci-dessus.

## 8. Équilibrage de départ (à mesurer)

| Réglage | Mode B actuel | Exploration | Raison |
|---|---|---|---|
| NightLengthSeconds | 120 | 420 | Le trajet B1–B6 prend ~60 s à pied (12 m par zone, ~150 cm/s) ; il faut le temps de fouiller. |
| ExitOpenSeconds | 45 | 90 | Laisser explorer avant la sortie. |
| StartEnergy / MaxEnergy | 100 / 100 | 70 / 100 | L'énergie se gagne. |
| SpreadProbability | 0,08 | 0,04 | Nuit plus longue : la propagation par pas de 2 s ne doit pas tout noyer. À ajuster en simulation passive (lot de 30 nuits). |
| Énergie sur la carte | — | 80 à 110 | 6 batteries × 10 + 2 cellules × 25 au maximum ; `LootEnergyFloor` = 80 est garanti par des slots de secours. Dépenses typiques : 6 verrous (60) + 3 relais (36) + ordres radio (≈ 6). Le plafond à 100 impose de dépenser avant de ramasser. |

## 9. Tests

1. **Parcours.** En PIE, visiter B1 → B6 sans téléportation. Chaque entrée de zone déclenche `OnZoneExplored` une fois et complète le plan.
2. **Ramassage.** Batterie à énergie pleine : refus, l'objet reste. Après une dépense de 10, ramassage : +10, objet disparu. Rejeu : `LootTaken` vidé.
3. **Déterminisme.** Même `LootSeed` : même contenu. Journaliser la graine. `LootEnergyFloor` respecté sur 30 graines.
4. **Fouille.** Lâcher E avant `SearchSeconds` : rien. Fouille complète : objet ou « Vide ». Deuxième fouille : « Vide ».
5. **Badge.** `RequestDoorToggle(B5–B6)` sans badge : refus et motif. Avec badge : accepté, coût normal.
6. **Exposition.** Rester en zone niveau 3 : exposition à +`ExposureLvl3PerSec` par seconde ; à `ExposureMax` : évanouissement, retour en B1, énergie − `FaintEnergyPenalty`, badge conservé, groupes suivants remis en `Alive`.
7. **Escorte.** `RequestEscort` à portée : `Following`. Hors portée : refus. Moral < `PanicMorale` : refus avec motif ; après `UseMedkit` : accepté. Porte fermée devant : le groupe attend. Arrivée à B4 ouverte : `Evacuated`, `ArrivedCount` correct, une seule fois. Décès : `FollowingGroups` nettoyé.
8. **Radio.** `RequestMove` inchangé en `ExploMode` ; groupe en `Following` : l'ordre le remet en `Moving`.
9. **Signaux.** Trois disques sans relais : `RequiredSignals` atteint, choix ouvert à l'aube.
10. **Bilan.** Somme B4 + aile + perdus = 5. Zones explorées affichées sur 6.
11. **Régression.** `ExploMode` faux : spec 09 inchangée ; mode A inchangé ; `story_test` inchangé.
12. **Partie sans aide** (3 personnes, paquet Windows) : mesurer zones visitées, premier ramassage, première perte d'énergie évitable, première escorte ; noter où ils hésitent ([feuille de relevé](../releve_test_debutant.md)).

## 10. Ordre de réalisation

1. Tables : `DT_Balance` (ligne Explo), `DT_Items`, `DT_Loot`, `E_ItemType`, `Following`, variables du GS.
2. `BP_ZoneVolume` + `OnPlayerEnteredZone` + plan avec zones « ? » (valeur seule, sans rien ramasser).
3. `BP_Pickup`, `RequestPickup`, `BuildLoot`, HUD d'énergie. Premier lot à juger : B1 → B3 avec ramassage et un groupe escorté.
4. Escorte : `RequestEscort`, `BP_Survivor` suiveur, comptage à B4.
5. Exposition, évanouissement, trousse.
6. Badge et porte B5–B6, disques, `BP_Searchable`.
7. `DT_AssetSlots` et habillage zone par zone (une zone, puis vérification à 720p, puis la suivante).
