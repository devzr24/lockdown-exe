# LOCKDOWN.EXE

Projet final de jeu vidéo réalisé avec Unreal Engine 5.8 et les Blueprints.

Vous êtes technicien dans une aile de bâtiment en quarantaine. Pendant une nuit de deux minutes, vous verrouillez des portes pour freiner l'infection, gardez de l'énergie et guidez cinq survivants par radio jusqu'à la sortie B4 avant l'aube. Un dernier choix, à l'aube, décide du sort du serveur.

Le jeu se joue à la première personne, sur écran plat, au clavier et à la souris (manette : marche et visée aux sticks, non testée de bout en bout). Aucun casque VR n'est nécessaire.

## Lancer le jeu

- **Version empaquetée** — Ouvrir `LockdownExe.exe` dans le dossier Windows, puis choisir **Jouer** et le départ guidé. Conserver le dossier Windows complet pour lancer le jeu sur un autre PC.
- **Éditeur** — Ouvrir `LockdownExe/LockdownExe.uproject` avec Unreal Engine 5.8. Pour marcher en jeu, ouvrir `L_Night1_3D` dans le dossier `Content/Maps`, puis lancer Jouer dans l’éditeur. Pour tester le menu, partir de `L_MainMenu`.
- **Mode de repli** — `L_Night1` s’ouvre par défaut dans l’éditeur et affiche l’interface de gestion fixe `WBP_Main`.

## Commandes

| Action | Touche |
|---|---|
| Marcher | Z Q S D ou flèches |
| Regarder, viser | souris |
| Agir sur l'objet visé (levier, talkie, commande de l'aube) | E ou clic gauche |
| Commencer la nuit (écran de consignes) | Entrée |
| Pause, reprise, recommencer | Échap |
| Répondre à un appel radio | 1, 2 ou 3 |

## Déroulement d'une partie

1. **Consignes.** Lire l'écran d'introduction, puis choisir le départ guidé ou le départ sans aide. Le temps démarre à la prise de poste.
2. **Contenir (0 à 45 s).** Visez un levier et appuyez sur E : la porte reste verrouillée 25 secondes et coûte 10 unités d'énergie. Un levier déjà verrouillé n'a plus d'effet. La plaque indique la porte et le temps restant.
3. **Évacuer (dès 45 s).** La sortie B4 s'ouvre. Visez un talkie (G1 ou G2) et appuyez sur E pour guider le groupe vers B4. La plaque indique la chance d'obéir, qui dépend du moral du groupe. Un refus ne coûte rien : réessayez au prochain pas. Quand un appel radio arrive, répondez avec 1, 2 ou 3 ; relayer un signal coûte 12 unités.
4. **Aube (120 s).** La nuit peut finir plus tôt une fois les deux groupes évacués ou perdus, si les trois signaux sont relayés, si la réserve ne permet plus de relayer un signal ou si les deux groupes sont perdus. Avec au moins trois signaux relayés et des survivants, un choix de 30 secondes s'ouvre :
   - **Serveur** : conserve les preuves et isole l'aile (choix par défaut sans action).
   - **B6** : rétablit le réseau et efface les preuves.
5. **Bilan.** Le titre de fin, les signaux relayés, le temps écoulé et les crédits s'affichent. Le bouton Rejouer recommence la nuit.

### Premier trajet en 3D

Depuis le poste B1, faites demi-tour et visez le levier du conduit B1–B5. Appuyez sur **E** pour freiner la propagation vers G2. Le conduit est fermé à la circulation. Pour sortir du poste, franchissez la porte **B1–B2** et laissez-la ouverte pour revenir au bureau. En départ guidé, **B2–B3** est verrouillée au début de la nuit.

À **45 s**, B4 ouvre. Revenez aux **radios en B1**, visez le talkie G1 ou G2 et appuyez sur **E** pour donner l’ordre de départ. Les groupes avancent par B3 ou B5 vers B4. Consultez leur statut à l’écran. Le bilan distingue les personnes arrivées à B4, celles encore dans l’aile et celles perdues.

Le bilan peut afficher **Évacuation**, **Évacuation manquée**, **Serveur sauvé**, **B6 sacrifié** ou **Silence radio**.

L'option **Effets réduits** du menu coupe le clignotement et les parasites sans retirer d'information.

## Écran mural

L'écran au mur de la salle affiche l'état des six zones, des groupes, le chrono, l'énergie et les signaux. Il se lit seulement : toutes les actions passent par les objets de la salle.

## Documentation

- [Document de conception](docs/GDD.md)
- [Parcours de la nuit, règles et tests (spec 09)](docs/specs/09_parcours.md)
- [Journal de développement](docs/journal.md)
- [Crédits des assets](docs/credits_assets.md)
- [Outils de création et de test](tools/README.md)

## Crédits

Modèles 3D sous licence CC BY 4.0 : *CRT Monitor* (James.Harness), *Modular Industrial Electrical Switchboard* (readmftah517), *Sci-Fi Walkie-Talkie* (CraigG124), *CC0 - Lever* (plaggy). *Server Rack* (Full Barrel Productions, CC BY). *FREE 90s Stylized Office pack* (ilyagum, licence standard Fab). Décor : Modular SciFi MegaKit (Quaternius, CC0). Sons : Kenney (CC0). Détails et liens : [docs/credits_assets.md](docs/credits_assets.md).
