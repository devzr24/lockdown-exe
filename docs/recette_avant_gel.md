# Recette avant le gel

Ordre convenu avec Claude pour le mode B. Les scénarios ci-dessous sont à exécuter en PIE, puis les parcours retenus sont à rejouer dans le paquet Windows. Les résultats attendus ne sont pas des résultats de test.

| Ordre | Claude dans Unreal | Livrable Codex |
|---|---|---|
| 1 | Bilan, test `b_test`, capture | Cas et textes attendus ci-dessous |
| 2 | Guidage court en B1 et B2, capture | [Six repères et textes](guidage_avant_gel.csv) |
| 3 | Deux lignes de statut dans le HUD, capture | Libellés et transitions ci-dessous |
| 4 | Attente visible en B4, capture | Contrôles de cohérence entre animation et bilan |
| Après le gel | Planification de l’intégration des menus et des caméras | [Maquette et cotes UMG à 720p](specs/11_menus_poste.md#7-cotes-de-montage-à-1280--720) |

Claude garde les assets Unreal, `data/DT_Balance.csv` et `tools/tests/*`. Codex travaille dans `docs/`. Les corrections restent dans leurs commits respectifs. Les six placements proposés utilisent les positions actuelles comme repères. Aucun déplacement de levier n’est requis.

## 1. Bilan

Pour chaque scénario, relever les statuts des deux groupes juste avant le bilan, puis prendre une capture du résultat. Les trois compteurs s’appellent « À B4 », « Dans l’aile » et « Perdus ». Leur somme vaut cinq. Un groupe Alive ou Moving appartient à « Dans l’aile » tant que son statut reste inchangé.

| Cas | G1 (2) | G2 (3) | À B4 / aile / perdus | Titre attendu |
|---|---|---|---|---|
| B01 · Aucun ordre | Dead | Alive | 0 / 3 / 2 | Évacuation manquée |
| B02 · Un groupe arrivé | Evacuated | Alive | 2 / 3 / 0 | Évacuation |
| B03 · Tout le monde arrivé | Evacuated | Evacuated | 5 / 0 / 0 | Évacuation |
| B04 · Perte totale | Dead | Dead | 0 / 0 / 5 | Silence radio |
| B05 · Aube pendant le trajet | Moving | Evacuated | 3 / 2 / 0 | Évacuation |
| B06 · Départ impossible | Alive | Alive | 0 / 5 / 0 | Évacuation manquée |

Pour B01 et B06, le texte ne doit attribuer aucune prise en charge à B4. Pour B05, comparer les statuts au moment où le GameMode fige les comptes. Si une règle résout le déplacement avant ce moment, relever son résultat plutôt que forcer l’attendu du tableau. Pour B03 avec trois relais, prendre aussi une capture après le choix final et vérifier que les effectifs restent identiques. Le sort du serveur se lit sur une ligne dédiée.

## 2. Guidage court

À la prise de poste guidée, afficher « B2–B3 déjà verrouillée » puis « Faites demi-tour et isolez le conduit de G2 ». Le joueur regarde le mur sud au départ. La plaque est dans ce champ et la prochaine flèche indique le conduit, derrière lui. À l’arrivée au levier, le joueur doit pouvoir lire « Conduit B1–B5 · protège G2 » et distinguer la trappe d’une porte. La première consigne dépend de l’état de B1–B5 et disparaît dès que le verrou est confirmé.

La suite peut diriger vers B2–B3 lorsque son verrou a expiré et que G1 attend. Si les deux liens sont verrouillés, afficher « Surveillez les verrous · B4 bientôt ouverte ». Dès que B4 ouvre, afficher « B4 ouverte · rejoignez les radios en B1 » tant qu’un groupe attend un ordre. Pour le mode libre, garder les noms de zone et de poste. Les flèches d’objectif sont propres au guidé.

| Essai | Critère |
|---|---|
| Départ guidé | Depuis la vue initiale, lire la plaque, faire demi-tour et trouver le levier sans franchir de porte. |
| Renouvellement B2–B3 | Atteindre le levier depuis B2. Le chemin s’arrête avant la porte à verrouiller. |
| Retour pour les ordres | Rejoindre les talkies depuis B2, puis refaire depuis B1 côté conduit. Si B1–B2 est verrouillée, la signaler et retirer la flèche qui la traverse. |
| Lisibilité | Contrôler les flèches à 720p avec effets réduits et sans repère de couleur. Les décorations laissent la visée de E intacte. |

### Points à observer dans le paquet D

Les deux captures archivées montrent le début de la nuit. Les repères B2–B3 et le retour aux radios restent à observer dans ce paquet.

| Repère | Ce que montre la capture | Observation à relever pendant l’essai |
|---|---|---|
| [Plaque au départ](captures/guidage_02_plaque_depart.jpg) | « B2–B3 déjà verrouillée / Faites demi-tour / pour protéger G2 » reste lisible. La plaque partage le champ avec un appel et des rappels en bas de l’écran. | Le joueur fait-il demi-tour après avoir lu la plaque ou reste-t-il sur l’appel ? Noter la première consigne suivie. |
| [Conduit G2](captures/guidage_01_fleche_conduit.jpg) | Le texte est au sol, lu de biais, avec la caméra déjà inclinée vers le bas. Le levier est près du bord du cadre. | Depuis la hauteur de regard normale, le joueur remarque-t-il le repère puis voit-il le levier sans balayer toute la salle ? |
| Retour aux radios après B4 | Aucune capture de cette transition dans ces deux vues. | Prendre une capture en B2 vers B1, puis en entrant en B1. Relever la direction de la flèche et la présence d’un groupe en attente. |

#### Contrôle du paquet D, 2026-12-19

Contrôle rapide par Claude (pas un débutant), exe lancé hors de l’éditeur, 1280 × 720, propagation 0,08, départ guidé, clavier AZERTY. Deux nuits jouées. Les temps de jeu sont comptés depuis le début de la nuit (t = 120 s − chrono « Aube dans »). Quatre captures du contrôle sont archivées ci-dessous.

| Point | Résultat | Détail |
|---|---|---|
| Plaque de départ | Conforme | Lisible dès t ≈ 0 depuis la vue initiale, avec un appel radio affiché. Trois lignes. Le tiret est simple, sans « · » ni le texte de la spec. |
| Conduit G2 | Partiel | Depuis le regard normal, le levier B1–B5 et « CONDUIT G2 › » sont dans le champ, sans balayer la salle ni baisser fortement la caméra. Le marquage est coupé par le bord bas de l’écran et les lignes du HUD. La plaque lue en visant dit « B1 - B5 · E : verrouiller · 10 u », pas « Conduit B1–B5 · protège G2 ». Verrou confirmé à t ≈ 40 s puis t ≈ 32 s (mes temps, pas ceux d’un débutant). |
| Ouverture de B4 | Écart de texte | Ouverture à t = 45 s. La ligne du bas devient « B4 ouverte · E sur un talkie pour guider G1 ou G2 », et non « B4 ouverte · rejoignez les radios en B1 ». |
| Retour en B1 | Partiel | [Marquage au sol](captures/paquet_D_retour_radios_sol_B1.jpg) visible en baissant le regard à t ≈ 84 s, nuit 1. G1 était déjà perdu. [À l’entrée de B1 depuis B2](captures/paquet_D_entree_B1_regard_horizontal.jpg) à t ≈ 80 s, nuit 2, le repère est hors champ à hauteur normale. |
| Retour depuis B2 | Non démontré | La flèche côté B2 a été aperçue en bord de cadre à t ≈ 52 s en regardant vers B3. [Face au passage vers B1](captures/paquet_D_retour_B2_vers_B1.jpg) à t ≈ 70 s, le marquage visible se trouve au-delà du seuil, côté B1. La capture ne permet pas de juger le repère côté B2. |
| B1–B2 verrouillée | Non testé (voir le second contrôle) | Le verrouillage de B1–B2 n’a pas abouti lors de ce premier contrôle (E sans effet, levier peut-être hors de portée). Voir le second contrôle plus bas. |
| Bilan | Conforme | Nuit sans ordre, G1 vivant et G2 perdu : « À B4 : 0 · Dans l’aile : 2 · Perdus : 3 », titre ÉVACUATION MANQUÉE, aube atteinte. Nuit avec les deux groupes perdus : « 0 · 0 · 5 », SILENCE RADIO, fin à 106 s. |
| Épilogue | Défaut connu | Sur le [bilan 0 / 2 / 3](captures/paquet_D_bilan_0_2_3.jpg), le titre et les compteurs sont corrects. L’épilogue commence par « ÉVACUATION · » et ajoute que la relève prend en charge les survivants. Cette formulation prête à confusion quand les deux personnes sont toujours dans l’aile. |

À refaire en deux contrôles distincts. D’abord, prendre les deux captures du retour avec **B1–B2 ouverte**, à hauteur de regard, depuis B2 face au passage puis en entrant dans B1. Commencer dès l’ouverture de B4 avec un groupe encore en attente. Ensuite, vérifier le retrait du guidage quand B1–B2 est verrouillée. Le [CSV des placements](placements_salle_3D.csv) situe son levier côté B1. Pour observer le marqueur côté B2 alors que la porte est verrouillée, utiliser le cas contrôlé en PIE si le franchissement empêche la vérification dans l’exe. L’essai avec un débutant reste à faire ([feuille de relevé](releve_test_debutant.md)).

#### Second contrôle du paquet D, 2026-12-19

Même méthode que le premier contrôle (Claude, pas un débutant, exe hors de l’éditeur, 1280 × 720, propagation 0,08, départ guidé). Deux nuits jouées. Dans les deux, G1 était déjà perdu et G2 attendait un ordre à l’ouverture de B4 (t = 45 s). Dans la nuit B1–B2 ouverte, G2 est mort à t ≈ 80 s et la nuit s’est arrêtée. Temps = 120 s − chrono « Aube dans ».

**1. B1–B2 ouverte, B4 ouverte, un groupe en attente.**

| Capture | Temps | Verdict |
|---|---|---|
| [B2, face au passage vers B1](captures/paquet_D_ouverte_B2_face_passage.jpg) | t ≈ 44 s | Hors champ. Le « RADIOS » de B1 se voit à travers la porte, minuscule. Le repère de B2 n’est pas dans le cadre. |
| [B2, un peu à gauche du passage, regard baissé](captures/paquet_D_ouverte_B2_radios_B1.jpg) | t ≈ 50 s | Lisible mais coupé. « RADIOS · B1 » est au sol et la flèche finale passe sous la ligne de HUD du bas. Il faut baisser le regard. |
| [Entrée en B1 depuis B2, regard horizontal vers le bureau radio](captures/paquet_D_ouverte_entree_B1_vers_radios.jpg) | t ≈ 78 s | Coupé. « RADIOS » est un petit repère en bas à droite, contre le bord et le chrono. Illisible à hauteur normale. |

La [capture au sol en B1](captures/paquet_D_retour_radios_sol_B1.jpg) du premier contrôle reste le seul cas lisible de B1 : le texte y est à l’envers de ce côté.

**2. B1–B2 verrouillée.**

| Environnement | Contrôle | Résultat |
|---|---|---|
| Exe, côté B1 | [Levier B1–B2](captures/paquet_D_verrouillee_levier_B1B2.jpg), verrou à t ≈ 90 s : plaque « VERROUILLÉE · 25 s », LED rouge. [Sol de B1](captures/paquet_D_verrouillee_sol_B1.jpg), regard baissé vers la zone où « RADIOS » s’affichait. | Plus de texte « RADIOS » sur la zone. Retrait côté B1 conforme. |
| Exe, message | Ligne du bas pendant le verrou. | Inchangée : « B4 ouverte · E sur un talkie pour guider G1 ou G2 ». Aucun message ne signale le passage fermé. Écart avec le §2. |
| Exe, côté B2 | Observation du repère de B2 avec la porte fermée. | Non faite : la porte empêche d’être en B2. |
| PIE, côté B2 | `guide_test.py`, copie avec propagation 0,08 (`SpreadProbability` = 0,08, hors dépôt). | PASS. À B4 ouverte (el = 45 s), `Guide_Retour_depuis_B2` et `Guide_Retour_dans_B1` sont visibles. Après verrou B1–B2, les six repères sont masqués, y compris `Guide_Retour_depuis_B2`. |

Limite du test PIE : il lit la visibilité des composants, pas l’image. Il ne vérifie pas le message de blocage. Le levier B1–B2 ne se verrouille que si la visée est précise et proche : plusieurs appuis sur E sans effet avant d’y arriver.

**À faire.** Ajouter le message de blocage quand B1–B2 est verrouillée. Décider si les repères de retour doivent monter à hauteur de regard ou s’éloigner de la ligne de HUD du bas. Le test avec un débutant reste séparé.

Si le joueur regarde le sol longtemps ou manque le repère, essayer d’abord un chevron plus lisible depuis l’approche, ou un rappel à hauteur de regard près du levier. S’il suit l’appel au lieu de la plaque, vérifier quelle consigne peut disparaître au départ. Ces ajustements sont à décider après le relevé. Si le joueur trouve B1–B5 et les talkies dans les temps, les captures seules ne justifient pas de déplacer les repères.

## 3. HUD et arrivée visible

| État ou événement du groupe | Libellé court |
|---|---|
| Alive avant B4 | Attend · B4 fermée |
| Alive après ouverture | Attend un ordre |
| Refus confirmé, groupe toujours Alive | Refus · Réessayez au prochain pas |
| Moving | En route vers B4 |
| Evacuated | À B4 · arrivée confirmée |
| Dead | Contact perdu |

Chaque ligne conserve G1 ou G2 et son effectif. Afficher le refus après l’événement correspondant, puis réafficher le statut courant au prochain pas ou à sa modification. Ne jamais déduire Moving d’une dépense d’énergie ou d’une animation. Vérifier que les lignes persistent quand le joueur regarde ailleurs et pendant un appel entrant.

En B4, vérifier que les acteurs ont terminé leur marche, restent visibles et jouent l’attente. Si l’arrivée logique précède l’arrivée à l’écran, le HUD suit le GameState et l’animation finit son trajet. Lors d’une fin anticipée, le bilan doit rester exploitable même s’il masque cette arrivée. Tester aussi le rejeu pour contrôler le retour aux positions et poses initiales.

## 4. Une partie découverte dans le paquet Windows

Faire jouer un débutant à 720p en guidé et sans aide orale. Chronométrer le premier verrou utile et le retour au premier talkie après l’ouverture de B4 si un groupe attend. Repères de test proposés à 20 s et 10 s respectivement. En fin de partie, lui demander de pointer sur le bilan les personnes arrivées, encore dans l’aile et perdues. Relever le premier endroit qui l’a fait hésiter.

## 5. Textes prêts à proposer après le contrôle du paquet

Ces propositions servent de référence si les captures ou l’essai confirment un blocage. Les variantes de guidage détaillé restent réservées au départ guidé. Conserver une ligne dédiée aux appels radio.

| Moment | Texte proposé | Quand l’afficher |
|---|---|---|
| Première consigne guidée | « Faites demi-tour · Isolez le conduit B1-B5 pour protéger G2. » | B2–B3 déjà verrouillée, B1–B5 ouverte. Garder la mention du verrou sur la plaque. |
| Levier de la trappe | « Conduit B1-B5 · G2 » puis « E · Verrouiller · {coût} u » | Levier visé et disponible. Lire le coût dans DT_Balance. Après réussite, conserver l’état et le temps restant du verrou. |
| Retour depuis B2 | « B4 ouverte · Rejoignez les radios en B1. » | Départ guidé, un groupe attend, joueur en B2 et B1–B2 ouverte. Mettre « B1 · RADIOS » à hauteur de regard si les captures confirment que le marquage au sol reste hors champ. |
| Retour bloqué depuis B2 | « Passage vers B1 verrouillé · Attendez sa réouverture. » | Départ guidé, un groupe attend, joueur en B2 et B1–B2 verrouillée. Afficher le délai restant seulement si le GameState fournit l’échéance réelle. |
| Une fois en B1 | « Visez un talkie · E pour donner un ordre. » | B4 ouverte, joueur au poste et un groupe attend. L’aide de visée nomme le groupe ciblé. |
| Refus réel d’ordre | « G2 refuse · Réessayez au prochain pas. » | Retour de l’ordre pour G2. Utiliser G1 si le refus concerne G1. Le refus ne remplace pas durablement l’objectif de phase. |

Pour un `TextRender`, utiliser le tiret simple dans les identifiants si la police ne possède pas le demi-cadratin. Un chevron de signalétique peut être dessiné par un mesh ou une texture si le caractère ne s’affiche pas proprement.

**Épilogue à vérifier indépendamment du guidage.** Lorsque `EvacuatedCount = 0` et `InsideCount > 0`, garder le titre « ÉVACUATION MANQUÉE » et proposer « Aucun groupe n’a atteint B4. Des personnes sont encore dans l’aile. » Les compteurs donnent les effectifs. Une éventuelle décision sur le serveur reste sur sa ligne. Pour le cas 0/2/3 du paquet D, vérifier que le paragraphe ne commence plus par « ÉVACUATION » et n’annonce aucune prise en charge. Rejouer aussi un cas avec arrivée à B4 et le cas 0/0/5 pour vérifier qu’ils conservent leur résultat.
