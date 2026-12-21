# Recette Exploration sans menu mural · fin directe

Candidat Windows ____ · version et heure de construction ____ · testeur ____ · date ____  
Carte `L_Night1_3D` · réglage `Night1_Explo` · commandes ____ · résolution ____

La cible de la démo est la fin directe **Évacuation** au deuxième ordre local accepté. Les effectifs de G1 et G2 sont comptés à la validation de leurs ordres. Identifier le prochain paquet qui inclut le retrait du mur et le maintien de l’étape 11. Jouer à pied avec les entrées normales et chronométrer à partir de « Commencer ». Réserver les états forcés aux tests PIE. [Validation de la spec 19](specs/19_exploration_ui_decor.md#retrait-du-panneau-mural-et-disposition-du-hud)

| Cas | Procédure et résultat attendu | PIE | Paquet |
|---|---|:---:|:---:|
| 01 · Départ sans mur | Jouer → briefing → Commencer. Vérifier 20 unités, 300 s et 0 sur 5 sauvés. En B1, inspecter l’emplacement de l’écran et de son aide. Vérifier leur absence et l’absence de focus, de routage de pointeur ou d’invite résiduelle en visant et en interagissant à l’ancien emplacement. Repérer la plaque éclairée « B2 · Couloir → » et suivre la flèche jusqu’au seuil. Vérifier le sas B3–B4 fermé. | [ ] | [ ] |
| 02 · B2 et levier | Prendre la batterie en B2 avec E. Vérifier 20 → 45, gain de 25 et disparition de l’objet. Depuis B3, verrouiller B2–B3 une fois pour 25 s. Vérifier 45 → 35 et l’état commun des deux leviers. En PIE, contrôler aussi le plafond à 100, le gain réel à 90 et le refus à réserve pleine. | [ ] | [ ] |
| 03 · Paiement | À 20, viser la platine payante et presser E. Vérifier le refus sans débit. Après la batterie B2, ouvrir pour 30 unités. Avec le verrou du cas 02, vérifier 35 → 5. Contrôler le statut en service, l’absence de deuxième débit et le franchissement à pied. | [ ] | [ ] |
| 04 · Manuel | Dans une autre partie, maintenir E sur la platine manuelle et rester en B3 pendant 20 s. Vérifier le décompte, la barre séparée du bandeau, l’ouverture et l’énergie conservée. Détourner le regard en maintenant E, puis tester séparément le relâchement anticipé et la sortie de B3 touche tenue. À chaque annulation, vérifier le retour et la disparition de la barre. Le nouvel essai repart de 20 s. Relâcher après ouverture laisse le sas en service. | [ ] | [ ] |
| 05 · Conduit B1–B5 | Au départ, laisser le sas éteint et B2 intacte. Approcher la trappe côté B1, vérifier si elle offre un passage joueur, tenter la marche et l’interaction. Constater la zone obtenue. Si le joueur atteint B5, prendre sa batterie (+25), revenir en B3 sans passer par B4 et vérifier le paiement 45 → 15. | [ ] | [ ] |
| 06 · Refus avant alimentation | Viser G1 et presser E avant ouverture. Vérifier le refus, aucun évacué et aucun départ automatique à la mise sous tension. Donner de nouveau l’ordre une fois le sas ouvert. | [ ] | [ ] |
| 07 · G1 puis B4 | Viser le point d’ordre près de G1 et presser E. Vérifier « G1 évacué » et « 2 sur 5 sauvés » dans le HUD. Traverser B3 → B4 à pied et comparer au compteur physique. Le passage du joueur et un nouvel appui sur G1 laissent le total à 2. | [ ] | [ ] |
| 08 · B5 puis fin directe | Passer B4 → B5 à pied, viser G2 et presser E. Relever le total à 5 et le bilan **Évacuation** immédiat avec cinq survivants. Si le bilan recouvre le HUD dans la même image, prendre le bilan comme preuve du total final et noter que « 5 sur 5 sauvés » n’a pas été vu dans le HUD. Vérifier la fin avec un chrono encore positif. | [ ] | [ ] |
| 09 · Batteries après ouverture | Dans un parcours de contrôle, récupérer la batterie B4 (+15), puis celle de B5 (+25), avant l’ordre G2. Contrôler les gains réels, les sons et les points de passage. | [ ] | [ ] |
| 10 · Aube et rejeu | Laisser courir une nuit complète de 300 s sans envoyer G1 ni G2. À l’aube, relever le bilan à zéro sorti. Si les deux groupes meurent et que le bilan arrive avant l’aube, relever cette fin anticipée puis relancer le contrôle de l’aube. À chaque bilan, vérifier que sortis + dans l’aile + perdus = 5. « Rejouer » remet le sas hors tension, les batteries en place, le compteur à zéro et l’énergie à 20. | [ ] | [ ] |
| 11 · Non-régression `Night1` | Identifier le candidat configuré sur `Night1`. Lancer depuis le menu à la souris, puis refaire au clavier. En B1, vérifier que l’écran mural et son aide sont visibles, puis effectuer une action au mur et observer son retour. Vérifier les appels, la radio, l’ouverture historique à 45 s et les actions du mode A. Tester pause, immobilité du chrono pendant la pause, reprise de la marche et du chrono, puis retour au menu et nouveau départ. | [ ] | [ ] |

## Validation du HUD

Rejouer les contrôles aux deux tailles après fermeture du briefing. À largeur étroite, relever la taille réelle de la zone de jeu. Utiliser la même suite d’actions pour comparer les deux rendus.

| Contrôle | 1280 × 720 | Fenêtre d’environ 920 px de large |
|---|:---:|:---:|
| En B1, écran et aide absents, plaque « B2 · Couloir → » visible. Au clavier, chercher un éventuel focus résiduel. | [ ] | [ ] |
| Un objectif en haut à gauche. Vérifier ses changements après la prise en B2, l’ouverture du sas et l’évacuation de G1. À faible largeur, le texte peut revenir à la ligne sans empiéter sur le bloc droit. | [ ] | [ ] |
| En haut à droite, réserve, chrono et « n sur 5 sauvés » lisibles dans leurs lignes respectives. Les anciennes lignes permanentes G1/G2 ont disparu. | [ ] | [ ] |
| L’invite près du réticule est lisible en visant un objet ou un groupe à portée. Elle disparaît hors portée, hors visée et après résolution du groupe. Vérifier les étiquettes G1 et G2 à hauteur de regard depuis l’approche normale. | [ ] | [ ] |
| Un seul bandeau temporaire en bas. Avec l’objectif affiché, observer successivement une confirmation de batterie, un refus de paiement et un refus d’envoi avant ouverture, puis vérifier que chaque message expire et que la cible reste visible. | [ ] | [ ] |
| Pendant le maintien, la progression est lisible dans son emplacement fixe, séparée du bandeau. Observer le décompte, l’annulation puis une ouverture complète sur un autre essai. Vérifier que l’objectif et les deux blocs supérieurs restent lisibles. | [ ] | [ ] |

## Lisibilité et pose

- [ ] Platines du sas à 1280 × 720, à 3 m de face et à environ 30° de biais. Lire « HORS TENSION », puis « EN SERVICE ». À portée, vérifier que chaque visée sélectionne sa commande.
- [ ] Plaques du sas en plan rapproché. Contrôler le fond opaque et les éventuelles intersections avec P0–P5, ainsi que la baie dégagée après ouverture.
- [ ] Étiquettes G1 et G2 depuis leurs approches normales. Vérifier orientation, lisibilité et visée. Les silhouettes et le décor doivent laisser la cible accessible.
- [ ] Essai débutant sans aide orale. Relever le premier blocage, le temps à G1 et G2 et le résultat du bilan.

| Parcours Windows | Sas en service à | Ordre accepté G1 à | Ordre accepté G2 à | Infection de B5 à l’arrivée | Bilan | Preuve |
|---|---|---|---|---|---|---|
| Payé | ____ | ____ | ____ | ____ | ____ | ____ |
| Manuel | ____ | ____ | ____ | ____ | ____ | ____ |
| Débutant | ____ | ____ | ____ | ____ | ____ | ____ |

## Décor ajouté

Depuis le seuil d’entrée indiqué, cadrer à hauteur de jeu, dans l’axe de la zone. Prendre les deux vues au même point et avec la même orientation, en état normal (effets réduits désactivés). Entrer en B5 depuis B4 avant l’ordre à G2, afin que la silhouette soit encore en place. Conserver la visée et le HUD normaux du paquet.

| Zone | Point d’entrée | 1280 × 720 | 920 × 518 | Points à contrôler |
|---|---|---|---|---|
| B5 | Seuil B4 → B5 | À prendre | À prendre | Rayonnage et armoire posés au sol, sans traverser la cloison. La silhouette de G2 reste visible derrière le rayonnage depuis le seuil. Si les panneaux et la fuite déjà signalés en B5 sont présents, appliquer aussi les critères de lisibilité et de recouvrement. |
| B2 | Seuil B1 → B2 | À prendre | À prendre | Panneaux lisibles. Si la fuite est en B2, elle ne couvre ni invite ni plaque. |
| B3 | Seuil B2 → B3 | À prendre | À prendre | Panneaux lisibles. Si la fuite est en B3, elle ne couvre ni invite ni plaque. |
| B4 | Seuil du sas B3 → B4, après ouverture | À prendre | À prendre | Panneaux lisibles et dégagement du sas visible. |

Dans chaque zone, contrôler qu’aucun élément ne flotte ni ne traverse un mur. Si la prise d’entrée ne montre pas un point de contrôle, garder la prise prévue et joindre un détail. Noter la zone définitive de la fuite et la taille effective de chaque image.

## Contrôles supplémentaires · Exploration-5

Effectuer le parcours visuel à 1280 × 720 puis à 920 × 518, aux entrées normales, avec le même cadrage et les effets réduits désactivés. Renseigner la résolution réelle de la zone de jeu et joindre les captures. Référence de la carte du sas. [Fiche d’intégration B3](integration_maquette_b3.md) · [Maquette](assets_ui/maquette_b3_sas.html)

| Contrôle | Résultat attendu | 1280 × 720 | 920 × 518 |
|---|---|---|---|
| Panneaux | Lire les mots depuis l’entrée ou à distance de lecture normale. Vérifier de face, puis de biais, que le texte et les symboles sont à l’endroit et que le texte ne se lit pas en miroir. Contrôler le danger biologique et l’accès restreint séparément. | ____ | ____ |
| Fuite | Vue au ras du sol puis en surplomb. La projection reste au sol, sans débordement sur un mur, une plinthe, un meuble, un seuil ou un repère interactif. | ____ | ____ |
| G2 derrière le rayonnage | Avant l’ordre à G2, regarder depuis le seuil B4 → B5 à hauteur normale. G2 reste visible derrière le rayonnage et son panneau d’ordre est identifiable. | ____ | ____ |
| Objectif après G1 | Le HUD passe à 2 sur 5 et l’objectif en haut à gauche indique « Envoyez G2 : il attend en B5. » Vérifier que la réserve et le chrono restent lisibles. | ____ | ____ |
| Objectif après G2 | Relever le dernier objectif visible et le bilan direct 5 sur 5. Si le bilan remplace l’objectif dans la même image, relever « masqué par le bilan » et joindre la fin directe. | ____ | ____ |
| Invite près du réticule | Capturer l’invite sur trois cibles distinctes à portée : panneau G1, platine manuelle du sas et batterie B2. Tourner légèrement le regard puis reculer hors portée. L’invite disparaît sans rester attachée à l’ancienne cible. | ____ | ____ |
| Carte du sas · prête | Sas fermé, jauge vide, 20,0 s et invite « Maintenir ». | ____ | ____ |
| Carte du sas · maintien | Maintenir E à portée. Vérifier l’accent ambre, le décompte et la jauge qui progresse pendant que le sas reste fermé. | ____ | ____ |
| Carte du sas · annulation | Relâcher E avant 20 s. Vérifier « Commande interrompue », l’accent corail, le sas fermé et la jauge remise à zéro. Le prochain maintien repart de 20 s. | ____ | ____ |
| Carte du sas · ouverture | Maintenir de nouveau E pendant 20 s réelles. Vérifier le vert, le passage ouvert alors que E est encore enfoncée et la réserve inchangée au relâchement. | ____ | ____ |

Pour les quatre états, comparer le centrage de la carte, le pictogramme E, le contraste, l’absence de chevauchement et le bandeau unique. Les emplacements B2 à B4 sont à contrôler dans le premier paquet qui les inclut. Pour le lot B5 déjà annoncé, joindre les deux vues depuis le seuil B4 → B5, avec un cadrage complémentaire pour la fuite si elle sort du champ.

## Relevé manuel du prochain paquet

Paquet et configuration ____ · date ____ · testeur ____ · zone de jeu (px) ____

Inscrire un temps écoulé depuis « Commencer » pour chaque ligne. Recopier le message affiché mot pour mot, ou noter « aucun ». Une capture prise juste avant ou après l’action reste exploitable si l’instant et l’état visibles sont indiqués.

**Partie A · parcours complet.** Partir à 20, prendre B2, payer le sas sans verrou supplémentaire pour pouvoir lire la séquence 20 → 45 → 15 → 30 → 55. Envoyer G1 en B3, lire le compteur du HUD et celui de B4, récupérer B4 puis B5, et envoyer G2 en dernier. Le deuxième ordre déclenche la fin directe. En cas de perte en route, conserver le relevé de l’échec et rejouer pour observer la séquence complète au cours d’une seule partie.

**Partie B · nuit entière.** Démarrer une autre partie sans envoyer de groupe. Observer les changements de statut, laisser courir le chrono jusqu’à 300 s et relever l’aube et le bilan à zéro sorti. Si une fin anticipée survient, consigner son heure et son libellé. Refaire le contrôle avec les leviers d’isolement si nécessaire et noter les portes et leurs heures de verrouillage. Le contrôle de l’aube exige un chrono arrivé à zéro.

| Partie · point à saisir | Temps depuis « Commencer » | Zone du joueur | Valeur ou état observé | Message exact | Capture |
|---|---|---|---|---|---|
| A · Départ | 0:00 | B1 | ____ | ____ | ____ |
| A · Batterie B2 | ____ | B2 | Réserve ____ → ____ | ____ | ____ |
| A · Paiement et ouverture | ____ | B3 | Réserve ____ → ____ | ____ | ____ |
| A · Ordre G1 et total 2 | ____ | B3 | HUD ____ | ____ | ____ |
| A · Compteur physique à 2 | ____ | B4 | Compteur ____ | ____ | ____ |
| A · Batterie B4 (+15) | ____ | B4 | Réserve ____ → ____ · disparition et son ____ | ____ | ____ |
| A · Batterie B5 (+25) | ____ | B5 | Réserve ____ → ____ · disparition et son ____ | ____ | ____ |
| A · Ordre G2 et total 5 | ____ | B5 | HUD ____ · chrono avant l’ordre ____ | ____ | ____ |
| A · Fin directe | ____ | B5 → bilan | Sortis ____ · aile ____ · perdus ____ | ____ | ____ |
| B · Perte de G1, si observée | ____ | ____ | État G1 ____ | ____ | ____ |
| B · Perte de G2, si observée | ____ | ____ | État G2 ____ | ____ | ____ |
| B · Aube ou fin anticipée | ____ | ____ | Chrono ____ · sortis ____ · aile ____ · perdus ____ | ____ | ____ |
| B · Rejouer | Nouveau 0:00 | B1 | Énergie ____ · compteur ____ · sas ____ | ____ | ____ |
