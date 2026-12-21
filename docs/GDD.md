# LOCKDOWN.EXE — Document de conception

Révision du 19 décembre 2026. Le mode B est le parcours principal. Voir [le parcours](specs/09_parcours.md), [les réglages](../data/DT_Balance.csv) et [l’audit du jeu et des assets](audit_jeu_assets.md). Les changements de conception du §7 restent à intégrer et à tester.

## 1. Thème

Une installation souterraine est infectée. Le joueur est technicien de nuit dans l'aile : il referme des portes, répartit une réserve d'énergie limitée et guide par radio deux groupes de survivants jusqu'à la sortie. Ton sobre, tension lente, interface qui se dégrade à mesure que l'infection gagne. Une seule nuit, tutoriel intégré (prise de poste guidée ou départ libre).

## 2. Boucle de jeu

1. **Prendre son poste.** Sauver cinq personnes en une nuit de 120 s. En guidé, `BeginShift(true)` commande le verrou B2–B3 via `SetDoorLocked`. Avec les valeurs de `DT_Balance`, le verrou coûte 10 unités sur les 100 disponibles. Le joueur commence donc à 90 unités. En libre, il commence à 100 et décide du premier verrou.
2. **Contenir.** L’infection part de B2. Toutes les 2 s, elle peut franchir une liaison ouverte. Le niveau 3 est mortel. Viser un levier et presser E ou cliquer bloque la liaison pendant 25 s pour 10 unités. Réappuyer pendant le verrou ne le prolonge pas. Protéger B3 pour G1 et surveiller l’accès B1–B5 pour G2.
3. **Évacuer.** Dès l’ouverture de B4 à 45 s, retourner au bureau. Viser le talkie du groupe et presser E. Un ordre accepté coûte 3 unités. En cas de refus, réessayer au pas suivant. Suivre le groupe jusqu’à confirmation de son arrivée.
4. **Répondre en parallèle.** Les touches 1, 2, 3 répondent aux appels. Lire les options, car la position du relais varie. Chaque relais coûte 12 unités. Trois signaux débloquent la décision finale. Le mur informe, les objets commandent.
5. **Conclure.** La fin anticipée s’applique uniquement quand chaque groupe est évacué ou mort et qu’au moins une condition est remplie :
   - Tous les groupes sont morts.
   - Le nombre de signaux relayés atteint `RequiredSignals` (3).
   - L’énergie restante est strictement inférieure à `RelayCost` (12 unités).

   Si un groupe attend ou se déplace, la nuit continue jusqu’à sa résolution ou jusqu’à 120 s. Si tous les groupes sont résolus avec des rescapés, moins de trois signaux et au moins 12 unités, les appels restent disponibles jusqu’à l’aube. Le choix éventuel dure 30 s et conserve le serveur par défaut.

## 3. Systèmes

| Système | Résumé |
|---|---|
| Zones | Six zones reliées, infection de 0 à 3. Sortie B4. Le mur indique leur état. |
| Portes | Sept portes. Verrouillage temporaire (`DoorHoldSeconds`), coût `DoorEnergyCost`. Une porte fermée interrompt un trajet. |
| Énergie | Portes, ordres et relais partagent la réserve. Certaines réponses rechargent le poste. Seuil bas défini par `LowEnergyRatio`. |
| Infection | Niveaux 0 à 3 ; se propage par les portes ouvertes. Retour visuel et sonore par zone. |
| Groupes | G1 (2 personnes, B3, moral 100) et G2 (3 personnes, B5, moral 65). `S_Group` : Alive, Moving, Dead, Evacuated. Le moral fixe la chance de suivre un ordre. |
| Radio | Ordres de déplacement (coût `RadioEnergyCost`), appels avec trois réponses (`DT_Events`), signaux à relayer (`RequiredSignals` = 3). |
| Mode A uniquement | Terminal, courriels et gestion des caméras restent hors du parcours 3D. |
| Corruption | L'interface se dégrade en trois paliers (`CorruptionStep1` à `3`) via `MPC_Corruption`. Option « réduire les effets ». |
| Fins | Deux fins, si le seuil de signaux est atteint : **préserver le serveur** (preuves conservées, aile isolée) ou **sacrifier B6** (réseau rendu au central, preuves effacées). Le nombre de survivants ne change pas. En dessous du seuil : évacuation simple. Perte totale : « Silence radio ». |

## 4. Architecture

GameMode = règles. GameState = état, sans décision. PlayerController = entrées et interface. Chaque action passe par une fonction du GameMode, qu'elle vienne d'un clic, du terminal ou, en VR, d'un levier. Voir `docs/specs/00_architecture.md`.

## 5. Périmètre 3D (décision du 2026-12-15 : pas de casque VR disponible)

- **Mode A, écran plat (repli)** : `L_Night1` et `WBP_Main`, conservés pour comparaison et tests.
- **Mode B, 3D à la première personne sur PC (écran plat)** : le joueur est un technicien dans l'aile ; poste de contrôle en salle, leviers de porte visés à la souris, combiné radio. Clavier/souris ou manette. Pawn `BP_FPPawn`.
- **VR (OpenXR)** : optionnelle, jamais testée (aucun casque VR). Le plugin reste activé ; aucune promesse de livraison en VR.
- **Règle** : le pawn et les acteurs de la scène ne décident rien ; ils appellent le GameMode (par exemple `RequestDoorToggle`). Les règles de la nuit ne changent pas.
- Choix du mode : `PC_Lockdown` crée `WBP_Main` (mode A) ou possède `BP_FPPawn` (mode B), selon `ControlMode`.
- Détail : `docs/specs/06_vr_deplacement.md` (nom historique, lire « 3D première personne »), `docs/audit_vr_ui_assets.md`, `docs/plan_vr_sessions.md`.

## 6. Hors périmètre

Autres nuits, multijoueur, Quest autonome, C++.

## 8. Variante « Exploration » (proposition du 21 décembre 2026)

Le joueur parcourt les six zones, fouille, ramasse des batteries (énergie), un badge (B6), des disques (signaux) et des trousses (exposition, moral), puis escorte G1 et G2 jusqu'à B4 ou les envoie par radio. Une exposition en zone infectée peut l'évanouir. Activée par `ExploMode` (ligne `Night1_Explo` de `DT_Balance`), sans toucher à la spec 09. Détail : [spec 16](specs/16_exploration_ressources.md), [DT_Items](../data/DT_Items.csv), [DT_Loot](../data/DT_Loot.csv), [DT_AssetSlots](../data/DT_AssetSlots.csv).

## 7. Cible de conception à tester en mode B

- **Apprendre en regardant la salle.** Au départ guidé, indiquer « B2–B3 déjà verrouillée · Protégez G2 côté B1–B5 ». Montrer le trajet, puis le retour vers les talkies. En libre, garder les noms, les pictogrammes et le plan sans imposer l’ordre des actions.
- **Rendre le sauvetage vérifiable.** Afficher séparément les personnes arrivées à B4, encore dans l’aile et perdues. Réserver « Évacuation » aux parties avec au moins une arrivée. Si des personnes sont encore vivantes sans aucune arrivée, afficher « Évacuation manquée ». Réserver « Silence radio » à la perte totale. Le choix du serveur reste indépendant du nombre d’arrivées et ne ressuscite personne.
- **Faire comprendre le coût des choix.** Afficher l’effet et le prix avant validation. Distinguer le résultat du sauvetage de la décision sur les preuves. Conserver les réglages actuels jusqu’au test du guidage.
