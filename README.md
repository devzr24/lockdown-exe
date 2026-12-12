# LOCKDOWN.EXE

Projet final de jeu vidéo réalisé avec Unreal Engine 5 et les Blueprints.

Depuis un poste de contrôle, le joueur gère l’énergie, verrouille des portes et guide les survivants par radio. Il doit tenir jusqu’à l’aube pendant qu’une infection progresse dans six zones.

La partie se déroule sur une seule nuit, avec un tutoriel intégré et deux fins. Le jeu se joue entièrement dans l’interface du poste de contrôle.

## État du projet

Ouvrir [LockdownExe.uproject](LockdownExe/LockdownExe.uproject) avec Unreal Engine 5.8 et lancer **Play**. La carte `L_Night1` démarre sur le poste de contrôle.

Dans le premier scénario, deux personnes attendent dans l’escalier B3. Verrouiller le couloir B2–B3, laisser la sortie B3–B4 ouverte et utiliser **Guider G1 vers B4** dans la radio. Le bouton **Rejouer** devient disponible après la perte du groupe ou à l’aube.

Le plan relie six zones par sept portes. Cocher une caméra affiche le niveau d’infection de sa zone et consomme de l’énergie jusqu’à sa désactivation. Le [scénario de sauvetage](docs/specs/02_boucle.md) détaille les trajets et les essais.
