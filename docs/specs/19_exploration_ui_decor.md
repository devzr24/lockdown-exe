# 19 · Interface et décor de l’exploration

Cette maquette suit les commandes du [paquet Exploration](../demo_exploration_paquet.md). Les textes à intégrer sont dans [DT_ExplorationUI.csv](../DT_ExplorationUI.csv). Les repères, sources et licences du lot 6 figurent dans [DT_AssetSlots.csv](../../data/DT_AssetSlots.csv). Les montages et leurs contrôles en jeu restent à réaliser.

## Sas B4 et commande manuelle

Depuis B3, placer la plaque commune au-dessus des commandes, à gauche de l’ouverture. Fond anthracite mat `#141A1D`, lettres ivoire `#F2F1E9`, capitales de 10 cm et interligne de 13 cm. Gabarit initial de 170 × 36 cm, centré près de (2770, 1130, 285), face vers −Y. Un seul voyant à gauche du texte. Garder le texte et le voyant lisibles à 3 m avec l’éclairage de la carte.

```text
┌───────────────────────────────────┐       ┌───────────────────────────────────┐
│ ●   SAS B4                        │       │ ●   SAS B4                        │
│     HORS TENSION                  │       │     EN SERVICE                    │
└───────────────────────────────────┘       └───────────────────────────────────┘
       rouge à l’arrêt                             vert, porte franchissable
       ambre pendant la manœuvre

 À portée, sur les platines                           Pendant la manœuvre, dans le HUD
 ┌─ HAUT ────────────────────────────────┐            ┌─────────────────────────────┐
 │ E · Alimenter le sas (30 unités)      │            │ Commande manuelle · 12 s   │
 └───────────────────────────────────────┘            │ ████████░░░░░░░░░░░░        │
 ┌─ BAS ─────────────────────────────────┐            └─────────────────────────────┘
 │ E · Commande manuelle (20 s)          │
 └───────────────────────────────────────┘            Relâcher E · Annuler
```

Les deux platines restent séparées à Z=205 et Z=100. Chacune porte sa ligne. Surbrillance de la ligne visée à portée. Récupérer la touche à partir de l’action d’interaction existante. `E` est l’exemple clavier de la maquette. Les lignes disparaissent à la mise en service. La fiche du sas, elle, reste affichée quand on vise la commande manuelle déjà activée (« EN SERVICE / Activé ») : décision du propriétaire, 2026-12-22. Maintenir E sur la platine basse démarre la commande. La barre reste visible quand le joueur détourne le regard tant qu’il garde E enfoncée et reste en B3. Relâcher ou quitter B3 avant la fin annule la commande. Afficher la progression écoulée et arrondir le temps restant au supérieur.

## Retrait du panneau mural et disposition du HUD

[Ouvrir la maquette navigable](../assets_ui/maquette_exploration_sans_mur.html) pour comparer l’accueil, l’exploration, le sas, l’ordre local et le bilan. Le bouton de largeur permet de vérifier la composition à 920 px.

**Dans Exploration, retirer de la vue l’écran mural interactif et son aide en B1.** Les acteurs `EcranMural` et `AideMurale` restent disponibles pour la nuit classique. Après initialisation de la ligne de jeu, le PlayerController applique la visibilité en fonction d’`ExploMode`. En Exploration, masquer les composants, désactiver leur collision de requête et couper le focus ou le routage de pointeur éventuel. Poser près de la sortie physique de B1 une plaque éclairée « B2 · Couloir → ». Une seule signalétique locale suffit au départ.

| Emplacement | Contenu pendant Exploration |
|---|---|
| Haut gauche | Un objectif à la fois, selon l’état publié par le jeu. Départ « Trouvez une batterie en B2 ». Ensuite « Remettez le sas B4 en service ». Quand le sas est ouvert « Rejoignez le groupe de l’escalier », puis « Rejoignez le groupe des archives ». Si G2 est déjà sorti, l’objectif désigne G1. |
| Haut droite | Chrono, « 2 sur 5 sauvés », puis réserve, alignés à gauche dans un cadre à filet vert. Sous le chrono, la part de nuit restante ; à droite des sauvés, cinq cases ; sous la réserve, sa jauge sur `MaxEnergy`. Monté par `etat_step1.py` (2026-12-22). |
| Près du réticule | Une invite uniquement sur un objet ou un groupe à portée, par exemple « E · Envoyer vers le sas ». Remonter les étiquettes des groupes à hauteur de regard et retirer les étiquettes à plat au sol. |
| Bas centre | Un seul bandeau temporaire pour le dernier retour utile. Pendant une commande manuelle, la barre de progression dispose d’une place fixe séparée. |

Ancrer les deux blocs supérieurs dans des zones distinctes. À 920 px de large, autoriser le retour à la ligne de l’objectif et garder la réserve, le chrono et le total lisibles. Remplacer les deux lignes permanentes G1/G2 par le compteur. Quand un groupe ne peut plus être sauvé, afficher son statut dans le retour d’événement, puis mettre à jour l’action suivante. Éviter les annonces qui se répètent sur le mur, le HUD et la radio. Le bilan donne les trois nombres et conserve les boutons « Rejouer » et « Menu ».

