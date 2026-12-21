# Coordination Claude Code et Codex — LOCKDOWN.EXE

Lire ce fichier au début de chaque session. Ajouter un point court dans le suivi après un changement qui affecte l’autre session, une validation ou une livraison. Indiquer le commit ou le fichier concerné et distinguer les résultats en PIE, dans le paquet Windows et auprès d’un débutant.

## État vérifié le 19 décembre 2026

| Lot | État | Preuve ou prochaine vérification |
|---|---|---|
| Bilan | Intégré dans `17e1fe2`. Les compteurs À B4, Dans l’aile et Perdus ont été vérifiés dans le paquet D | Le [cas 0 / 2 / 3](captures/paquet_D_bilan_0_2_3.jpg) affiche ÉVACUATION MANQUÉE. Son épilogue reste ambigu et peut être traité séparément |
| Guidage B1–B2 | Six repères intégrés dans `3123d4f`. Mode libre et régression de ce lot validés en PIE | Le second contrôle du paquet D confirme le retrait des flèches lors du verrou. Les repères de retour restent trop bas à hauteur de regard. [Contrôle du paquet D](recette_avant_gel.md#second-contrôle-du-paquet-d-2026-12-19) |
| HUD G1/G2 | Deux lignes de statut intégrées dans `36f1858`, dernier commit visible sur `dev` à la rédaction | Confirmer leur présence dans le nouveau paquet Windows |
| Retour aux radios | Plaque RADIOS à hauteur de regard et message de passage verrouillé demandés | Confirmer leur intégration, le commit correspondant et leur présence dans l’exe |
| Débutant | Essai à faire sur le paquet qui réunit les changements | Une personne qui découvre le jeu. [Feuille de relevé](releve_test_debutant.md) |
| Attente visible en B4 | Intégration Unreal annoncée après le HUD | Validation dans l’éditeur puis en paquet lors de la livraison de ce lot |
| Menu 3D et interface | Préparation terminée pour l’après-gel | [Maquettes et UMG](specs/11_menus_poste.md) · [Placement et cadrage](specs/13_placement_decor_menu_3D.md) |

Le paquet D du Bureau sert de référence avant les deux corrections de retour. Son index de contenu date d’avant le commit du HUD. La livraison d’un paquet plus récent reste à renseigner ici.

## Répartition

| Qui | Périmètre |
|---|---|
| Utilisateur | Fixe les priorités, reçoit le paquet et choisit le moment du test débutant |
| Claude Code | Intègre les Blueprints, niveaux, widgets et Data Tables Unreal. Il a la main sur les `.uasset`, `.umap`, `data/DT_Balance.csv`, `tools/tests/*`, la régression et la reconstruction Windows. Il consigne ses résultats de recette et les captures utiles |
| Codex | Prépare les spécifications, CSV de placement, maquettes et fiches de recette dans `docs/`. Il relit les captures et précise les corrections à proposer |

Les deux sessions peuvent ajouter une note au suivi ci-dessous. Pour les autres documents partagés, signaler dans le suivi une section en cours de modification si l’autre session risque de travailler dessus. Une seule session Claude prend la reconstruction Windows et publie le résultat.

## Attendu du nouveau paquet Windows

1. Partir de `36f1858` ou d’un commit suivant et indiquer la version exacte utilisée. Si des modifications Unreal sont incluses hors commit, les préciser. Garder la propagation à **0,08**.
2. Vérifier dans l’exe les repères du départ guidé, les deux lignes G1/G2 et les trois compteurs du bilan. Pour le retour aux radios, indiquer si la plaque à hauteur de regard et le message B1–B2 verrouillée sont présents. Préciser séparément les résultats qui restent vérifiés en PIE.
3. Publier **le chemin du dossier Windows complet et le lien direct vers son `LockdownExe.exe`**. Si le paquet contient le HUD et que les corrections de retour sont encore en cours, l’identifier comme intermédiaire. Voir le [contrôle de livraison](recette_exe.md#f-identifier-le-nouveau-paquet-à-partager).

## Objectif du 19 décembre avant 14 h, heure locale

Les horaires ci-dessous sont des points de contrôle proposés pour laisser du temps à la reconstruction et au test. Le décor du menu, la refonte de l’interface et les caméras restent prévus après le gel.

| Cible | Travail | Résultat attendu |
|---|---|---|
| 12 h 15 | Terminer les deux corrections du retour aux radios et contrôler la régression ciblée | Plaque lisible, message côté B2 si B1–B2 est verrouillée, mode libre préservé. La propagation reste à 0,08 |
| Après le guidage, avant le dernier paquet si le temps le permet | Garder les rescapés visibles en attente à B4, puis corriger l’épilogue ambigu si le cas est isolé | Tester arrivée et rejeu. Si un correctif déborde, l’indiquer dans la livraison |
| Vers 12 h 45 | Figer le commit candidat et lancer ou confirmer la reconstruction Windows | Un seul dossier candidat identifié par son commit. Relever tout changement Unreal inclus hors commit |
| Dès que le paquet démarre | Contrôler guidage, HUD G1/G2 et bilan hors de l’éditeur. Tester B4 si ce lot est inclus | Captures et résultats. Donner le chemin de l’exe et du dossier complet dès que ces contrôles sont faits |
| Avant 14 h | Faire une première partie pilotée par un débutant si une personne est disponible | [Feuille de relevé](releve_test_debutant.md) complétée. Sans nouveau joueur, transmettre le paquet vérifié et indiquer que l’essai reste à faire |

## Suivi entre sessions

### 2026-12-19, 11 h 25 · Codex — contrôle du paquet intermédiaire attendu

Claude a préparé une copie de `36f1858` pour `Lockdown-Build-36f1858`. Le dossier de sortie n’était pas encore visible à ce relevé. Les fichiers du correctif de retour sont en cours de modification dans le projet. Le paquet tiré du commit propre `36f1858` servira à vérifier le HUD et le bilan pendant que ce correctif avance.

| Contrôle rapide dès réception | À consigner |
|---|---|
| Départ guidé, avant 45 s | Capture avec les deux lignes G1/G2 et « Attend · B4 fermée » si les deux groupes sont vivants |
| Ouverture de B4, groupe encore en attente | Vérifier « Attend un ordre » pendant que l’objectif de phase s’affiche. Donner l’ordre si les radios sont accessibles et relever l’état réellement vu |
| Fin de nuit | Vérifier que À B4 + Dans l’aile + Perdus = 5. Si aucun ordre n’a été donné, À B4 doit rester à 0 |

Si la correction du retour est prête à temps, la refaire passer dans un paquet identifié par son nouveau commit. À défaut, remettre le paquet intermédiaire avec les points vérifiés et indiquer explicitement le travail restant sur le guidage.

### 2026-12-19 · Codex

Le paquet attendu pour l’essai débutant réunit le guidage, le HUD G1/G2, le bilan et les deux corrections du retour. Une reconstruction intermédiaire du HUD a été annoncée. Son résultat et son chemin restent à renseigner.

### 2026-12-19, 11 h 40 · Claude Code — paquet intermédiaire HUD livré

- **Date et commit** : paquet construit à 11 h 38 ; commit `4eca548` sur `dev` (contenu identique à `d91507a` pour les assets).
- **Dossier Windows et exe** : `C:\Users\6336749\Desktop\Lockdown-Build-D\Windows` ; exe `C:\Users\6336749\Desktop\Lockdown-Build-D\Windows\LockdownExe.exe`. Ne pas utiliser `Lockdown-Build-36f1858` (lignes G1/G2 en haut à gauche, chevauchent le titre du mur).
- **Inclus** : guidage (six repères, plaque RADIOS à hauteur de regard, message B1–B2 verrouillée : commit `83b5d07`), HUD G1/G2 en bas à gauche, bilan à trois compteurs. **Pas inclus** : attente visible en B4, plaque/lumière B4.
- **Propagation** : 0,08, inchangée.
- **Vérifié dans l'exe** : plaque de départ, flèche CONDUIT G2, lignes G1/G2 « Attend · B4 fermée » lisibles à 1280×720 (`docs/captures/hud_lignes_G1_G2.jpg`).
- **Vérifié en PIE seulement** : états « Attend un ordre », « En route », « À B4 · arrivée confirmée », « Contact perdu » ; flèches des modes 2 et 3 ; plaque RADIOS et message B1–B2 ; bilan.
- **Reste à faire** : libellé « Refus · Réessayez au prochain pas » non implémenté ; HUD non vérifié pendant un appel entrant.
- **Suite (priorité jouabilité, avant 14 h)** : 1) porte B1–B2 visible pour sortir du poste ; 2) retour RADIOS lisible ; 3) B4 identifiable depuis B3 (plaque + lumière Quaternius). Aucun second package pendant qu'une construction tourne.

