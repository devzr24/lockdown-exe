# LOCKDOWN.EXE · Scénario de la variante « Exploration » (à valider par Codex)

> **Mise à jour : la [spec 18](specs/18_exploration_version_demain.md) fait foi (retour de Codex intégré : batterie du chariot de l'autre côté du sas, commande manuelle toujours disponible, choix final seulement à l'aube ou groupes réglés, DawnChoiceSeconds 45).**

Version du 21 décembre 2026, pour une livraison le 22. Version de repli : le tag `v-avant-exploration` (et la branche `archive/avant-exploration`). Travail sur la branche `feature/exploration`. Variante active seulement si `ExploMode` = vrai dans `DT_Balance` (ligne `Night1_Explo`). Le jeu actuel reste jouable avec `ExploMode` faux.

## 1. Histoire

Tu es le technicien de nuit d'une aile souterraine. Une contamination a déclenché le confinement et coupé le courant du sas de sortie (B4). Cinq personnes sont coincées : deux dans l'escalier (G1, B3) et trois dans les archives (G2, B5). Tu prends ta radio et tu pars les chercher. Le serveur de B6 garde le journal du confinement : à l'aube, tu décides de le préserver ou de couper la baie.

Une partie doit pouvoir se raconter ainsi : « J'ai trouvé une batterie, j'ai sorti deux personnes, puis je suis retourné chercher les trois autres. »

## 2. Règles (corrigées selon le retour de Codex, voir [spec 18](specs/18_exploration_version_demain.md) qui fait foi)

| Règle | Valeur de départ (à tester) |
|---|---|
| Énergie de départ | 20 (max 100) |
| Durée de la nuit | 300 s |
| Verrou de porte | −10 d'énergie, 25 s |
| Remise en service du sas B4 | −30 d'énergie, définitive |
| Commande manuelle du sas (sans énergie) | maintenir 20 s, gratuite |
| Propagation | 0,04 par pas de 2 s (au lieu de 0,08) |
| Batteries (positions fixes) | B2 armoire de secours +25, B4 chariot +15, B5 armoire de maintenance +25 |

Bilan d'énergie visé : 20 + 25 (B2) − 10 (verrou B3) − 30 (sas) + 15 (chariot) + 25 (B5) − 10 (verrou retour) = 35 à la fin, marge faible.

## 3. Déroulé

1. **B1 · Accueil.** Briefing : « Deux personnes dans l'escalier, trois dans les archives. Le sas n'a plus de courant. » Départ avec 20.
2. **B2 · Couloir.** Un voyant clignote sur l'armoire de secours : batterie +25. Voix étouffées derrière la porte de B3.
3. **B3 · Escalier.** Entrer dans la zone retrouve G1. E sur le groupe : il suit le joueur. Verrouiller B2–B3 derrière soi (−10).
4. **B4 · Sortie.** Le sas est hors tension. Avec 30 d'énergie : remise en service, définitive. Sinon : commande manuelle de 20 s pendant que l'infection avance. Batterie du chariot +15. Entrée de G1 dans B4 alimenté : évacué, « 2 sur 5 à la sortie ».
5. **B5 · Archives.** Entrer dans la zone retrouve G2 (3 personnes). Batterie de l'armoire de maintenance +25. Retour B5 → B4 : une porte verrouillée arrête le groupe, un groupe en zone d'infection niveau 3 meurt.
6. **B6 · Serveurs.** Accessible après au moins un groupe évacué. Deux commandes : préserver le serveur (preuves conservées, aile isolée) ou couper la baie (réseau rendu, preuves effacées). Sans choix au délai de 30 s, le serveur est préservé. Le nombre de survivants ne change pas.
7. **Bilan.** Sortis, restés dans l'aile, perdus (somme = 5), et la décision.

**Repli si le suivi à pied n'est pas prêt.** À l'entrée dans la zone du groupe, E envoie `RequestMove` sans tirage de moral. Le groupe marche seul vers B4.

## 4. Messages à l'écran (un bandeau de 5 s + une ligne d'objectif fixe)

Début : « Deux personnes dans l'escalier, trois dans les archives. Le sas n'a plus de courant. » · Batterie : « Batterie : +25. Réserve 45/100. » · Réserve pleine : « Réserve pleine. Dépense de l'énergie puis reviens. » · Énergie basse : « Énergie basse. Cherche une armoire en B2. » · Groupe retrouvé : « G1 retrouvé en B3. E : ils te suivent. » · Sas : « Sas hors tension. 30 d'énergie, ou commande manuelle. » · Arrivée : « G1 est à B4. 2 sur 5 sont sauvés. » · Perte : « Contact perdu avec G2 en B5. » · Aube : « Aube. Va en B6 décider du sort des preuves. »

## 5. Qui fait quoi

