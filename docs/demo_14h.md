# LOCKDOWN.EXE · Démo de 14 h

## À dire en ouvrant le jeu

« Je suis le technicien de cette aile. Cinq personnes attendent dans deux zones. Je peux ralentir l’infection avec les leviers, puis donner l’ordre d’évacuer quand le sas B4 ouvre. Chaque action consomme une partie de ma réserve d’énergie. »

## Partie guidée en deux minutes

| Moment | Action et résultat à montrer |
|---|---|
| Avant le chrono | Choisir **Jouer**, lire les consignes, puis cliquer sur **Commencer (partie guidée, conseillé)**. Marcher avec **ZQSD** ou les flèches. Pour agir, placer le réticule sur l’objet et appuyer sur **E**. |
| Départ en B1 | Faire demi-tour. Viser le levier **B1–B5** et isoler le conduit vers G2. Montrer le mouvement du levier, le son de confirmation et la baisse d’énergie. B2–B3 est déjà verrouillée au début du départ guidé. |
| Montrer le déplacement | Face à l’écran mural de départ, la **porte B1–B2** est à droite. Franchir le cadre éclairé vers B2, puis montrer le levier **B2–B3**. Laisser B1–B2 ouverte pour le retour. Si B2–B3 est verrouillée, rester côté B2 et montrer son voyant. |
| 45 s · B4 ouvre | Suivre **RADIOS · B1**, revenir au bureau et viser le talkie **G1** ou **G2**. Appuyer sur **E** pendant que le groupe attend. Si le groupe refuse, lire le motif et réessayer au prochain pas. |
| Après un ordre | Montrer la ligne du groupe dans le HUD. Si les passages sont libres et que la nuit continue, repartir de B1 vers B2, entrer en B3, puis tourner à droite vers le sas B4. Les radios restent au bureau, les groupes se rendent à B4. |
| Bilan | Lire **À B4**, **Dans l’aile** et **Perdus**. La somme est de cinq. Les pertes restent possibles selon la propagation, les verrous et les ordres. **Rejouer** relance la nuit. |

Les touches **1 / 2 / 3** servent aux réponses pendant un appel radio. Les trois signaux et le choix du serveur forment une fin supplémentaire. Pour la première démonstration, donner un ordre à un groupe et montrer son résultat au bilan.

**Circulation** — B1 → B2 → B3 → B4 → B5 → B6 par les portes. B1–B5 et B3–B6 sont des conduits dans les murs. Si B1–B2 a été verrouillée, attendre sa réouverture. Un verrou tient 25 secondes.

## Montage visuel pour le candidat Windows

Dans `L_Night1_3D`, après relevé des seuils réels dans l’Outliner, utiliser des éléments déjà importés. Prendre les [repères de placement](placements_salle_3D.csv) comme points de départ.

| Vue | Éléments à monter ou contrôler | Essai à 1280 × 720 |
|---|---|---|
| B1, côté porte vers B2 | Plaque fixe **B2 · PASSAGE** au-dessus ou sur le montant fixe, vers le joueur. Éclairer le cadre avec un luminaire du Megakit. | Depuis le milieu de B1, lire et franchir le passage à hauteur de regard. Le panneau reste visible en départ libre. |
| B2, face au retour | Contrôler la plaque **RADIOS · B1** à hauteur de regard et le message de porte verrouillée. Garder le panneau et la flèche hors du débattement du vantail. | Porte ouverte, suivre la plaque jusqu’aux deux radios. Porte verrouillée, lire le motif et retrouver le trajet après expiration. |
| B3, vers B4 | Plaque fixe **B4 · SAS D’ÉVACUATION**. Orienter `Prop_Light_Wide` ou une lumière locale chaude vers le seuil et la zone d’attente, avec des repères statiques. | Lire le nom avant l’ouverture, entendre le son existant à 45 s et constater l’ouverture du sas. Franchir dès que la collision de la porte le permet. |

**Blueprints** — Les plaques et les maillages des luminaires sont des éléments de niveau fixes, avec la collision désactivée et la réponse au canal de visée réglée sur Ignore. Régler les lumières d’accent ajoutées sur `Movable` pour vérifier leur effet sans reconstruction de l’éclairage statique. Aucun état ni événement supplémentaire pour ces éléments. Pour la signalisation dynamique existante, reprendre `BP_GuideMarker` et les notifications du GameState. Montage d’un repère via `BeginPlay` → `Bind Event` au dispatcher existant → rafraîchissement immédiat avec l’état courant → actualiser la visibilité au changement → délier à `EndPlay`. Conserver les sons de la porte et de l’interface déjà déclenchés par le jeu. Tester **E** sur chaque levier et talkie à proximité du nouveau décor.

**Chariot B4, si un paquet jouable est déjà disponible** — Source `lockdownAssetsFinal/04_Evacuation/hospital_trolley.glb`. Le fichier local contient un mesh et trois images intégrées. Le placer contre un mur côté B4, de façon à laisser libres les deux seuils, les cinq places prévues et les trajectoires depuis B3 et B5. Désactiver la collision du chariot décoratif et contrôler le franchissement des deux sas. Vérifier échelle et matériaux après réouverture de la carte. Ajouter le crédit « Hospital Trolley » par creative_beast, CC BY 4.0, avec la source et la mention des éventuelles modifications. Rejouer l’ouverture et le trajet des groupes après montage. [Fiche du modèle](https://sketchfab.com/3d-models/hospital-trolley-6fa14ba57e324d288b5a42632f19d97f)

## Contrôles de livraison

1. Dans le dossier Windows complet du candidat, ouvrir `LockdownExe.exe` et suivre le parcours guidé depuis le menu.
2. Vérifier le déplacement B1 → B2 → B1, le retour aux radios, l’ouverture de B4, un ordre accepté et le bilan. Garder le commit et le chemin exact du paquet qui a passé ce contrôle.
3. Rejouer une fois pour vérifier que le chrono, l’énergie et les deux groupes repartent à zéro progression. Pour remettre le jeu, transmettre le dossier Windows complet.
