# 10 · Salle 3D, guidage et suivi des cinq survivants

**Plan de réalisation, mode B.** [Placements en centimètres](../placements_salle_3D.csv) · [Menus et maquettes](11_menus_poste.md) · [Diagnostic](../audit_jeu_assets.md). Les lignes « Repère » reprennent les scripts et les positions retrouvées dans la carte. Les propositions demandent un contrôle des pivots, de la lumière, des collisions et du cadrage dans Unreal. Le CSV sert de feuille de montage.

## 1. Lire les lieux avant de changer le décor

Vue du dessus, +X vers la droite, +Y vers le haut. Chaque case mesure 12 × 12 m. Le joueur démarre face au sud. Les traits représentent les passages physiques.

~~~
                  0           1200          2400          3600 X
          2400    ┌─────────────┬─────────────┬─────────────┐
                  │ B6          │ B5          │ B4          │
                  │ Serveurs    │ G2 •••      │ Accueil     │
          1800    │       ◄───────►    ─────────► 3 + 2     │
                  │             │             │      ▲      │
          1200    ├─────────────┼─────────────┼──────┼──────┤
                  │ B1    L15   │ B2          │ B3   │      │
                  │ Radios      │ Foyer       │ G1  ••      │
           600    │      ▼  ◄─────►       ◄─────►           │
                  │ Plan   L12  │         L23 │             │
             0    └─────────────┴─────────────┴─────────────┘
~~~

**Deux réseaux se superposent.** Les portes B1–B2, B2–B3, B3–B4, B4–B5 et B5–B6 forment une chaîne. B1–B5 et B3–B6 sont des trappes jumelées. Dans [room.py](../../tools/tests/room.py), une cloison continue empêche d’y marcher. Dessiner ces conduits en pointillés sur le plan avec « Air contaminé · accès impossible ». Ne jamais les inclure dans le calcul du retour. Montrer un cadenas sur les deux extrémités du même conduit.

## 2. Lot 1 — Le premier trajet, sans toucher à la difficulté

**B1, vue de départ.** Au centre du mur, remplacer la liste des zones par le plan ci-dessus dans WBP_Main3D. Tourner le plan pour que le haut corresponde au regard initial ou ajouter une flèche « Vous » orientée. Afficher B2 hachuré avec le niveau d’infection et montrer les deux accès menacés. Conserver les valeurs vitales en texte net. Le regard doit trouver le premier objectif avant de quitter le mur.

1. **Départ guidé.** « B2–B3 verrouillée · 90 unités restantes » puis « Demi-tour · isolez le conduit de G2 ». Le levier est derrière le joueur. Placer le premier marquage entre le joueur et le mur, puis deux chevrons près de la trappe. En libre, montrer la menace, les noms de zone et les coûts sans flèche de solution.
2. **Au levier B1–B5.** Plaque « G2 · 3 personnes / E · Isoler le conduit · −10 ». Après confirmation, bras abaissé, cadenas, bruit mécanique et temps restant. Sur le plan, interrompre les pointillés et afficher « Conduit fermé ». Ne pas écrire « G2 sauvé » à ce stade.
3. **B2.** Réserver le rouge à l’infection sur le plan, garder les voyants existants avec cadenas et texte. Orienter le joueur vers le côté B2 du levier B2–B3 quand il faut le renouveler. Ne pas lui faire traverser la porte à fermer. Prévenir si fermer B1–B2 le coupe du bureau. Si le retour est bloqué, afficher la porte concernée et son délai réel. Aucun passage fictif.
4. **Ouverture de B4.** Le plan sépare « Vous → radios B1 » de « G1 et G2 → B4 ». Les flèches de retour prennent le relais. Au bureau, G1 porte deux traits orange, G2 trois traits bleus. Plaques avec nom, effectif, chance et état. Les touches 1/2/3 restent réservées aux appels, E ou clic donne un ordre.
5. **B3, B5 et B4.** Identifier chaque sas sur les deux faces. Une bande au sol relie les personnages au seuil. Éviter toute caisse sur cet axe. B4 reçoit un éclairage chaud fixe et cinq emplacements. B6 conserve son nom de zone. La commande de sacrifice se trouve au poste B1 et porte « Commande à distance · B6 ».
6. **Aube.** Éteindre les flèches de mission et éclairer les deux commandes de B1 seulement si le choix est ouvert. Contrôler dans l’Outliner la plaque, le caisson et la baie du serveur. Le script [srv3](../../tools/tests/srv3.py) propose Y=980 mais le triplet retrouvé est (1100,920,0). Vérifier le transform de Choix_B6 avant montage. Ne rien effacer sur la seule foi du libellé « Disjoncteur ».