GameMode : toutes les règles (`RequestPickup`, `RestoreExit`, `ManualExit`, `RequestEscort`, évacuation, fin). GameState : l'état (énergie, sas alimenté, groupes suivis, arrivées), sans décision. PC et pawn : entrées et interface. Acteurs (batterie, panneau, groupe) : lisent le GS via `OnStateChanged`, appellent le GM. Aucun Event Tick d'interface. Détails : [spec 16](specs/16_exploration_ressources.md) et [spec 17](specs/17_instructions_indices.md), dont seule la partie nécessaire à ce scénario est retenue (voir §7).

## 6. Assets

État vérifié dans le dépôt et sur le Bureau (`lockdownAssets*`). Les chemins Unreal sont ceux du projet quand l'asset est déjà importé.

| Zone | Usage | Asset | État |
|---|---|---|---|
| B1 | Bureau, CRT, tableau, talkies | Office (`Props/Office`), `Props/Crt`, `Props/Switchboard`, `Props/Walkie` | Déjà dans le projet. Provenance de `90s_stylized_office.glb` à documenter avant diffusion, sinon primitives. |
| B2 | Habillage du couloir | Post Soviet Hospital Corridor (Fab) | Sur le Bureau : `lockdownAssetsFinal/01_Reception/CouloirFab/Content`. **À importer**, un seul module, après contrôle du rendu et des collisions. |
| B2 | Armoire de secours avec voyant | Aucun modèle dédié identifié | Primitive (boîte + lampe émissive) ou pièce du Megakit. **À choisir.** |
| B2 | Panneaux d'infection | Warning Signs (`02_Infection/sign_nakedsingularity.zip`) | Sur le Bureau. À importer si le temps le permet. |
| B3 | Escalier, levier, lumière | Megakit, `Prop_Light_Corner`, lever (`cc0_-_lever`, CC BY 4.0 de plaggy) | Déjà dans le projet. Dossier `03_Stairs` vide : rien à ajouter. |
| B4 | Chariot de maintenance (batterie) | Hospital Trolley | Déjà dans le projet (`Props/HospitalTrolley`). |
| B4 | Panneau du sas | Aucun modèle dédié | `simple_industrial_onoff_switch.glb` (Refonte) ou Switchboard. **À choisir.** |
| B5 | Rayonnages, armoire de maintenance | Steel Frame Shelves 01 (Poly Haven), Filing cabinet green (Fab) | Sur le Bureau (`05_Archives`). **À importer.** |
| B6 | Baie serveur, disjoncteur | Server Rack (`Props/ServerRack`), Switchboard | Déjà dans le projet. |
| Ramassables | Batterie | Aucun modèle trouvé | Cylindre primitif + matériau émissif, **à remplacer** si un modèle est trouvé. |
| Sons | Ramassage, sas, messages | `SW_Sys_PowerUp`, `SW_Sys_PowerOff`, `SW_Door_Open`, `SW_Lever_Pull`, `SW_Lever_Denied`, `SW_UI_Denied`, `SW_UI_Hover`, `SW_Radio_Static`, `SW_Alarm` | Déjà dans le projet. |
| Voix derrière la porte | Indice de B3 | `static1.wav` à `static14.wav` (Refonte) | Sur le Bureau. À écouter et choisir un. |
| Ambiance | Hum du sous-sol | `SW_Amb_BasementHum` | Déjà dans le projet. |

Crédits : toute importation s'accompagne d'une ligne dans [credits_assets.md](credits_assets.md) avant livraison.

## 7. Ce qui est coupé pour demain

Exposition et évanouissement, badge d'accès B6, disques d'archive, trousses, moral qui bloque le suivi, indices à trois niveaux, journal, butin aléatoire, moteur d'instructions complet, menu mural retiré (à faire après si le temps le permet). Ces éléments restent dans les specs 16 et 17.

## 8. Questions pour Codex

1. Le bilan d'énergie du §2 laisse-t-il un choix réel entre protéger le trajet et remettre le sas en service ?
2. Le sas qui reste alimenté après la remise en service rend-il le verrou B2–B3 trop peu coûteux ?
3. Nuit de 300 s et propagation à 0,04 : le groupe de B5 peut-il être sauvé après avoir sauvé G1 ?
4. Le repli (E envoie `RequestMove`) suffit-il si le suivi à pied n'est pas livré ?
5. Quels assets du §6 supprimer ou ajouter pour que chaque zone se reconnaisse en 3 s ?
6. Y a-t-il une incohérence avec [la spec 09](specs/09_parcours.md) ou [l'audit](audit_refonte_parcours_3d.md) ?

## 9. Critères de réussite

Parcours B1 → B6 sans téléportation. Batterie : +25 ou refus si la réserve est pleine. Sas : 30 d'énergie ou 20 s de commande manuelle, définitif ensuite. Évacuation comptée une seule fois, somme sortis + aile + perdus = 5. B6 fermée tant qu'aucun groupe n'est sorti. Choix final et expiration (serveur préservé). `ExploMode` faux : jeu actuel et mode A inchangés.
