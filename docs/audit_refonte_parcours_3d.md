# LOCKDOWN.EXE · Audit de la boucle 3D

Le mode B place le joueur dans une aile de six zones, mais concentre plusieurs des décisions décisives au poste B1. Pour faire de la première personne une mécanique de jeu, je propose de **traverser l’aile pour aller chercher les survivants, puis de les voir arriver à la sortie**. Le sauvetage donne une raison de visiter les lieux. La décision sur les preuves donne un rôle à la salle serveurs.

Audit du dépôt local au commit `110c048`, des placements et des comptes rendus de l’exécutable. Les constats de jeu citent les essais et captures existants. Les changements ci-dessous sont des propositions à tester.

## 1. Diagnostic

| Priorité | Constat | Effet en partie |
|---|---|---|
| P0 | **Les objectifs ramènent en B1.** Le verrou du conduit B1–B5 est en B1, les talkies aussi. À l’ouverture de B4, la consigne envoie le joueur aux radios. Les deux commandes de fin sont également placées en B1. | L’intérêt de B3, B5 et B6 se lit surtout dans des statuts. Aller au contact des survivants n’est pas la manière normale de les aider ou de confirmer leur arrivée. [Placements](placements_salle_3D.csv) · [Boucle actuelle](GDD.md#2-boucle-de-jeu) |
| P0 | **La découverte, la gestion et les appels démarrent ensemble.** Le premier appel arrive à 0 s. B4 s’ouvre à 45 s alors qu’un verrou tient 25 s. L’énergie finance les portes, les ordres et les relais. Quand un groupe refuse, le joueur doit retenter au pas suivant. | Avant d’avoir pris ses repères, le joueur doit comprendre plusieurs délais et distinguer un ordre de sauvetage d’un choix radio. Un essai ancien s’est terminé à 40 s, avant l’ouverture. Avec la propagation à 0,08, un lot passif guidé a encore donné une première perte avant 45 s dans 3 nuits sur 30. Ce lot mesure la simulation passive. [Réglages](../data/DT_Balance.csv) · [Appels](../data/DT_Events.csv) · [Essai piloté](essai_debutant.md) · [Lot passif](audit_jeu_assets.md#ce-que-montre-la-partie) |
| P1 | **Le mur et le HUD se partagent les mêmes informations.** La capture du panneau montre deux chronos, l’énergie, les statuts et l’appel en même temps. La spec suivante prévoit de passer à un mur en lecture seule, toujours chargé du plan et du suivi. | Le joueur doit regarder une surface fixe pour des informations dont il a besoin en marchant. Les plaques, les voyants de porte et les personnes présentes peuvent porter l’essentiel. [Capture du panneau](captures/partie_2_mur_phase1.jpg) · [Projet de panneau](specs/11_menus_poste.md#lecture-de-la-maquette-hud-et-mur) |
| P1 | **Les zones partagent l’essentiel de leur décor architectural.** Le montage réutilise les mêmes familles de murs, sols et cadres. Dans la capture B3 vers B4, la plaque verte identifie bien la sortie, mais les triangles et les leviers donnent peu d’indices sur ce qui distingue les salles voisines. | Sans point de repère propre à chaque lieu, on suit les codes B1 à B6. L’habillage doit permettre de reconnaître les archives, le sas et la salle serveurs d’un coup d’œil. [Montage de la salle](../tools/tests/room.py) · [Vue du seuil B4](captures/paquet_4721f37_01_plaque_B4_depuis_B3.jpg) |

La carte 3D dispose déjà de cinq liaisons physiques dans le montage, sur la chaîne **B1 → B2 → B3 → B4 → B5 → B6**. B1–B5 et B3–B6 sont des conduits de la simulation. Les essais archivés démontrent surtout des déplacements entre B1 et B2 et des vues des seuils. Le franchissement des cinq liaisons dans une même partie reste à vérifier avec la collision réelle. [Montage des portes et des trappes](../tools/tests/room.py) · [Contrôles du paquet](recette_avant_gel.md#second-contrôle-du-paquet-d-2026-12-19)

## 2. Boucle proposée pour le mode B

**Consigne de départ** — « Retrouvez les cinq survivants. Faites-les sortir par le sas. »

| Lieu | Action et résultat visibles |
|---|---|
| **B1 · Accueil** | La plaque « Couloir / Escalier » est dans l’axe de départ. Un bref message nomme les deux groupes et B4. Le joueur apprend à marcher et à viser avant le départ du chrono, via le premier franchissement B1–B2. Le bureau reste un repère et le mur devient une plaque fixe sans interaction. |
| **B2 · Couloir** | Le voyant de quarantaine et le marquage d’escalier annoncent le foyer et indiquent la prochaine porte. Le passage vers B3 reste disponible à l’approche dans le départ guidé. |
| **B3 · Escalier** | Le levier B2–B3 est accessible côté B3. Fermer derrière soi protège les deux personnes visibles dans la pièce. Viser le point de rassemblement et interagir prépare leur départ. Si B4 est fermée, le groupe confirme qu’il attend son ouverture. |
| **B4 · Sortie** | Le sas s’allume à l’ouverture. Le joueur franchit le seuil vers un espace de rassemblement éclairé. Il voit G1 arriver et lit « 2 sur 5 à la sortie ». Le chemin vers les archives reste indiqué. |
| **B5 · Archives** | Le joueur retrouve les trois autres personnes et déclenche le même ordre local. Le trajet est B5 → B4. Si ce seuil est bloqué, le retour d’interaction nomme la porte à rouvrir. |
| **B6 · Serveurs** | La baie porte les deux commandes du choix à l’aube. Un objectif distinct annonce « Serveurs · Décider du sort des preuves ». L’accès à cette décision dépend d’au moins une arrivée à B4 dans la variante proposée. En cas d’expiration, le serveur est préservé. Les compteurs de sauvetage sont figés avant cette décision. |

**Règles à essayer.** Une seule interaction contextuelle pour isoler une porte ou appeler un groupe sur place. En mode B, un appel local valide accepte l’ordre sans tirage de moral ni coût radio. Avant B4 ouverte, l’ordre reste préparé et démarre dès que le trajet est libre. Une porte qui se ferme pendant le trajet remet le groupe en attente avec le motif affiché. La radio transmet des messages courts aux transitions, sans questionnaire pendant le sauvetage. Le compteur de relais sort de cette variante, et l’énergie sert aux verrous. Le HUD affiche une seule action à faire, le nombre de personnes arrivées et, pendant la crise, le temps et l’énergie. Les statuts détaillés apparaissent lorsqu’ils expliquent un blocage.

**Rythme de test.** Conserver la référence 120 s / ouverture à 45 s / verrou de 25 s pour chronométrer le trajet. Essayer sur une copie des données une variante à 180 s, ouverture à 30 s et verrou de 45 s avec les autres paramètres identiques. Garantir un départ guidé traversable jusqu’au levier en attendant le premier ordre local pour activer la propagation, avec une activation automatique à l’ouverture de B4 si aucun ordre n’a été préparé. Vérifier le temps requis pour aller de B5 à la baie avant de fixer la durée du choix. Utiliser `DT_Balance` pour tous ces délais.

## 3. Assets à mettre au service du parcours

Les téléchargements sont présents dans `lockdownAssets`, `lockdownAssetsRefonte` et `lockdownAssetsFinal` sur le Bureau. Plusieurs familles sont déjà utilisées, dont le Megakit, le bureau, les talkies et les sons de porte Kenney. La carte référence le chariot B4. La baie est importée et documentée côté commande finale. Le relevé de l’ancien paquet D comptait 166 fichiers du projet sur 253 dans son index. Ce chiffre concerne cette version et l’inclusion dans le paquet. [Inventaire du paquet D](audit_jeu_assets.md#inventaire-vérifié) · [Bibliothèques locales](passation_assets_claude.md)

| Zone | Ressource choisie | Usage à tester dans la carte |
|---|---|---|
| B1 · Accueil | Office et CRT, déjà intégrés | Bureau visible comme point de départ. Remplacer le grand écran fonctionnel par la signalétique de circulation. |
| B2 · Couloir | Post Soviet Hospital Corridor, disponible dans `lockdownAssetsFinal/01_Reception/CouloirFab/Content` | Essayer un seul module en habillage du passage B1 → B3, après contrôle de la source, du rendu et du gabarit. Réutiliser les collisions du blocage au premier essai. |
| B3 · Escalier | Megakit et `Prop_Light_Corner`, déjà présents dans le projet | Distinguer le palier et éclairer le levier côté B3. Garder les deux survivants visibles depuis l’entrée. |
| B4 · Sortie | Hospital Trolley et lampes Quaternius, déjà placés | Utiliser le chariot comme repère latéral de la zone d’arrivée. Dégager le centre et rendre l’arrivée des deux groupes visible. |
| B5 · Archives | Steel Frame Shelves 01, disponible dans `lockdownAssetsFinal/05_Archives/steel_frame_shelves_01` | Encadrer le groupe avec des rayonnages et garder le trajet B5 → B4 dégagé. |
| B6 · Serveurs | Server Rack et tableau électrique, maillages déjà présents | Mettre les commandes physiques dans la salle. Éclairer la baie quand la décision devient disponible. |

Ordre de montage conseillé. Jouer d’abord le trajet avec les assets déjà importés. Ajouter le module de couloir et les rayonnages seulement après une traversée réussie, puis vérifier à 720p les seuils, l’échelle, la visée et les crédits du lot réellement livré. Les sources et crédits connus figurent dans le [registre des assets](credits_assets.md).

## 4. Fiche Blueprint du prototype proposé

| Propriétaire | Variable | Type | Défaut |
|---|---|---|---|
| `GM_Lockdown` | `UseLocalRescue` | Boolean | False, activer sur la variante de `L_Night1_3D` |
| `GM_Lockdown` | `ShiftStartHandled` | Boolean | False |
| `GS_Lockdown` | `PreparedGroups` | Set of Name | Vide |
| `GS_Lockdown` | `PlayerZone` | Name | B1, initialisé par le GM |
| `BP_RescuePoint` | `GroupId` | Name | None, instancier G1 et G2 |

- **Franchissement.** `OnComponentBeginOverlap` de la zone → identifier le pawn possédé → `GM_Lockdown.OnPlayerEnteredZone(ZoneId)` → écrire `PlayerZone` dans le GS. Après validation du briefing, première entrée en B2 dans la variante → marquer le départ traité → appeler la branche de `BeginShift` qui démarre l’horloge avec B2–B3 ouverte → minuter l’ouverture de B4 et l’aube. Réutiliser les minuteurs et la pause existants.
- **Ordre local.** Entrée d’interaction du PC → visée sur `BP_RescuePoint` → `GM_Lockdown.RequestLocalEvacuation(GroupId)` → vérifier phase, zone, portée, statut `Alive` et doublon. Avant ouverture ou si passage fermé, enregistrer la préparation. Sinon, emprunter la transition commune vers `Moving` après avoir validé le trajet. À l’ouverture de B4, lors d’un changement de porte ou d’un pas de simulation, réévaluer les ordres préparés. Retirer la préparation au départ effectif ou au décès. Si le trajet s’interrompt, réutiliser le retour `Alive` et remettre le groupe en attente du passage. Une arrivée est comptée une fois par la transition vers `Evacuated`.
- **Conclusion.** À l’aube ou dès que les groupes sont tous résolus, figer « à B4 / dans l’aile / perdus ». Si une arrivée est confirmée, activer les acteurs de décision en B6, ouvrir le passage B5–B6 pour cette phase et démarrer `DawnChoiceSeconds`. `ChooseEnding` valide la première demande autorisée ou le choix automatique à échéance. Si personne n’est arrivé, afficher le bilan immédiatement.
- **Interface et retours.** Après une mutation, diffuser `OnStateChanged`. `WBP_Hud` et les acteurs concernés lient le dispatcher au démarrage, lisent l’état et délient à la destruction. Pas d’Event Tick d’interface. Au verrou, garder le clic métallique et le voyant. Préparation confirmée par une phrase du groupe et le statut « Attend l’ouverture ». À l’arrivée, montrer les personnes et jouer un seul signal par groupe. En B6, allumer les commandes disponibles et jouer une confirmation brève au choix. Conserver les points d’entrée du mode A et réutiliser son état de sauvetage et de bilan.

## 5. Critères de validation

1. **Parcours.** En PIE, atteindre dans l’ordre B1, B2, B3, B4, B5 et B6 dans une seule partie sans téléportation. Vérifier chaque collision au seuil. Le verrou B2–B3 protège depuis B3 sans enfermer le joueur hors du parcours vers B4.
2. **Sauvetages.** Préparer G1 avant l’ouverture, donner l’ordre à G2 en B5 après l’ouverture. Tester un passage bloqué puis libéré, un double appui et un décès en attente. Comparer les arrivées visibles au total du bilan. Tester une arrivée de chaque groupe séparément, puis cinq personnes.
3. **Final.** Vérifier les deux choix depuis B6, l’expiration, l’accès depuis B5 et le bilan en cas de perte totale. Rejouer un départ guidé et un départ libre, puis vérifier le mode A.
4. **Partie sans aide.** Dans le paquet Windows, faire jouer trois personnes. Mesurer le premier isolement utile, la première rencontre, le premier sauvetage et les zones visitées avant le bilan. Cible de prototype pour deux joueurs sur trois : atteindre B5, faire arriver au moins un groupe et pouvoir dire où trouver l’autre. Relever l’endroit où chacun hésite et lui demander quelle décision l’a intéressé.

Le premier lot à juger est **B1 → B2 → B3 → B4**, avec un groupe sauvé sur place, le panneau mural retiré et l’arrivée visible. Si ce tronçon rend le déplacement compréhensible et utile, appliquer le même principe à B5, puis déplacer le choix final en B6.