Pour l’accueil, reprendre le [montage du menu 3D](12_montage_umg_menu_principal.md). Cadrer le bureau et le CRT sur la droite. À gauche, garder le titre et deux commandes visibles, **Jouer** puis **Quitter**, avec le focus sur Jouer. Réserver le style du menu plein écran à l’accueil et à la pause. Pendant la marche, les commandes passent par la visée et le retour d’action.

**Validation.** Démarrer Exploration, vérifier la disparition de l’écran et de son aide, puis contrôler le parcours et les invites à 1280 × 720 et autour de 920 px de large. Tester une information de groupe, une commande manuelle et un refus pendant qu’un objectif est affiché. Refaire le lancement et une interaction au mur en `Night1`, le menu à la souris et au clavier, ainsi que pause, reprise et retour au menu.

## Groupes et compteur

```text
  Visée à portée en B3 ou B5         Sas hors tension                     Plaque en B4
  ┌───────────────────────────┐      ┌─────────────────────────────┐      ┌──────────────────────┐
  │ E · Envoyer vers le sas   │      │ G1 attend · Sas hors tension│      │   2 sur 5 sauvés    │
  └───────────────────────────┘      └─────────────────────────────┘      └──────────────────────┘
```

Afficher « attend » pour un groupe vivant devant un sas hors tension. L’appui transmet la demande au GameMode, qui affiche le refus. Le joueur revient donner l’ordre après la mise en service. À l’acceptation, le groupe est évacué et le compteur augmente immédiatement. Retirer l’invite pour un groupe résolu et garder « G1 évacué. » ou « G2 évacué. » dans le bandeau. Placer le compteur sur fond sombre à (3490, 1700, 180), yaw −90°, texte d’environ 13 cm, visible depuis le centre de B4.

## Montage Blueprint

| Propriétaire | Variable | Type | Défaut / source |
|---|---|---|---|
| GS_Lockdown | ExitPowered | booléen | false |
| GS_Lockdown | ManualExitRemaining | réel | 0 |
| GS_Lockdown | ArrivedCount | entier | 0 |
| GM_Lockdown | ManualExitSeconds, RestoreExitCost | réels | ligne active de DT_Balance, 20 et 30 dans Night1_Explo |
| BP_ExitPanel | Mode | chaîne | PAY, MANUAL sur la platine basse |
| BP_RescuePoint | GroupId | chaîne | renseignée par instance, G1 ou G2 |
| BP_ExitCounter | SurvivorTotal | entier, valeur dérivée | somme des tailles initiales de G1 et G2, 5 dans la nuit actuelle |
| WBP_Hud | ManualProgress | réel d’affichage | 0 |
| WBP_Hud | ManualSecondsLeft | entier d’affichage | 0 |

- **Initialisation.** `BeginPlay` des acteurs → récupérer `GS_Lockdown` et les références utiles → `Bind Event to OnStateChanged` → `Refresh`. Côté interface, le PlayerController initialise `WBP_Hud`, inscrit le widget au dispatcher de changement d’état et appelle un premier rafraîchissement. Détacher les événements à la destruction. Limiter les nouveaux affichages à `ExploMode`.
- **Plaque et platines.** `Refresh` → lire `ExitPowered` et `ManualExitRemaining` → sélectionner texte, visibilité des commandes et couleur du voyant → mettre à jour les composants. Les deux volumes interactifs existants gardent leur visée distincte. La plaque, le voyant, le compteur et les accessoires ignorent le canal de visibilité du trace.
- **Commande manuelle.** Action d’interaction → acteur visé à portée → `RestoreExit` ou `BeginManualExit` selon la platine → GameMode valide et publie l’état. Le minuteur existant `ManualTick` diffuse `OnStateChanged`. Dans `WBP_Hud`, `Refresh` → tester `ManualExitRemaining > 0` → afficher/masquer → si visible, `Ceil(Remaining)` pour le texte et `Clamp(1 - Remaining / ManualExitSeconds, 0, 1)` pour la barre, avec durée positive. `PowerExit` et `CancelManualExit` publient l’état final après remise à zéro.
- **Invite locale.** Sur le changement de cible issu de la visée existante, transmettre au PlayerController la référence et la portée. `Refresh` à chaque changement de cible ou d’état → lire le statut du groupe et l’état du sas → masquer ou afficher l’invite. L’action passe par `BP_RescuePoint.Interact` → `GM_Lockdown.RequestLocalSend`. Réutiliser le résultat de la fonction pour le retour de refus ou de confirmation.
- **Compteur.** `Refresh` → lire `ArrivedCount` → formater avec la somme des tailles initiales du scénario → `Set Text`. Capturer ce total au début de la nuit à partir des données de groupes. Un décès laisse le dénominateur intact. `UpdateArrived` publie l’état après une évacuation. Observer le dernier changement avant le bilan. L’interface se rafraîchit sur les événements et le minuteur du GameMode.

