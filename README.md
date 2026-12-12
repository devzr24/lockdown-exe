# LOCKDOWN.EXE

Projet final de jeu vidéo réalisé avec Unreal Engine 5 et les Blueprints.

Depuis un poste de contrôle, le joueur gère l’énergie, verrouille des portes et guide les survivants par radio. Il doit tenir jusqu’à l’aube pendant qu’une infection progresse dans six zones.

La partie se déroule sur une seule nuit, avec un tutoriel intégré et deux fins. Le jeu se joue entièrement dans l’interface du poste de contrôle.

## État du projet

Ouvrir [LockdownExe.uproject](LockdownExe/LockdownExe.uproject) avec Unreal Engine 5.8 et lancer **Play**. La carte `L_Night1` démarre sur le poste de contrôle.

Le temps reste arrêté pendant la lecture des consignes. **Verrouiller B2–B3 et commencer** protège l’escalier pendant 8 secondes et coûte 10 unités. **Commencer sans aide** laisse les portes ouvertes et conserve les 100 unités.

Deux personnes attendent dans l’escalier B3 (G1) et trois dans les archives B5 (G2). Garder les passages B3–B4 et B5–B4 ouverts. Dans le panneau Radio, donner immédiatement un ordre à chaque groupe pour rejoindre B4.

Le moral affiché indique la probabilité de suivre l’ordre. Un refus coûte une transmission et impose d’attendre le prochain pas avant de réessayer. La partie continue tant qu’un groupe est vivant ou évacué.

Relayer au moins trois signaux donne accès à un [choix à l’aube](docs/specs/04_nuit.md) entre préserver le serveur et le sacrifier pour reprendre le réseau. Sinon, le serveur est conservé. **Rejouer** ramène aux consignes après la conclusion ou la perte des deux groupes.

Le panneau **Radio · Appels** propose trois réponses par message. Le premier appel permet de rassurer les groupes avant de leur donner un ordre. La simulation continue pendant la lecture. Un appel reste disponible jusqu’à la réponse ou la fin de la nuit. [Règles des appels](docs/specs/03_radio.md)

Dans le terminal, saisir `etat`, `verrouiller B2 B3` ou `déverrouiller B2 B3`, puis appuyer sur **Entrée** ou cliquer sur **Exécuter**. **Échap** quitte le jeu. Cliquer sur un objet dans **Messagerie** pour lire le courriel. [Commandes et messagerie](docs/specs/03_terminal_messagerie.md)

Le plan relie six zones par sept portes. Cocher une caméra affiche le niveau d’infection de sa zone et consomme de l’énergie jusqu’à sa désactivation. Le [scénario de sauvetage](docs/specs/02_boucle.md) détaille les trajets et les essais.