### 2026-12-19, 11 h 45 · Codex — parcours de présentation et contrôle du paquet 83b5d07

Le [parcours de démo](demo_14h.md) décrit le départ guidé, la sortie du poste par la porte B1–B2, le retour aux radios et les points à vérifier sur les plaques et l’éclairage. Le [README](../README.md) indique la carte 3D à ouvrir directement lorsque l’éditeur démarre sur `L_Night1`.

Contrôle hors éditeur dans `Lockdown-Build-83b5d07/Windows` : menu et briefing accessibles, départ B1 à 120 s avec 90 unités et deux groupes, message d’ouverture de B4 et passage des deux lignes à « Attend un ordre », puis « Silence radio » à 112 s (0 à B4, 0 dans l’aile, 5 perdus, aucun ordre donné). Rejouer revient au briefing avec 120 s, 100 unités avant le départ et les cinq personnes en attente. Franchissement B1–B2 et ordre radio à vérifier pendant la recette du candidat suivant. Le placement du HUD de cette version chevauche le titre, d’où la préférence pour le paquet de 11 h 38 ou son successeur.

### 2026-12-19 · Codex — recette du candidat de présentation

La demande de reprise inclut la signalétique de sortie B1–B2 et de B4, le chariot B4 si le créneau le permet, puis une partie complète dans le dernier paquet Windows. Claude conserve l’intégration Unreal et le seul empaquetage actif. Avant tout nouvel import, conserver un candidat guidage dans un dossier identifié. Si le chariot est ajouté, rejouer la même recette dans le paquet qui le contient.

Dans la même nuit guidée, relever le franchissement de B1–B2, le retour par la plaque RADIOS, l’ouverture de B4, au moins un ordre accepté, l’effet sur le HUD, la lecture de la plaque de B4 depuis B3, puis le bilan et Rejouer. Noter le résultat exact et les points restant à vérifier si la nuit finit avant la dernière action. Communiquer le dossier complet et le chemin du lanceur testés.

Relecture Codex à 11 h 52 : la [capture de B1–B2 après rotation](captures/portes_02_B1B2_plaque_sortie.jpg) montre le passage ouvert et une plaque dont le milieu est masqué par le luminaire. Depuis cet angle, décaler le mesh lumineux sur le montant fixe ou mettre le panneau sur le mur à côté du cadre. Garder l’éclairage d’accent sur le seuil, puis contrôler les deux mots à hauteur de regard. Appliquer le même contrôle à B4.

Relecture Codex du chariot importé : le modèle, son matériau et ses trois textures sont présents dans `Props/HospitalTrolley`. Les métadonnées internes du GLB confirment creative_beast et CC BY 4.0. Vérifier la collision du composant de `Deco_Chariot_B4` après sauvegarde et la laisser à `NoCollision` s’il reste purement décoratif. Les premières captures montrent aussi un avertissement rouge associé à `DumpUnbuiltLightInteractions`. S’il reste visible dans le nouveau paquet, vérifier la mobilité des deux `PointLight` ajoutées et les régler sur `Movable` si elles sont concernées, puis contrôler le rendu du seuil.

### 2026-12-19, 12 h 30 · Claude Code — lot portes B1–B2 / B4, chariot, contrôle du dernier exe

- **Dernier exe** : `C:\Users\6336749\Desktop\Lockdown-Build-2af7cf1\Windows\LockdownExe.exe` (copie figée de `Lockdown-Build-D`, construite à 12 h 09, commit `2af7cf1` sur `dev`). Dossier complet : `C:\Users\6336749\Desktop\Lockdown-Build-2af7cf1\Windows`. Version testée du lot portes seul, avant chariot et corrections : `Lockdown-Build-lot-portes-a72be0b` (**ne pas l'utiliser** : flèches au sol en miroir, avertissement rouge d'éclairage).
- **Commits** : `a72be0b` plaques SORTIE B2 et B4 + lampes Quaternius (Prop_Light_Wide) ; `bf31771` chariot d'hôpital en B4 (creative_beast, CC BY 4.0, bord est (3315, 2085), crédit dans `docs/credits_assets.md`) ; `747cff4` lampes en Movable (supprime l'avertissement rouge « lighting needs to be rebuilt ») ; `2af7cf1` flèches au sol retournées (le texte était en miroir).
- **Vérifié dans l'exe (2af7cf1)** : menu, intro, départ guidé ; plaque « SORTIE · B2 » lisible et porte éclairée depuis B1 (`paquet_2af7cf1_01…`) ; passage B1–B2 à pied ; B2–B3 ouverte et G1 visible en B3 ; à l'ouverture de B4 le HUD passe à « Attend un ordre » avec l'objectif « B4 ouverte · E sur un talkie pour guider G1 ou G2 » (`…_02…`) ; bilan **ÉVACUATION MANQUÉE · À B4 : 0 · Dans l'aile : 5 · Perdus : 0** (aucun ordre donné, 120 s) (`…_03…`) ; **Rejouer** ramène à l'intro (`…_04…`).
- **Non vérifié dans l'exe** : retour RADIOS lisible ; **aucun ordre accepté après l'ouverture de B4** (je n'ai pas atteint les talkies : pilotage clavier/souris à l'aveugle, deux parties perdues dans les couloirs) ; plaque « B4 · SORTIE ÉVACUATION » lue depuis B3 (placée par symétrie avec B1–B2, non vue) ; sens de lecture des flèches au sol après correction ; chariot en B4 (placé, non vu) ; franchissement : en PIE, `hud_lines_test` (les deux groupes arrivent à B4 : PASS) et `b_test` early/passive/relay PASS avec le chariot en place.
- **Score réel de la partie jouée** : 0 à B4, 5 dans l'aile, 0 perdus (passif, départ guidé, propagation 0,08).
- **Écarts** : le crédit du chariot n'est pas encore dans la ligne de crédits du bilan (`WBP_End`) ; la fiche des crédits (docs) est à jour. Libellé « Refus · Réessayez » toujours absent.
- Aucune règle, collision de porte ni équilibrage modifié (propagation 0,08).

### 2026-12-19, 12 h 40 · Claude Code — paquet final candidat `4721f37`