**Montage des repères.** Dans L_Night1_3D, poser un exemplaire de chaque lampe dans B1. Aligner la face lumineuse sur la surface utile. Ajouter une lumière locale si le mesh seul n’éclaire pas le décor. Garder le balisage indépendant des variations de BP_ZoneLight. Désactiver les collisions des décorations et leur réponse au canal de visée. Utiliser des chevrons en géométrie simple et TextRender pour les inscriptions. Vérifier de près la police et le sens au sol. Un panneau mis sur la face opposée est souvent plus lisible qu’une flèche au pied du joueur. Tester en 720p avant duplication.

## 3. Pourquoi les personnages passent inaperçus

- [j2_place](../../tools/tests/j2_place.py) installe deux personnages en B3 et trois en B5. Les cinq noms et leurs coordonnées de départ figurent dans L_Night1_3D. Les radios sont contre le mur ouest de B1. Le joueur qui vise une radio tourne le dos à la majeure partie de l’aile.
- [j2_surv](../../tools/tests/j2_surv.py) lance la marche sur Moving **ou** Evacuated. Les trajets d’environ 11 à 12 m à la vitesse visuelle par défaut de 150 cm/s prennent environ 7 à 8 s. Le GameMode peut déjà avoir résolu l’ordre pendant ce temps. À l’arrivée, Evacuate appelle SetActorHiddenInGame(true). [j2_test](../../tools/tests/j2_test.py) vérifie les modes internes. Il ne démontre pas que l’action est visible depuis les radios.
- Sans ordre accepté, un groupe vivant peut rester sur place. Le [journal](../journal.md) confirme que le bilan compte les groupes non morts. Un compteur de survivants positif ne prouve donc aucun départ. Une fin anticipée peut aussi recouvrir la scène avant la fin de la marche. Vérifier ce point en jeu avec les deux ordres rapprochés.

## 4. Lots 2 et 3 — Montrer le résultat de l’ordre

**Minimum à livrer.** Garder Manny, MM_Idle, MF_Unarmed_Walk_Fwd, MM_Death_Back_01 et les trois matériaux de groupe. Dans BP_Survivor.Evacuate, arrêter la marche, garder le personnage visible, jouer l’attente et le tourner vers l’accueil. Décaler Via et Exit selon le CSV pour que les cinq silhouettes restent distinctes. Les personnages d’ambiance ne doivent pas bloquer le joueur. Au décès, arrêter le déplacement avant de jouer la chute une seule fois. Au rejeu, restaurer pose, matériau, position, visibilité et minuteurs.

**À chaque ordre**, le HUD affiche deux lignes persistantes, y compris quand le joueur regarde ailleurs. Exemple après un seul ordre accepté et un refus au second groupe.

~~~
G1  II    B3 ──────► B4    En route       2 personnes
G2  III   B5 ······  B4    Refus          Réessayer au prochain pas
~~~

Lire les statuts réels. Si Evacuated précède l’arrivée visuelle, annoncer « Arrivée confirmée · 2 à B4 » et laisser finir l’animation. Ne pas inventer une durée de transit, retarder la simulation ou faire dépendre une victoire du rendu. Si le bilan apparaît tout de suite, montrer le résultat par groupe dans le bilan. La preuve de sauvetage doit rester lisible même sans vidéo.