Le voyant passe du rouge à l’ambre pendant la commande, puis au vert lorsque le sas ouvre. La barre progresse sans clignotement. Réutiliser `SW_Lever_Pull` pour le démarrage, `SW_UI_Click` pour l’annulation, `SW_UI_Denied` pour les refus et `SW_Sys_PowerUp` pour l’ouverture. `SFX_DoorRelay` confirme l’envoi et le nombre change sur le compteur. Déclencher les sons depuis les actions et transitions, une fois chacune. Le décor partage l’ambiance sonore de la zone. La prise d’une batterie conserve le flash de confirmation et `SW_Sys_PowerUp` du ramassage.

## Décor et batteries

Utiliser les poses des [repères](../placements_exploration_decor.csv) et [acteurs](../placements_exploration_acteurs.csv) comme points de départ. Contrôler le pivot du maillage en scène avant d’ajuster la hauteur du pickup. Les valeurs d’interaction restent dans les tables existantes.

| Zone | Repère visible depuis le chemin principal |
|---|---|
| B1 | Bureau et CRT qui cadrent le départ. |
| B2 | Caisse de secours Megakit et batterie bien éclairée côté sud de la caisse. La paroi de White Noise Team reste une option de décor sous CC BY 4.0. Créditer l’auteur si elle est intégrée. [Post Soviet Hospital Corridor](https://www.fab.com/listings/a29147fa-a931-44ab-9870-4573988b8245) · [Crédits](../credits_assets.md) |
| B3 | Lampe latérale vers les deux silhouettes de G1, avec un espace pour viser le point d’ordre. |
| B4 | Chariot sur le bord est, côté batterie lisible en entrant. Le voyant du sas est côté B3. |
| B5 | Rayonnage contre le mur nord et trois silhouettes dégagées, avec la batterie de maintenance à proximité de sa niche. Importer le FBX 2K disponible localement. [Steel Frame Shelves 01, Poly Haven](https://polyhaven.com/a/steel_frame_shelves_01) |
| B6 | Baie visible depuis B5 et tableau distinct. L’activation des commandes relève du lot de choix B6. |

Fournir un maillage original `SM_Battery` avec les outils de modélisation Unreal. Corps rectangulaire biseauté d’environ 28 × 18 × 18 cm, poignée sur le dessus, deux bornes visibles et étiquette claire avec éclair. Variante maintenance à 80 % de la taille et étiquette distincte. Monter le mesh sur `BP_Pickup` avec un pivot bas et un matériau par variante. Alimenter les deux lignes de `DT_Items` avec la même référence de mesh après sa création. Garder le volume de visée existant, indépendant du maillage. Réutiliser les slots et gains de `DT_Loot`. Le chariot, le rayonnage et les silhouettes doivent dégager les seuils, les cibles de visée et le trajet du joueur. Reprendre les crédits CC BY dans l’écran de crédits à partir du [registre](../credits_assets.md). Les lampes et la caisse du MegaKit sont sous CC0. [Quaternius](https://quaternius.com/packs/modularscifimegakit.html)

## Recette

| Cas à jouer | Résultat attendu |
|---|---|
| Début en B3, à 3 m puis à portée | Plaque et état lisibles à 1280 × 720. Visée haute et basse distinctes, à la souris et à la manette. |
| Paiement à 20 unités, puis à 35 | Refus sonore à 20. À 35, débit de 30 une seule fois, voyant vert, ouverture et franchissement. |
| Manuel à 0 unité, détourner le regard, puis sortir de B3 | Barre visible pendant le maintien en B3. Relâcher E ou quitter B3 annule et masque la barre. |
| Manuel jusqu’au terme | Une ouverture, un son, zéro débit. La barre disparaît et les commandes se retirent. |
| Ordre au sas éteint, puis retour après ouverture | Attente et refus, aucun départ automatique. Envoyer G1 puis G2 donne 0 → 2 → 5, puis le bilan. Un ordre répété sur un groupe résolu laisse le total identique. Tester aussi G2 en premier pour lire 3 sur 5 au passage par B4. |
| Parcours des six zones, ramassages et rejeu | Repères visibles, visée libre, gains +25/+15/+25 selon le slot, jauge limitée à 100. À réserve pleine, le pickup reste accessible. Compteur à 0 et batteries restaurées au rejeu. |

Consigner les résultats séparément en PIE et dans le paquet Windows. Contrôler le mode de repli avec la ligne `Night1`.

## Équilibrage retenu pour la démo

Départ à 20, paiement du sas à 30, batterie B2 à +25, commande manuelle gratuite en 20 s. Sur le trajet direct, B2 donne 45, ou 35 après un verrou. À 35, payer laisse 5 et économise 20 s. Avec deux verrous, le joueur arrive à 25 et peut passer au manuel. Cette voie reste possible même à 0.

Le script de pose prévoit une cloison pleine derrière les trappes du conduit B1–B5. Le cas 05 de la [recette Windows](../recette_exploration.md) contrôle le franchissement avant ouverture. Toute route jouable vers la batterie B5 (+25) à ce stade permettrait aussi de financer le paiement.
