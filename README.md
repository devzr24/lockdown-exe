# LOCKDOWN.EXE

Projet final de jeu vidéo réalisé avec Unreal Engine 5.8 et les Blueprints.

Vous êtes technicien dans une aile de bâtiment en quarantaine. Pendant une nuit de deux minutes, vous verrouillez des portes pour freiner l'infection, gardez de l'énergie et guidez cinq survivants par radio jusqu'à la sortie B4 avant l'aube. Un dernier choix, à l'aube, décide du sort du serveur.

Le jeu se joue à la première personne, sur écran plat, au clavier et à la souris (manette : marche et visée aux sticks, non testée de bout en bout). Aucun casque VR n'est nécessaire.

## Lancer le jeu

- **Version empaquetée** : lancer `LockdownExe.exe` dans le dossier du paquet Windows. Le jeu démarre sur le menu principal.
- **Éditeur** : ouvrir `LockdownExe/LockdownExe.uproject` avec Unreal Engine 5.8. La carte de départ est `L_MainMenu` ; la nuit se joue sur `L_Night1_3D`.
- **Mode de repli** : la carte `L_Night1` contient l'ancienne interface de gestion (`WBP_Main`), conservée pour comparaison.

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

1. **Consignes.** Lire l'écran d'introduction, puis appuyer sur Entrée. Le temps démarre à la prise de poste.
2. **Contenir (0 à 45 s).** Visez un levier et appuyez sur E : la porte reste verrouillée 25 secondes et coûte 10 unités d'énergie. Un levier déjà verrouillé n'a plus d'effet. La plaque indique la porte et le temps restant.
3. **Évacuer (dès 45 s).** La sortie B4 s'ouvre. Visez un talkie (G1 ou G2) et appuyez sur E pour guider le groupe vers B4. La plaque indique la chance d'obéir, qui dépend du moral du groupe. Un refus ne coûte rien : réessayez au prochain pas. Quand un appel radio arrive, répondez avec 1, 2 ou 3 ; relayer un signal coûte 12 unités.
4. **Aube (120 s, ou plus tôt si les deux groupes sont évacués ou perdus).** Avec au moins trois signaux relayés, un choix de 30 secondes s'ouvre :
   - **Serveur** : conserve les preuves et isole l'aile (choix par défaut sans action).
   - **B6** : rétablit le réseau et efface les preuves.
5. **Bilan.** Le titre de fin, les signaux relayés, le temps écoulé et les crédits s'affichent. Le bouton Rejouer recommence la nuit.

Fins possibles : **Évacuation**, **Serveur sauvé**, **B6 sacrifié**, **Silence radio** (les deux groupes sont perdus).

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