**Amélioration visuelle.** Préparer trois cadrages fixes selon le CSV. Une seule capture active à la fois dans un Render Target partagé, affiché au-dessus des talkies. Sur ordre accepté, montrer le groupe concerné, puis la réception en B4 au franchissement visuel. Si deux groupes partent ensemble, privilégier B4 dès le premier passage et garder les deux lignes du HUD. Au repos, rafraîchir sur changement uniquement. Pendant la marche, actualiser par minuteur, couper hors champ, en pause et au bilan. Ne pas capturer l’écran de retour lui-même. Vérifier que le cadrage B4 couvre les deux seuils, élargir l’angle si nécessaire. Ces vues sont un retour de mission gratuit, sans ajout de commande de caméra ni prélèvement d’énergie. Si le coût graphique est excessif, garder uniquement le plan et les deux lignes.

## 5. Câblage Blueprint proposé

| Propriétaire | Variable | Type | Défaut |
|---|---|---|---|
| GM_Lockdown | GuidedRun | Boolean | false |
| GS_Lockdown | GuidanceTarget, BlockedDoor | Name | None |
| GS_Lockdown | ReturnPath | Array de Name | vide |
| BP_GuideMarker | FromZone, NextZone, TargetId | Name | None, par instance |
| PC_Lockdown | ViewedGroup | Name | None |
| PC_Lockdown | ActiveCapture | SceneCapture2D Object Reference | None |
| PC_Lockdown | CaptureTimer | TimerHandle | invalide |
| BP_Survivor | PassageShown | Boolean | false |
| WBP_Hud | PreviousG1, PreviousG2 | E_GroupStatus | Alive |

- **GM** — BeginShift, SetPlayerZone, changement de phase, de verrou ou de groupe → UpdateGuidance → calculer la cible suivant le lot 1 → BuildReturnPath sur les cinq portes, vérifier chaque état → écrire le GS → OnStateChanged une seule fois après les écritures. Une cible inaccessible doit donner le motif. Lire les coûts et délais dans DT_Balance. Les appels de SetPlayerZone doivent être vérifiés sur les six volumes.
- **Acteurs** — BeginPlay → Bind Event à GS.OnStateChanged → Refresh immédiat. BP_GuideMarker compare ses identifiants à la route publiée et commute la visibilité. E ou clic → PC → interaction existante → GM.RequestDoorToggle ou GM.RequestMove. Le GM renvoie le résultat. Un refus joue SW_UI_Denied et donne le motif. Une acceptation déclenche une seule confirmation par groupe.
- **Survivants** — Refresh → GetStatus → démarrer WalkStep si nécessaire → à Via, dispatcher visuel OnPassageShown(GroupId) une fois → à Exit, attente et Evacuate si confirmé. PC écoute le passage pour cadrer B4. Le dispatcher ne change aucun statut. Éviter cinq sons de succès superposés. Un son par transition de groupe dans le PC, bruit mécanique au levier, SW_Sys_PowerUp à l’ouverture de B4.
- **Interface** — Construct → Bind Event à OnStateChanged → RefreshGroups immédiat. Sur changement, actualiser les deux statuts et le plan à partir du GS. PC.SelectCapture choisit le cadrage de présentation. EndPlay ou Destruct → délier et arrêter les minuteurs. Aucun Event Tick d’interface.

## 6. Ordre de validation

| Lot | Essai | Critère de passage |
|---|---|---|
| 1 | Trois débutants en guidé, puis libre | Au moins deux trouvent B1–B5 avant 20 s et un talkie dans les 10 s suivant l’ouverture, si un groupe attend. Aucun ne tente de traverser une trappe après lecture. |
| 2 | Observer en PIE depuis B3, B5 puis B4 avec propagation neutralisée sur copie de test | Cinq acteurs visibles avant départ, marche réelle, seuils franchis sans traverser une porte fermée, 2 + 3 silhouettes distinctes à l’arrivée. Rejouer avec décès et refus. |
| 2 | Deux ordres rapides, ordre tardif, aucun ordre, perte totale | Comparer Status, Mode, Arrived, Hidden et les compteurs. Le total B4 + aile + perdus vaut cinq. Le bilan reste juste même si la caméra est coupée. |
| 3 | Rester face aux talkies pendant les deux départs | Identifier qui marche, qui refuse et qui arrive sans quitter le bureau. Comparer le temps d’image avec et sans capture au même endroit. |
| 4 | [Menus](11_menus_poste.md), pause, reprise, nouvel essai, mode A | Aucun doublon sonore, aucune entrée perdue, aucune action de jeu derrière un menu. |
