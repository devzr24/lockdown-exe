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
