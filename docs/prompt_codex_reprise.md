# Prompt de reprise soumis à vérification (texte fourni par le propriétaire le 18/12/2026)

Tu reprends LOCKDOWN.EXE, un jeu de gestion de crise en première personne sous Unreal Engine 5.8, en Blueprints. Le dépôt est dans C:\Users\6336749\Desktop\lockdown-exe, sur la branche dev. Le projet Unreal est LockdownExe\LockdownExe.uproject.

Le but est de livrer une partie complète en mode B, du menu au bilan et à Rejouer. La carte 3D est L_Night1_3D. Le mode A sur L_Night1 reste le mode de repli. Reprends à la première étape dont le résultat n'a pas été vérifié.

## Fichiers à lire

1. AGENTS.md — règles du projet. Respecte la limite sur les modifications des .uasset. Pour les interventions à réaliser dans Unreal Editor, fournis le chemin de l'asset, les variables, l'ordre des nœuds Blueprint, les valeurs et le test.
2. docs\guide_rendu_20_decembre.md — calendrier de production, critères de validation et recette.
3. docs\specs\09_parcours.md — référence pour les phases, l'aube, les quatre fins et les dix tests.
4. docs\audit_jouabilite.md — problèmes déjà identifiés, notamment le disjoncteur qui vide l'énergie en mode B et les motifs de refus tronqués.
5. docs\passation_assets_claude.md et docs\credits_assets.md — sélection par scène, sources, doublons et crédits.
6. data\DT_Balance.csv et docs\journal.md — réglages présents et résultats déjà consignés.
7. C:\Users\6336749\Desktop\lockdown-exe\lockdown_storyboard.html — référence visuelle des sept scènes. Pour les règles de gameplay, suis la spec 09. Le storyboard affiche encore l'ancienne issue à l'expiration du choix final. L'issue retenue est « Serveur sauvé ».

## Trois dossiers d'assets

- C:\Users\6336749\Desktop\lockdownAssetsRefonte
  Sources du levier, du CRT, du talkie, du tableau électrique, du Megakit et des sons Kenney. Plusieurs modèles sont déjà présents dans LockdownExe\Content\LOCKDOWN. Réutilise les assets Unreal existants avant d'envisager un nouvel import.

- C:\Users\6336749\Desktop\lockdownAssets
  Sons de porte, ambiances, textures d'usure, police et pictogrammes. Utilise ce dossier pour compléter un retour sonore ou visuel précis après avoir testé les ressources intégrées.

- C:\Users\6336749\Desktop\lockdownAssetsFinal
  Lis Inventaire.csv. Priorité à 06_Servers\server_rack.glb pour la commande « Préserver les preuves », puis à quelques modules du pack 01_Reception\CouloirFab pour le passage vers B4. La carte Environment_Corridor du pack a été chargée et vérifiée sous UE 5.8. Le chariot, les panneaux et les traces de fuite viennent ensuite. L'extérieur et Niagara sont facultatifs.

Pour ce rendu, les plaques « Bx ↔ By », le plan mural et les deux étiquettes de fin peuvent être réalisés avec du texte et des matériaux Unreal. Envisage un nouvel asset uniquement si un manque est identifié en jeu. Vérifie la provenance et les crédits des ressources livrées, notamment le levier de plaggy indiqué CC BY 4.0 et le bureau 90s_stylized_office dont la provenance reste à documenter.

## Ordre de reprise

0. État des lieux. Lance git status --short --branch, lis les diffs et le journal. Préserve les modifications en cours. WBP_Intro, WBP_Main3D, WBP_End et L_Night1_3D existent déjà sur disque. Vérifie ce qui fonctionne avant de proposer une recréation. Garde les scripts Python et la modification locale du .uproject hors des commits.

1. Fondations. Vérifie S_Balance et la ligne Night1 dans la Data Table Unreal. Le CSV contient déjà 120 s avant l'aube, 30 s de choix, B4 à 45 s et un verrou de 20 s. Vérifie les enums, l'état du GameState et OnPhaseChanged. Réutilise RelayCount. Teste Contenir → Évacuer à 45 s, le disjoncteur en mode B et un motif lisible à énergie insuffisante.

2. Radio et fins. Vérifie que chaque relais accepté coûte 12 unités et ajoute un seul signal. Pendant un appel, les touches 1/2/3 répondent. Hors appel, la commande de transmission permet de guider G1 ou G2. Teste l'aube anticipée, les refus hors phase et le double appui. Avec zéro survivant, la fin est « Silence radio ». Avec des survivants et moins de trois relais, la fin est « Évacuation ». Avec des survivants et au moins trois relais, le choix s'ouvre pendant 30 s. Préserver ou laisser expirer le délai donne « Serveur sauvé ». Utiliser le disjoncteur final donne « B6 sacrifié ». Valide ces règles avec des commandes provisoires avant l'habillage.

3. Salle et présentation. Garde à l'écran l'objectif, le chrono, le réticule, l'invite contextuelle et les sous-titres radio. Le mur d'écrans en lecture seule montre les zones, les groupes, l'énergie et les signaux. Vérifie les sept étiquettes à 4 m, puis les sons, la lumière d'aube, ReduceEffects, la pause Échap et le bilan unique avec Rejouer. Les règles restent dans GM_Lockdown, l'état dans GS_Lockdown et les entrées dans PC_Lockdown. Utilise les dispatchers et les timers pour l'interface. Ajoute les assets de décor après validation du parcours complet.

4. Recette et livraison. Joue les quatre fins, vérifie le mode A et passe les dix tests de la spec 09. Si story_test.py est disponible, lance P=0 et P=1 avec les ordres à ExitOpenSeconds + 2. Sinon, applique et consigne la recette manuelle du guide. Empaquette depuis une copie propre, extrais le paquet dans un autre dossier et joue une partie complète depuis le .exe. Prépare le README, les crédits, le journal, la capture et la vidéo selon le guide.

Après chaque étape, vérifie qu'une partie va du lancement au bilan puis redémarre. Consigne dans docs\journal.md les résultats observés, les tests restant à passer et les éventuels blocages. Commence par l'état des lieux, puis avance sur la première étape incomplète.
