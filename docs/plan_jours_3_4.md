# Plan jours 3 et 4 (échéance : 20 décembre, minuit)

État au 16 décembre : jours 1 et 2 commités sur `dev` (voir `docs/journal.md`). Salle MegaKit, 9 `BP_Door`, 7 leviers, survivants Manny, écrans d'intro et de fin, écran mural simplifié, sons de portes.

## Jour 3 : objets, ambiance, clarté
Ordre : A d'abord (bloquant pour le test à la main), puis B, C, D.
- **A. Corrections en attente** : touche Entrée sur `WBP_Intro` (= partie guidée) ; déplacer ou supprimer le cube « Bureau » qui cache le terminal ; leviers refusés (B3-B4, B3-B6, B5-B6) : le texte « REFUSÉ » est attendu du propriétaire ; lettre doublée perdue au terminal (non reproduite, ne pas corriger à l'aveugle).
- **B. Salle de contrôle** : bureau + CRT + terminal (`crt_monitor.glb`, `display_terminal.glb`, `old_computer.glb`, `90s_stylized_office.glb`, dossier `lockdownAssetsRefonte`), mur d'écran inchangé en logique.
- **C. Objets utilisables** : `BP_Breaker` (disjoncteur, `modular_industrial_electrical_switchboard.glb`) appelle une fonction du GM ; combiné radio (`portable_radio`, `sci-fi_walkie-talkie`) pour guider un groupe. Le pawn et les acteurs ne décident rien.
- **D. Ambiance liée à l'état** : lumière qui vire au rouge selon l'infection et la corruption (événements existants, pas de Tick), sirène courte, grésillement (`static*.wav` à raccourcir ou couper).
- Chaque système : spec courte dans `docs/specs`, retour visuel et sonore, valeurs dans `DT_Balance`.

## Jour 4 : finition
- Tutoriel et consignes claires (intro, étiquettes, aide au mur).
- Recette complète (11 essais de la spec 06 §12) à la main, correctifs.
- Vérifier le mode A (`L_Night1`) inchangé, `story_test` P=0/1, build empaqueté.
- Scène extérieure (bunker `sci-fi_bunker.glb`) seulement si le temps le permet.

## Décisions ouvertes
Trappes B1-B5 / B3-B6 (voir journal jour 1) ; Git LFS (`Content/Characters` ≈ 43 Mo) ; remplacement de Manny par des MetaHumans.