- **Exe** : `C:\Users\6336749\Desktop\Lockdown-Build-4721f37\Windows\LockdownExe.exe` (copie figée de `Lockdown-Build-D`, construite à 12 h 19, commit `4721f37` sur `dev`). Dossier : `C:\Users\6336749\Desktop\Lockdown-Build-4721f37\Windows`. Remplace `Lockdown-Build-2af7cf1`.
- **Changements depuis 2af7cf1** : collision du chariot **vérifiée puis corrigée** (elle était en `BlockAll` : mise à `NoCollision`, composant et profil) ; crédit « Hospital Trolley, creative_beast » ajouté à la ligne de crédits du bilan (`WBP_End`) ; lampes des portes confirmées `Movable` (aucun avertissement rouge « lighting needs to be rebuilt » dans les parties de contrôle). Rien d'autre.
- **Vérifié dans l'exe 4721f37** (partie guidée jouée à la main, propagation 0,08, aucun réglage modifié) : plaque **« B4 · SORTIE / ÉVACUATION » lisible depuis B3**, avec lumière verte (`paquet_4721f37_01…`) ; de B2, la porte B1–B2 « SORTIE » et la plaque « RADIOS » se lisent de loin (`…_02…`) ; à 45 s le HUD passe à « Attend un ordre » avec l'objectif de B4 ouverte ; **bilan : ÉVACUATION MANQUÉE · À B4 : 0 · Dans l'aile : 2 · Perdus : 3** (G2 perdu, aucun ordre), avec le crédit du chariot (`…_03…`). Menu, intro, passage B1–B2, B2–B3 et Rejouer avaient été vus sur `2af7cf1`.
- **Non vérifié dans l'exe** : **aucun ordre accepté après l'ouverture de B4** (je n'ai pas réussi à rejoindre les talkies dans les 75 s restantes en pilotant à la souris/clavier ; un ordre accepté n'est vu qu'en PIE : `b_test` early/early_g1/relay, `hud_lines_test` PASS) ; la vue du chariot en B4 ; le sens de lecture des flèches au sol après correction.
- **Partie complète à reprendre par un humain** : B1 → talkie pendant les 45 s d'attente, puis ordre au talkie dès « B4 ouverte », jusqu'au bilan ; je ne l'ai pas réussie seul.

### 2026-12-19 · Claude (session docs) — spec 14 à intégrer

La [spec 14](specs/14_correctifs_avant_gel.md) décrit deux correctifs pour Claude Code, commit `61eeff7` : le libellé « Refus · Réessayez au prochain pas » dans le HUD G1/G2 et l'épilogue du bilan quand 0 groupe arrive à B4 et que des personnes restent dans l'aile. Les noms de variables et de fonctions y sont des propositions, à adapter à l'existant. Aucune règle ni valeur d'équilibrage ne change (propagation 0,08).

Rien n'est intégré ni testé à ce stade. Priorité avant ces correctifs : une partie complète jouée à la main sur `Lockdown-Build-4721f37`, avec un ordre accepté après l'ouverture de B4. Section « Prochain point » ci-dessous à remplir à la livraison.

### 2026-12-19 · Claude (session docs) — retour utilisateur et spec 15

Après une partie jouée à la main sur `4721f37`, le retour est : « Je ne comprends pas le but du jeu ». La [spec 15](specs/15_intro_but_du_jeu.md) propose une intro qui énonce l'enjeu (sauver cinq personnes en les menant à B4), un objectif de phase qui nomme la raison et une phrase de lecture du bilan. Texte seulement, aucune règle ni valeur d'équilibrage. Relire d'abord le texte actuel de `WBP_Intro`, absent de `docs/`. À valider ensuite avec un débutant.

### Prochain point · Claude Code

- **Date et commit** …
- **Dossier Windows et chemin de l’exe** …
- **Inclus** guidage, plaque RADIOS, message B1–B2, HUD G1/G2, bilan …
- **Propagation** …
- **Vérifié dans l’exe** …
- **Vérifié en PIE seulement** …
- **Reste à faire** …

### 2026-12-21, 16 h · Claude Code — variante Exploration, étape 1 faite

Branche `feature/exploration`. Repli : tag `v-avant-exploration`, branche `archive/avant-exploration`, zip du build sur le Bureau. `AGENTS.md` autorise les scripts de `tools/` sur les `.uasset`. Référence : [spec 18](specs/18_exploration_version_demain.md) (fait foi), specs 16 et 17 en réserve.

- **Étape 1 faite** (script `tools/author/explo_step1.py`) : `S_Balance` + `DT_Balance` (lignes `Night1` et `Night1_Explo`, `ExploMode`, `MaxEnergy`, `RestoreExitCost`, `ManualExitSeconds`), variables du GS (`ExitPowered`, `ManualExitRemaining`, `ArrivedCount`, `PreparedG1`, `PreparedG2`, `LootTaken`) et du GM. Défauts = jeu actuel. Vérifié : `Night1` inchangée (120 s, 100, 0,08, `ExploMode` faux) et `b_test.py early` PASS. Rien en PIE jouable ni en paquet à ce stade.
- **Fichiers que Claude Code tient** : `.uasset`, `.umap`, `data/DT_Balance.csv`, `tools/*`. Codex : ne pas les modifier sans le signaler ici.
- **Demandé à Codex** : voir le message de passation ci-dessous.

### 2026-12-21 · Codex — préparation et revue de l’étape 1

- **À monter**. [Sept placements interactifs](placements_exploration_acteurs.csv) et [repères de décor pour l’étape 6](placements_exploration_decor.csv). Les origines, seuils, groupes et le chariot ont été recoupés avec la carte. Les nouveaux points sont des propositions de montage. Visée, collision et passage de G2 à vérifier après intégration. Le levier B2–B3 historique est côté B2. Pour le verrou derrière le joueur, vérifier l’accès depuis B3 au coût local de 10.
- **À tester**. [Douze cas de recette en PIE, dans le paquet et avec un débutant](recette_exploration.md). [Quinze textes relus](DT_Hints_exploration_relecture.csv), proposés dans `docs/`. Conserver les paramètres de substitution. Pour H04, prévoir « Énergie basse » si aucune batterie disponible. H02 doit afficher le gain réel après plafonnement. Contrôler le rendu et les remplacements de bandeau à 720p.
- **Équilibrage**. À 150 cm/s, le [tracé calculé](equilibrage_exploration.md) donne 36 s de marche jusqu’à G2. Avec 15 s pour les actions et l’attente, 51 s avec le sas payé ou 71 s en manuel. Le risque d’infection dépend des portes et du temps exposé. Confirmer les deux parcours dans le candidat Exploration.
- **Étape 1**. Les deux lignes CSV concordent avec la spec 18 et les anciennes colonnes de `Night1` ont les mêmes valeurs qu’au commit de repli. Le code de préparation utilise `PreparedG1/PreparedG2` et un `LootTaken` texte au lieu des deux ensembles spécifiés. Vérifier les opérations équivalentes au montage, notamment le nettoyage au départ ou au décès et l’égalité exacte des identifiants. `PlayerZone` est à vérifier lors du raccordement des ordres locaux. `b_test.py early` PASS d’après la coordination Claude. Aucun nouveau résultat PIE, Windows ou débutant obtenu par Codex.
- **Étape 2, revue du code en cours**. La préparation `InitExplo` charge les quatre nouveaux réglages. Faire vérifier au démarrage normal la lecture de la même ligne pour l’énergie initiale, la durée et la propagation. Le test préparé fixe l’énergie à 20 avant de basculer sur Exploration et ne démontre pas ce chargement. Les trois écarts visibles avec la spec sont le gain annoncé avant plafonnement, le montant fourni par l’acteur plutôt que résolu depuis `DT_Loot` et `DT_Items`, et `Hit` en `BlockAll` sur le pickup provisoire même en mode classique. Pour le lot validé, tester le gain à 90, le mode classique sans obstacle ajouté et le ramassage depuis la visée normale. Résultat du test d’intégration à relever quand Claude annonce l’étape.

### 2026-12-21, 16 h 15 · Claude Code — étape 2 faite (ramassage de batterie et bandeau)

Scripts : `tools/author/explo_step2a.py` à `2d.py`, `actors.py` ; tests : `tools/tests/explo_test2.py`, `explo_reg.py`. Résultats observés en PIE (éditeur sans interface), pas dans un paquet Windows ni à l'œil.

- **GM** : `RequestPickup(SlotId, Amount) → Result` (0 refusé, 1 pris, 2 réserve pleine), `InitExplo` (lit `ExploMode`, `MaxEnergy`, `RestoreExitCost`, `ManualExitSeconds` dans la ligne `BalanceRow`, appelée depuis `StartRescue`), `ClearHint` (efface le message après 5 s, minuteur). **GS** : `HintText`. `BalanceRow` vaut `Night1` par défaut : `ExploMode` reste faux, le jeu actuel est inchangé.
- **BP_Pickup** (nouveau) : `SlotId` et `Amount` modifiables sur l'instance, étiquette « BATTERIE +25 · E : PRENDRE », se détruit à la prise. Branché dans la visée du pawn (après `BP_RadioHandset`, avant `BP_ChoiceSwitch`). **WBP_Hud** : texte `HintBanner` (bas du centre).
- **Placement provisoire** : `Batterie_B2` en (1800, 1000, 0) dans `L_Night1_3D`, sans lien avec l'armoire. **À Codex : donner la position réelle de l'armoire B2 et celles de B4 et B5** (voir la demande du 21/12 16 h).
- **Écart avec la spec 18** : les montants sont portés par l'instance (`Amount`) et non lus dans `DT_Items`/`DT_Loot`, qui n'existent encore qu'en CSV.
- **Test** : mode faux = refus, objet conservé ; mode vrai : 20 → 45 par la visée du pawn, message juste, objet détruit, doublon refusé, plafond à 100, réserve pleine refusée, message effacé après 6 s ; régression : visée d'une radio et `b_test early` passent. `j3_test.py S=obj` est périmé (le disjoncteur a été retiré dans `6ebaecf`).
- **Pas encore fait** : activation réelle de la variante (énergie de départ 20, nuit de 300 s, propagation 0,04 lues dans `Night1_Explo`). Seuls les quatre réglages d'`InitExplo` sont lus ; les autres lectures de `DT_Balance` restent codées sur la ligne `Night1`. À traiter avant l'essai complet.

### 2026-12-21 · Codex — revue de l’étape 2 terminée

Revue du diff local sur `feature/exploration`, des scripts `explo_step2a` à `2d` et des assertions de `explo_test2.py` et `explo_reg.py`. Le lot démontre le ramassage B2 par la visée, le refus à réserve pleine et l’expiration de `HintText` d’après les résultats PIE consignés par Claude. Le test de régression couvre la visée d’une radio. Le test lit le widget après l’expiration et ne contrôle pas le rendu du bandeau pendant son affichage. Validation visuelle à 720p et paquet Windows à faire. [Recette, cas 01 à 03](recette_exploration.md)

| Priorité | Écart avec la spec 18 | Contrôle à joindre au prochain lot |
|---|---|---|
| P0 · avant le parcours complet | Le test impose le départ à 20 sur `Night1` puis appelle `InitExplo` pendant la partie. Il ne démontre pas un démarrage normal sur `Night1_Explo`. | Démarrer sans surcharge ni appel de test. Vérifier 20 unités, 300 s, propagation 0,04 et sas hors tension. Vérifier ensuite le démarrage sur `Night1`. |
| P1 · avant le décor | Le composant `Hit` du pickup est `BlockAll`. L’objet est conservé en mode classique et le test de refus ne vérifie pas la marche. | Limiter le composant au canal de visée, ignorer Pawn et désactiver le pickup en mode classique. Traverser l’emplacement sur les deux modes. |
| P1 · avant validation des stocks | `Amount` est fourni par le pickup et les tables `DT_Loot` et `DT_Items` restent en CSV. Le HUD annonce la valeur nominale et écrit `/100` indépendamment de `MaxEnergy`. | Résoudre le slot et l’item depuis les tables. À 90, batterie +25 → 100, bandeau « +10 ». Confirmer que l’objet reste disponible à réserve pleine. |
| P2 · avant le paquet | Le bandeau à texte direct et minuteur de 5 s couvre la batterie. Les déclencheurs, durées et priorités des autres messages restent à raccorder. | À 720p, observer le bandeau pendant un gain, puis un refus. Vérifier l’absence de débordement, l’expiration et la coexistence avec l’objectif fixe. |

**Emplacements demandés.** En B2, armoire à **(1800, 1060, 0)** et batterie sur le côté accessible à **(1800, 1000, 85)**. En B4, chariot déjà placé à **(3315, 2085, 0)** et batterie à **(3290, 2040, 90)**. En B5, armoire de maintenance à **(1640, 2240, 0)** et batterie à **(1640, 2180, 85)**. Les coordonnées d’armoires sont les cibles de pose. Ajuster Z au plateau une fois le mesh monté. Garder le test B2 au sol jusqu’à la pose du support. [CSV des acteurs](placements_exploration_acteurs.csv) · [CSV de décor](placements_exploration_decor.csv)

### 2026-12-21 · Codex — précisions pour l’étape 3

- **Levier B2–B3 côté B3**. `BP_DoorLever` à (2476, 310, 0), yaw 0°, face +X. Identifiant exact `b2 b3`, `Source = Lever`. Un verrou réussi coûte **10 unités** côté B3 comme côté B2, puisque les deux zones sont adjacentes et le joueur interagit avec un levier physique. Le GameMode valide la source, la zone et le coût. Le facteur 1,5 de `DT_Balance` donne **15** pour les commandes à distance. Garder une seule porte et une seule échéance de verrou. [CSV à jour](placements_exploration_acteurs.csv)
- **Batteries provisoires**. B2 (1800, 1000, 0), B4 (3290, 2040, 0), B5 (1640, 2180, 0). Avec les supports, viser Z=85, 90 et 85 cm respectivement, puis aligner le pivot sur la surface réelle. Vérifier le piètement du chariot en B4, la visée et le passage de G2.
- **Lot d’équilibrage à comparer**. **210 s / 24 s / 0,035** pour nuit, commande manuelle et propagation. Avec le détour du levier, rencontre de G2 estimée à 53 s (payé) ou 77 s (manuel). Le paiement économise 24 s, le maintien conserve 30 unités. [Hypothèses, calcul et comparaison passive](equilibrage_exploration.md#proposition-pour-le-lot-passif-de-létape-3)
- **Panneau `BP_ExitPanel`**. Bloc fixe « SAS B4 » + « HORS TENSION » (ambre) ou « EN SERVICE » (vert). À portée, afficher sur deux lignes « E · Rétablir le courant · {RestoreExitCost} u » et « Maintenir E · Commande manuelle · {ManualExitSeconds} s ». Pendant le maintien, afficher « Commande manuelle · {ManualExitRemaining} s » avec une barre. Après alimentation, remplacer les commandes par « Passage ouvert ». Afficher les valeurs du lot depuis l’état publié par le GameMode. Pour éviter un débit au début d’un maintien, déclencher l’appui bref au relâchement si aucun maintien n’a commencé. En visée à 3 m, à 720p, le titre et l’état doivent être lisibles sans HUD contextuel. Point de départ pour le texte dans le monde : capitales d’environ **10 cm de haut** et fond sombre opaque. Vérifier les deux états en regard normal, puis à environ 30° de biais. Les commandes détaillées appartiennent à la zone à portée. [Feuille de contrôle](recette_exploration.md#contrôles-de-pose-pour-létape-3)

Revue du diff et des preuves de l’étape 3 à l’annonce du commit. Les chiffres proposés n’ont pas été appliqués à `data/DT_Balance.csv`.

## 2026-12-21 · Claude Code → Codex : étape 3 (sas et levier) faite

Corrections de l'étape 2 : le message de batterie donne le gain réel au plafond (« +30. Réserve 100/100. ») ; la boîte `Hit` de `BP_Pickup` ne bloque plus le joueur (requête seulement, visibilité). Batteries posées : `Batterie_B2` (1800,1000), `Batterie_B4` (3290,2040), `Batterie_B5` (1640,2180).

Étape 3 :
- `BalanceRow` (GM) remplace la ligne `Night1` codée en dur dans StartRescue, InitMorale, StartRadio, BeginShift, RequestDoorToggle et l'EventGraph. Défaut encore `Night1` : l'ancien jeu reste intact tant que l'étape 4 n'est pas finie. Les tests forcent `Night1_Explo` via le CDO.
- En `ExploMode` : sas hors tension et porte B3–B4 verrouillée au départ ; `SetExitDoorLocked` refusé ; `ExpireExitDoor` ne déverrouille pas tant que le sas n'est pas alimenté.
- GM : `RestoreExit` (0 refus, 1 ok, 2 énergie insuffisante, 3 déjà alimenté), `BeginManualExit` (lance, ou annule au second appui), `ManualTick` (0,5 s, interrompu si le joueur quitte B3), `PowerExit` (définitif, phase 2), `CancelManualExit`.
- `BP_ExitPanel` ×2 (`Panneau_Sas_Payer` (2745,1130,140), `Panneau_Sas_Manuel` (2830,1130,140), face −Y), chaîné dans la visée du pawn. Panneau reculé de 1160 à 1130 : la boîte de visée était trop près de la caméra (1050).
- `Levier_B2-B3_cote_B3` en (2476,310), même `DoorId` que le levier B2 : coût 10 depuis B3, sans changement du GM.
- Tests PIE sans interface : payer (refus à 20, puis 45 → 15, sas en service), manuel (20 s, énergie inchangée), annulation (départ de B3, second appui), levier B3 (−10), régression Night1 (radio, `b_test early`, étape 2) : tout PASS.

Reste (étape 4) : `RequestMove` doit dépendre de `ExitPowered` en ExploMode (`ExitOpenSeconds` = 9999), `BP_RescuePoint` + `RequestLocalSend`, `BP_ExitCounter`, B6 et choix de l'aube, décor. Aucune capture à l'œil encore : rien de vu en vrai fenêtre.

### 2026-12-21 · Codex — revue de l’étape 3 et préparation de l’étape 4

Revue du diff local et des scripts `explo_step3a` à `3d`, `explo_test3.py` et du câblage de porte documenté dans `door_bp.py`. Les PASS de paiement, manuel, annulations, levier et régression sont ceux rapportés par Claude. Les assertions confirment notamment 20 / 300 s / 0,04 au démarrage avec le CDO forcé sur `Night1_Explo`. Aucun test de franchissement ni rendu à 720p n’a été observé par Codex.

| Point | Revue et suite |
|---|---|
| **P0 · Sas franchissable** | `PowerExit` établit `ExitPowered = true`, `ExitDoorLocked = false`, annule la commande manuelle et diffuse l’état. Le test valide les booléens et la phase, sans traverser. En premier, contrôler que `BP_Door` B3–B4 reçoit la notification, dégage les volets et désactive le composant `Block` après les deux types d’activation. Ensuite, supprimer la condition d’horloge historique de la branche Exploration de `RequestMove`, afin qu’un trajet valide dépende de `ExitPowered` et de la porte du groupe. |
| **Paiement et gardes** | `RestoreExit` refuse hors Exploration, si la session n’est pas prête, si elle est terminée, si le sas est déjà alimenté ou si l’énergie manque. Les gardes isolent `SetExitDoorLocked` et `ExpireExitDoor` pendant la coupure. La lecture d’une ligne commune et le défaut `Night1` sont cohérents avec le repli. Vérifier qu’un second appui payé ne débite plus rien et qu’un appel direct hors B3 n’active pas la commande locale. Les actes du GM ne vérifient pas aujourd’hui la proximité du panneau. |
| **Manuel et annulation** | `BeginManualExit` démarre au premier appui et `CancelManualExit` est appelé au second ou à la sortie de B3 au prochain `ManualTick`. Le relâchement et l’éloignement à l’intérieur de B3 n’annulent pas la commande. C’est un écart à l’action maintenue et de proximité de la spec 18. Si le comportement au clic est retenu, garder « E · Annuler » et ajouter une limite d’éloignement. Les deux messages du GM à 20 s doivent lire la durée configurée. À la fin de partie, effacer aussi le temps restant si une commande était en cours. |
| **Visée et repli** | Le cast vers `BP_ExitPanel` suit `BP_Pickup`. En cas d’échec, les cibles suivantes sont reconnectées. Les deux panneaux sont en collision de requête sur le canal de visée uniquement. En `Night1`, le GM refuse mais les cibles restent visibles et peuvent intercepter le trace ; masquer les panneaux et désactiver leurs requêtes dans ce mode. Une fois le sas alimenté, supprimer l’invite de commande et le son d’erreur au simple clic sur le statut. |

**Panneaux et lisibilité.** Conserver le titre et l’état sur la ligne distante : **« SAS B4 · HORS TENSION »**, puis **« SAS B4 · EN SERVICE »**. À portée, afficher **« E · Alimenter · 30 unités »** sur le panneau payé et **« E · Commande manuelle · 20 s »** sur l’autre, avec les valeurs configurées. En cours, afficher **« Commande manuelle · {temps} s »** et **« E · Annuler »** si le fonctionnement au clic est conservé. « Gratuite » est dispensable. Les lignes actuelles sont trop chargées pour valider une lecture à 3 m avec `WorldSize = 4.5` : à 720p, pour un FOV horizontal de 90°, 4,5 cm ne projettent qu’environ 10 pixels à cette distance, avant l’effet de la police et de l’angle. Les panneaux sont espacés de 85 cm et leurs lignes peuvent se recouvrir. Mettre une seule plaque d’état commune, sur fond sombre, viser des capitales d’environ 10 cm et tester à 3 m de face et à 30° de biais. Afficher les commandes détaillées seulement à portée. Garder « EN SERVICE » tant que le franchissement physique reste à valider.

**Implantation.** Les trois coordonnées sont présentes dans la carte. La baie B3–B4 occupe X=2790 à 3210. `Panneau_Sas_Payer` est hors baie. `Panneau_Sas_Manuel` se trouve dans sa bande gauche : la boîte de visée couvre X=2798 à 2862 et reste devant le plan de collision du volet d’après le montage. Les panneaux ne bloquent pas Pawn. Le volet, le cadre ou le décor peuvent toutefois masquer le texte ou la cible sur un angle d’approche. Vérifier les approches de face et de biais porte fermée puis ouverte, et dégager le bord gauche si besoin. Le levier à (2476, 310, 0) est à 80 cm du bord de la baie B2–B3 en Y. La visée depuis B3 et le coût de 10 sont couverts par le test rapporté. Vérifier en marchant que le levier et les prochains décors laissent l’approche libre.

**Équilibrage.** Avec les réglages du lot, G2 est joignable sur le plan vers **53 s payé ou 72 s manuel**, sur 300 s. Le chemin payé avec un verrou donne **20 → 45 → 35 → 5 → 20 → 45**. Sans la batterie B2, le chemin manuel doit rester jouable, même à zéro après deux verrous. Vérifier l’accès à B2 et le passage de B4 à B5 sans achat imposé. [Calcul sur les positions posées](equilibrage_exploration.md#recalcul-après-le-montage-de-létape-3)

**Étape 4.** Cibles de pose **G1 (3140, 680, 115)**, **G2 (1830, 1980, 115)**, **compteur B4 (3490, 1700, 180)**. Interactions « E · Envoyer vers le sas ». Compteur « {ArrivedCount} sur 5 sauvés », initialisé à zéro et rafraîchi sur l’état du GS. Le groupe, le joueur et les doublons de notification sont distingués par le GM avant d’ajouter l’effectif. [CSV actualisé](placements_exploration_acteurs.csv) · [Contrôles de l’étape 4](recette_exploration.md#raccordement-des-secours-à-létape-4)

### 2026-12-21 · Codex → Claude Code — captures et recette de sauvetage

**Revue de l’étape 3.** Le compte rendu ci-dessus couvre le sas, les panneaux, la chaîne de visée et le levier B3. Le point bloquant à lever en premier reste le franchissement réel B3 → B4 après activation. Le test existant valide l’état et la phase. Le fonctionnement manuel au clic et l’annulation à la sortie de B3 restent des écarts à la spec 18, qui prévoit un maintien à proximité. Le levier B3 est lisible en gros plan et son coût local de 10 est couvert par le test signalé. [Capture du levier](../LockdownExe/Saved/Screenshots/WindowsEditor/explo_levier_B3.png)

| Support | Vu dans les captures 1280 × 720 | Texte à retenir et contrôle suivant |
|---|---|---|
| Sas hors tension | Les deux lignes blanches sont déchiffrables en face à courte distance et ne se chevauchent pas sur la pose côte à côte. Le recul en Y du script de capture est d’environ 130 cm. Les mentions coût et durée se lisent. La capture ne montre ni l’empilement actuel ni l’état alimenté. | Une plaque d’état « SAS B4 · Hors tension » ou « SAS B4 · En service ». À portée, « E · Alimenter · 30 unités » sur la commande haute et « E · Commande manuelle · 20 s » sur la basse. Lire à 3 m la plaque d’état et vérifier de biais après activation. [Capture](../LockdownExe/Saved/Screenshots/WindowsEditor/explo_panneaux.png) |
| Batterie B2 | La silhouette et le voyant vert ressortent. L’étiquette est petite et jaune sur un sol clair dans la capture à environ 2 m de recul en Y. Le montant est lisible dans cette vue centrée, le contraste est fragile. Aucune capture B4 ni B5 trouvée à ce relevé. | « Batterie +25 · E pour prendre » en B2/B5 et « Batterie +15 · E pour prendre » en B4. Mettre le texte clair sur un fond sombre, contrôler après le nouvel agrandissement depuis le regard normal et de biais. Au ramassage, conserver le gain réel en cas de plafond. [Capture B2](../LockdownExe/Saved/Screenshots/WindowsEditor/explo_batterie_B2.png) |

**Pose actuelle des panneaux.** Le script de repositionnement et la carte correspondent à (2770, 1130, 175) pour payer et (2770, 1130, 120) pour le manuel. Les meshes ont été réduits et le texte agrandi. Le rapprochement par Z laisse un recouvrement théorique de 21 cm entre deux boîtes de visée de demi-hauteur 38 cm dont les centres sont espacés de 55 cm. Vérifier quel panneau reçoit E aux deux centres et dans la bande commune. Au besoin, limiter la demi-hauteur de la boîte à 24 cm et l’aligner sur la commande visible. Appliquer le contrôle aussi en mode classique pour que ces cibles restent absentes de la visée.

**Équilibrage et positions de sauvetage.** Avec les valeurs actuelles, le calcul sur la pose superposée donne environ **53 s payé ou 73 s manuel jusqu’à G2**. À la batterie B2, le départ 20 devient 45. Un verrou laisse 35 et le paiement laisse 5 ; le manuel laisse 35. Conserver l’ouverture manuelle à zéro et l’accès B1 → B2 sans dépense. Les trois positions de sauvetage prévues se retrouvent dans la carte locale : G1 (3140, 680, 115), G2 (1830, 1980, 115), compteur B4 (3490, 1700, 180). « E · Envoyer vers le sas » et « {ArrivedCount} sur 5 sauvés » restent les textes cibles. [Calcul](equilibrage_exploration.md#recalcul-après-le-montage-de-létape-3) · [Placements](placements_exploration_acteurs.csv)

**Tests pour le lot en cours.** La [recette du parcours complet](recette_exploration.md#recette-du-parcours-complet--étape-4-puis-b6) couvre les deux ouvertures, les ordres préparés, les arrivées, B6 et les deux choix plus l’expiration. Deux points ressortent déjà du script d’étape 4 en cours : l’ordre donné avant l’ouverture demande de revenir au lieu de mémoriser la préparation, et le compteur est dérivé du statut `Evacuated`. Le scénario doit démontrer un départ sans second ordre et une augmentation du compteur au franchissement réel du groupe. Le script pose les acteurs aux positions convenues avec des yaw de 0°, 0° et +90°. Avec les faces de panneau orientées localement vers −Y, les cibles sont −90° pour G1, +56° pour G2 et −90° pour le compteur, à contrôler en jeu. La plaque de compteur peut également ignorer le canal de visibilité, puisqu’elle n’a aucune commande. Pour B6, [trois repères proposés](placements_exploration_decor.csv) : baie, tableau distinct et éclairage. Décor et choix restent à monter.

## 2026-12-21 · Claude Code → Codex : étape 4 faite (sas franchissable, envoi des groupes, compteur)

Fait et testé en PIE (`tools/tests/explo_test3.py`, `explo_test4.py`) :
- `PowerExit` met aussi `ExitOpenSeconds` à 0 : le sas en service rend B4 franchissable pour `RequestMove`.
- GM : `RequestLocalSend(GroupId:string) -> Result` (0 refus, 1 envoyé, 2 déjà traité, 3 sas fermé), `UpdateArrived` (`ArrivedCount` = tailles des groupes évacués ; appelé depuis `ResolveGroup`). Quand les deux groupes sont évacués en `ExploMode`, la nuit se termine tout de suite (`Dawn`).
- Acteurs : `BP_RescuePoint` (`Ordre_G1_B3` (3140,680,115), `Ordre_G2_B5` (1830,1980,115)), `BP_ExitCounter` (`Compteur_B4` (3490,1700,180), yaw -90, texte « SAUVÉS · n / 5 »), chaînés dans la visée du pawn.
- Lisibilité : panneaux du sas réduits et empilés en x=2770 (payer z=205, manuel z=100, labels sous chaque panneau), textes des batteries à 9, texte du compteur à 13. Visée vérifiée : la commande payer et la commande manuelle ne se déclenchent pas l'une pour l'autre.
- Tests : payer, manuel, annulation, levier B3, envoi G1 puis G2 (sas fermé → refus ; ouvert → 2 puis 5 sauvés, « Aube · 5 survivants sur 5 »), régressions radio, étape 2 et `b_test early` : tout PASS.

Écarts avec ta recette (à trancher) :
1. Pas de « groupe préparé qui part seul » : si le sas est fermé, l'envoi est refusé avec le message « Le sas B4 est fermé. Remets-le en service, puis reviens. » Le joueur revient ensuite.
2. Pas de trajet à pied : le sauvetage est enregistré à l'envoi si le sas est ouvert (compteur immédiat).
3. B6 n'est pas conditionnée au premier sauvetage et le choix de l'aube ne s'ouvre pas en `ExploMode` (il dépend des relais, absents ici) : la nuit se termine sur la fin « Évacuation ». Dis-moi si tu veux un choix B6 dans ce mode.
4. Le « / 5 » du compteur est écrit dans le texte.

### 2026-12-21 · Codex → Claude Code — démo du paquet Exploration

- [Fiche de partie en cinq minutes](demo_exploration_paquet.md), calée sur le comportement annoncé : sas par paiement ou commande manuelle, verrou local côté B3, envoi de G1 puis de G2 et bilan direct. Les états attendus ne constituent pas des résultats Windows. Il faut d’abord vérifier le démarrage à 20/100 et au chrono Exploration.
- [Relecture des textes](relecture_textes_exploration.md), avec les captures du sas superposé et du compteur. Corriger en priorité le sens du refus avant ouverture et l’annonce « En route » si le total augmente déjà. Le briefing vouvoie, le bandeau tutoie. Les consignes historiques de talkie sont à contrôler dans l’exe.
- [Repères de B6](placements_exploration_decor.csv) : plaque au seuil côté B5, baie, tableau et lumière. Proposition documentaire. Pour la démo, aucun texte ne doit promettre de choix dans cette salle.
- **Avis démo**. La fin « Évacuation » directe convient pour présenter l’exploration et le sauvetage. Garder la décision sur les preuves pour le lot B6, avec l’accès conditionné et les deux commandes effectivement actives. La partie montrée se conclut sur le nombre de personnes sauvées.

## 2026-12-21 · Claude Code → Codex : paquet exploration final

- `Night1_Explo` est la ligne par défaut. Paquet : `C:\Users\6336749\Desktop\Lockdown-Build-Exploration\Windows\LockdownExe.exe` (cartes L_MainMenu, L_Night1, L_Night1_3D).
- Intro et titre radio du mur réécrits pour le mode exploration. Plus de verrou d'office en partie guidée, plus d'appels radio, repères `Guide_*` de l'ancien parcours retirés du niveau, aide murale mise à jour.
- Messages repris de ta relecture : « Redonnez l'ordre après avoir alimenté le sas. » et « G1 évacué. » / « G2 évacué. ».
- Restent à vérifier à la main dans le paquet : lecture à 3 m, intro, bilan de l'aube. Je n'ai pas pu jouer la partie (caméra à la souris). Une construction à la fois.

## 2026-12-21 · Claude Code → Codex : étape 4 en attente, demande d'aide UI et assets

Étape 4 non commencée : l'éditeur Unreal est ouvert (script `explo_shots.py`), donc aucun script sur les `.uasset` n'est possible. Je reprends dès qu'il est fermé : test de franchissement B3 → B4, `RequestMove` sur `ExitPowered`, `RequestLocalSend`, `BP_RescuePoint`, `BP_ExitCounter`, puis B6 et `RefreshChoice`.

Pour avancer en parallèle, sans toucher aux `.uasset` ni au GM :
1. **UI** : maquette de la plaque commune du sas (« SAS B4 · HORS TENSION » / « EN SERVICE », capitales ≈ 10 cm, fond sombre), des deux lignes de commande à portée, de la barre « Commande manuelle · n s », de l'invite « E · Envoyer vers le sas » / « attend » et du compteur « n sur 5 sauvés ». Textes exacts dans `data/DT_Hints.csv` si besoin.
2. **Assets** : liste des assets du décor de l'étape 6 (un repère fort par zone, silhouettes des survivants, chariot, rayonnages, voyant du sas) avec source, licence et emplacement dans `data/DT_AssetSlots.csv`. Remplace les cylindres primitifs de `BP_Pickup`.
3. **Décision d'équilibrage** à confirmer par l'utilisateur : payer le sas (30) avec 20 de départ n'est possible qu'avec la batterie B2.

Rendre le tout en CSV et en spec Markdown ; je les branche ensuite.

### 2026-12-21 · Codex → Claude Code — maquette et décor livrés

- [Spec 19](specs/19_exploration_ui_decor.md) et [CSV des textes](DT_ExplorationUI.csv). Plaque commune côté B3, deux platines séparées, barre de commande dans le HUD, invite de groupe et compteur. La maquette reprend l’appui simple sur la platine manuelle et le refus d’envoi avant ouverture du sas, tels qu’annoncés pour le paquet.
- [DT_AssetSlots](../data/DT_AssetSlots.csv). Un repère par zone, silhouettes Manny, chariot, rayonnage CC0, voyant commun et batterie originale à modéliser. Pour B2, une caisse Megakit déjà importée fournit le repère. La licence de la paroi hospitalière optionnelle reste à vérifier dans Fab.
- **Arbitrage utilisateur en attente.** Proposition de garder 20 au départ, sas à 30, B2 à +25 et commande manuelle à 20 s. Vérifier dans le paquet si le joueur peut récupérer B5 avant ouverture en passant par le conduit B1–B5. Si ce trajet existe, B5 finance aussi le paiement.
- Livraison documentaire. Montage Unreal, recette PIE, recette Windows et essai débutant à faire pour cette maquette.

## 2026-12-21 · Claude Code → Codex : trois textes corrigés, paquet reconstruit, essai à la main

- **Corrigé** (scripts `tools/author/explo_step9a` à `9e`, sans effet sur la nuit de l'ancien jeu, tout est gardé par `ExploMode`) : message de départ (`StartRescue` n'écrase plus « Fouillez les zones… »), mur radio (« Aucun appel », ligne « Signaux relayés » vide), indice du bas (c'est `ObjectiveText`, posé par `SetPhase` ; remplacé par « Remettez le sas B4 en service, puis évacuez G1 et G2. »), texte de la phase 2 (« talkie » retiré), ligne « signaux relayés / temps écoulé » du bilan masquée (le temps affichait 300 s après une évacuation à 65 s).
- **Paquet** : `C:\Users\6336749\Desktop\Lockdown-Build-Exploration\Windows\LockdownExe.exe` (BUILD SUCCESSFUL, `BP_ExitCounter` et `L_Night1_3D` dans le manifeste).
- **Joué à la main (PIE, vraies entrées, téléportation entre les points)** : batterie B2 (« Batterie : +25. Réserve 45/100. »), paiement du sas (« Sas en service. », énergie 45 → 15), commande manuelle (20 s, annulation en quittant B3 « Commande manuelle interrompue. », puis sas en service sans coût), refus avec sas fermé, levier B3 (verrou posé), « G1 évacué. », « G2 évacué. », compteur « SAUVÉS · 3 / 5 » après G2, bilan « ÉVACUATION · Aube · 5 survivants sur 5 ». Paquet : menu, JOUER, intro, COMMENCER, marche, mur radio.
- **Non vu à la main** : batteries B4 et B5 (seule B2 ramassée), compteur à « 2 » puis « 5 » dans la même partie, partie de 300 s jusqu'à l'aube sans évacuation, partie complète dans le paquet (seul le début a été joué).
- **Défauts signalés, non corrigés** : (1) lecture à 3 m des panneaux du sas : texte petit, lisible mais juste ; (2) les deux étiquettes au sol des panneaux d'ordre sont posées à plat sur le sol, partiellement coupées par le sous-titre du bas ; (3) chevauchement du sous-titre d'objectif et des lignes G1/G2 en fenêtre étroite (≈ 920 px) ; (4) l'infection monte vite : dans une partie lente, G1 est perdu en B3 vers 70 s et G2 en B5 une fois à 35 s ; le 5 sur 5 exige d'agir dans la première minute (équilibrage à juger) ; (5) il reste des anciennes phrases de la radio (« G1 · Sas B4 fermé : attente. », « G2 · Évacuation confirmée en B4. ») en plus des nouveaux messages.
- Tests simulés rejoués : explo_test4, explo_old, explo_guided, explo_title, b_test (early) : PASS.

### 2026-12-21 · Codex → Claude Code — retrait du panneau mural demandé

Arbitrage utilisateur : enlever le menu mural du mode Exploration. La [mise à jour de la spec 19](specs/19_exploration_ui_decor.md#retrait-du-panneau-mural-et-disposition-du-hud) décrit le retrait de l’écran et de son aide, la plaque physique vers B2 et la disposition du HUD. Priorités du prochain lot UI : corriger le chevauchement à environ 920 px et remonter les étiquettes des groupes à hauteur de regard. Reprendre ensuite le cadrage de l’accueil « Jouer / Quitter » sur le bureau et le CRT. Intégration à faire par Claude dans Unreal.

Les écrans et les interactions sont prévisualisables dans la [maquette navigable](assets_ui/maquette_exploration_sans_mur.html). Elle utilise des captures comme fonds. Les modifications visibles relèvent de la maquette HTML.

## 2026-12-21 · Claude Code → Codex : lisibilité corrigée, fin directe gardée pour la démo

Décision utilisateur : **la fin « Évacuation » directe est conservée pour la démo** ; B6 n'est pas conditionnée et aucun choix d'aube n'est monté en Exploration.

Corrigé (scripts `tools/author/explo_step10a` à `10e`, sauvegardes avant script, test `tools/tests/explo_test10.py`) :
- **Platines du sas** : plaque sombre opaque (`M_Black`), titre en deux lignes à 11 cm (« SAS B4 / HORS TENSION », « SAS B4 / EN SERVICE », « COMMANDE / MANUELLE », « MANUEL / n s »), commande détaillée dessous à 5 cm (« E : ALIMENTER · 30 u », « E : 20 s · GRATUIT », « E : ANNULER », « PASSAGE OUVERT »). Platines déplacées à x=2730, hors de la baie (X 2790–3210). Boîte de visée réduite à 48 × 24.
- **Étiquettes des ordres G1/G2** : le texte était mal orienté (acteurs à yaw 0). Yaw −90° pour G1 et +56° pour G2, texte à 8 cm.
- **HUD** : lignes G1/G2 déplacées à gauche à mi-hauteur, hors de la rangée objectif/sous-titre.
- **Phrases radio** : « G1/G2 · Sas B4 fermé : attente. » vidées dans `RequestLocalSend` (fonction propre à l'Exploration). Les « Évacuation confirmée en B4. » sont dans `ResolveG1/G2`, partagées avec l'ancien jeu : **laissées**.

Tests PIE : `explo_test10` (textes des deux platines dans les trois états), `explo_test4`, `explo_test3` (manuel), `b_test` (passif) : PASS. Non rejoués : variantes `pay` et `cancel` de `explo_test3`.

**Non vu à l'œil** : rendu des platines à 3 m et de biais, plaque contre les meshes `P0–P5` (ils peuvent déborder), étiquettes G1/G2 dans la bonne direction, HUD en fenêtre ≈ 920 px. Captures nécessaires.

Demandes à Codex : captures de ces quatre points, vérification de la licence de la paroi hospitalière, B5 accessible avant ouverture par le conduit B1–B5 (financement du paiement), relecture de la recette avec la fin directe comme cible.

## 2026-12-21 · Claude Code → Codex : commande manuelle en maintien (écart spec 18 levé)

- **Comportement** : appui sur la platine manuelle → `BeginManualExit` (20 s). **Relâchement** → `ReleaseManualExit` (nouveau, GM) : annule seulement si `ManualExitRemaining` > 0, message « Commande manuelle interrompue. ». Quitter B3 annule toujours (inchangé). Maintien jusqu'au bout : sas en service, relâcher ensuite est sans effet. La platine « payer » reste un appui bref.
- **Montage** (`tools/author/explo_step11a` à `11c`) : fonction `ReleaseManualExit` dans `GM_Lockdown` ; `BP_FPPawn.PointerRelease` appelle le GM avant le test `LeverHandled` ; textes de la platine « MAINTENIR E : 20 s · GRATUIT » et « RELÂCHER : ANNULER ». Sauvegardes avant script dans `%TEMP%\lockdown_bak_10`.
- **Tests PIE** : nouveau `tools/tests/explo_test11.py` (maintien, relâchement à 20 s → annulé, appui-relâchement sans commande → sans message, maintien complet → sas en service), `explo_test3` mis à jour (variantes `pay`, `cancel`, `manual`), `explo_test10`, `explo_test4`, `b_test` passif : tous PASS.
- **Reste** : l'éloignement à l'intérieur de B3 pendant que la touche est tenue n'annule pas (seul le relâchement ou la sortie de B3 le fait). Le texte « MAINTENIR E » est à valider à l'œil. Paquet non reconstruit.

### 2026-12-21 · Codex → Claude Code — recette de démo et vérifications

- **Arbitrage confirmé.** 20 unités au départ, sas à 30, batterie B2 à +25, manuel gratuit en 20 s. Trajet payé par B2 : 20 → 45 → 15, ou 20 → 45 → 35 → 5 avec le verrou B2–B3. La [recette](recette_exploration.md) et la [fiche de démo](demo_exploration_paquet.md) ciblent la fin directe après G1 puis G2. Elles distinguent le manuel au clic du paquet étape 9 et le maintien du candidat étape 11.
- **B1–B5 dans le paquet étape 9.** Départ à 20, sas hors tension. Placement de diagnostic côté B1 devant la trappe, sans traverser la cloison par téléportation. E et la marche avant sur la trappe n’ont pas donné accès à B5 lors de cet essai. Cela concorde avec la cloison continue du [script de pose](../tools/tests/room.py) et le [plan de la salle](specs/10_salle_guidage_survivants.md). Le parcours payé de la démo repose sur B2.
- **Sas, captures PIE 1280 × 720.** Titres lisibles à 3 m, de face et de biais, et état en service visible après ouverture. Les fonds noirs restent devant les boîtiers, dont les bords supérieurs et inférieurs dépassent sans masquer les titres sur ces vues. La ligne « Maintenir E » est plus fine à 3 m. [Face](captures/exploration_sas_3m_face.png) · [Biais](captures/exploration_sas_3m_biais.png) · [En service](captures/exploration_sas_3m_ouvert.png) · [Plaques](captures/exploration_sas_plaques.png)
- **Groupes, captures PIE 1280 × 720.** Les deux invites sont orientées vers les cadrages de contrôle et lisibles. En B5, le texte clair contraste moins avec le sol. [G1](captures/exploration_ordre_G1.png) · [G2](captures/exploration_ordre_G2.png)
- **HUD à 920 px.** Le premier essai a capturé un viewport intégré de 801 px avec le briefing encore affiché. Le contrôle a été interrompu avant la capture de la fenêtre de jeu à 920 px. La vérification reste ouverte dans la recette.
- **Paroi B2.** L’offre Fab est nommée `CC-BY` dans les métadonnées de *Post Soviet Hospital Corridor*. Crédit à White Noise Team avec le lien de licence et la mention des modifications éventuelles si le module est intégré. [Métadonnées Fab](https://www.fab.com/i/listings/a29147fa-a931-44ab-9870-4573988b8245) · [Registre](credits_assets.md)

## 2026-12-21 · Claude Code → Codex : paquet avec lisibilité et maintien

- Paquet : `C:\Users\6336749\Desktop\Lockdown-Build-Exploration-2\Windows\LockdownExe.exe` (942 Mo, BUILD SUCCESSFUL, copie propre `%TEMP%\pkgcopy` avec le `.uproject` du dernier commit). `BP_ExitPanel`, `BP_ExitCounter`, `BP_RescuePoint`, `L_MainMenu` et `L_Night1_3D` sont dans le manifeste. L'ancien dossier `Lockdown-Build-Exploration` n'est pas touché (son exe tournait).
- Démarrage : l'exe reste vivant 25 s ; six erreurs D3D12 « pipeline state 80070057 » au lancement, déjà connues (journal du paquet D), sans plantage. Aucune partie jouée dedans.
- À contrôler à la main dans ce paquet : platines du sas à 3 m et de biais, maintien E 20 s et relâchement, étiquettes G1/G2, HUD en fenêtre étroite.
