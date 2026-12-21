# Intégrer la maquette B3 dans Exploration

Fiche de montage pour Claude Code. Référence visuelle et interactive à ouvrir à **1280 × 720** puis **920 × 518**. Le paquet **Exploration-4** est la base fonctionnelle. Les deux captures d’Exploration-3 utilisées dans la maquette fixent le cadrage de comparaison. [Maquette B3](assets_ui/maquette_b3_sas.html) · [Sas fermé](captures/exploration3_pied_04_annulation.png) · [Sas ouvert](captures/exploration3_pied_06_ouverture.png) · [Spec 19](specs/19_exploration_ui_decor.md)

## Périmètre

Intégrer en Blueprints et UMG avec le HUD d’Exploration existant. Afficher la carte centrale quand la platine manuelle est visée à portée en B3. La garder pendant le maintien. Après annulation ou ouverture, présenter le résultat dans le même cadrage tant que la platine est visée. L’objectif, la réserve, le chrono et les sauvés restent dans le HUD d’Exploration pendant la marche. Le panneau payant garde sa visée et son action propres.

Dans le jeu, le décor, le vantail et son éclairage proviennent du niveau 3D. Les PNG servent à comparer la composition. La barre d’outils de la page, son bouton « Recommencer » et son cadre extérieur appartiennent à la maquette. La touche E visible dans le jeu est un pictogramme près du réticule et le joueur interagit avec la commande existante.

## Assets à reprendre

| Élément | Source | Montage |
|---|---|---|
| IBM Plex Mono Regular | [TTF local](assets_ui/b3/IBM-Plex-Mono-Regular.ttf) · [Licence OFL](assets_ui/b3/OFL-IBM-Plex-Mono.txt) | Libellés en capitales, chiffres du HUD, statut et temps restant. Conserver la licence avec les sources. |
| Pictogramme E Kenney | [PNG local](assets_ui/b3/kenney-key-e.png) · [Licence CC0](assets_ui/b3/License-Kenney.txt) | Importer comme texture d’interface avec alpha. Garder le pictogramme blanc tel quel, autour de 30 px ou 22 px selon la largeur. |
| Titres, objectif et messages | Segoe UI dans la référence Windows | Utiliser une sans-sérif de projet au dessin proche, avec des titres semi-gras ou gras. Comparer la largeur et la hauteur des lignes aux deux tailles. Aucun fichier Segoe UI n’est fourni avec la maquette. |
| Plaque, voyant, vantail, éclairage et sons | Acteurs et assets déjà utilisés en B3 | Réutiliser l’équipement, le voyant et les sons existants. À l’ouverture, le voyant vert et le passage dégagé à gauche corroborent le message du HUD. |

## Cotes de référence

Les valeurs correspondent à la **zone de jeu**. En UMG, appliquer la mise à l’échelle une seule fois et comparer les pixels du paquet. L’axe horizontal est mesuré depuis la gauche et l’axe vertical depuis le haut.

| Élément | Ancrage | À 1280 × 720 | À 920 × 518 |
|---|---|---:|---:|
| Objectif et bloc de chiffres | Marge latérale 3,1 %, haut 4,4 % | 40 px / 32 px | 29 px / 23 px |
| Objectif | Filet à gauche, texte à 1,1 % de la largeur du viewport après le filet | Corps 21 px | Corps 15 px |
| Chiffres du HUD | À droite, trois colonnes alignées à droite, séparateurs fins | Libellés 13 px, valeurs 20 px, espacement 20 px | Libellés 9 px, valeurs 14 px, espacement 14 px |
| Carte B3 | Centre horizontal, bord haut à 39 %, largeur 35 % | Haut 281 px, largeur 448 px | Haut 202 px, largeur 322 px |
| Titre de la carte | Aligné à gauche, marge intérieure 1,8 % de la largeur du viewport | Titre 33 px, marge 23 px | Titre 24 px, marge 17 px |
| Lecture et barre de progression | Libellé à gauche, temps à droite, barre sur toute la largeur intérieure | Temps 19 px, barre 6 px | Temps 13 px, barre 5 px |
| Bandeau unique | Centré, bord inférieur à 5,4 % du bas | Marge basse 39 px, texte 17 px | Marge basse 28 px, texte 12 px |

- **Haut gauche** · Libellé « OBJECTIF », puis « Remettre le sas B4 en service » ou « Évacuer G1 et G2 ».
- **Haut droite** · « RÉSERVE » avec valeur et maximum, « AUBE » au format mm:ss, « SAUVÉS » avec le compte et « sur 5 ». La réserve 45, le départ à 04:36 et le zéro sauvé de la démo HTML représentent une situation de test. En jeu, lire les données réelles.
- **Centre** · Carte sobre, fond `#101918`, contour `#62716A` de 1 px, filet supérieur de 2 px dans la couleur d’état. Point d’état à droite. Piste de jauge `#384440`, remplissage dans la couleur d’état. Pictogramme dans le cartouche `#26352F`, contour `#536E62`. Texte `#EDF4EF`, libellés secondaires `#ABC0B7`.
- **Arrière-plan** · En cadrage B3, reproduire le dégradé vertical `#0A1113` à 100 % d’opacité jusqu’à 13 %, à 60 % à 21 %, transparent de 37 à 70 %, puis opaque à 78 %. Garder la platine, le voyant et l’ouverture visibles dans la plage centrale.
- **Bas** · Bandeau `#172521` avec filet de 2 px dans la couleur d’état. Réutiliser un seul emplacement pour le retour de la commande, puis rendre la main au flux Exploration existant. Le conseil de fouille, la radio et l’invite du levier ne doivent pas recouvrir ce retour.

## États du sas et textes

| État | Accent | Carte centrale | Jauge et invite | Bandeau |
|---|---|---|---|---|
| Prêt, fermé | Ambre `#FFCF88` | « SAS B4 » · « FERMÉ » · « Commande manuelle » | « Temps à maintenir » · 20,0 s, jauge vide · E « Maintenir » | « Maintiens E pendant 20 s pour ouvrir le sas. » |
| Maintien en cours | Ambre `#FFCF88` | « SAS B4 » · « FERMÉ » · « Commande en cours » | « Temps restant » · décompte à une décimale, jauge croissante · E « Relâcher pour annuler » | « Reste en B3 jusqu’à la fin du décompte. » |
| Annulation au relâchement | Corail `#FFAB99` | « SAS B4 » · « FERMÉ » · « Commande interrompue » | « Temps à maintenir » · retour à 20,0 s, jauge vide · E « Réessayer » | « Commande manuelle interrompue. » |
| Ouverture | Vert `#A9F5C7` | « SAS B4 » · « EN SERVICE » · « Sas ouvert » | « Temps restant » · 0,0 s, jauge pleine · E « Activé » | « Sas en service. Envoie G1 et G2 vers B4. » |

Les trois retours à comparer sont le maintien, l’annulation et l’ouverture. L’état prêt permet de commencer ou de reprendre l’essai.

## Branchements et ordre du montage

1. Le PlayerController installe le HUD existant. Dans `WBP_Hud`, au Construct, lier le dispatcher `GS_Lockdown.OnStateChanged`, puis effectuer un premier `Refresh`. Délier au Destruct. Utiliser `ExploActive` (booléen, faux par défaut) pour sélectionner la présentation Exploration et conserver la branche classique.
2. Reprendre la visée et l’entrée E du jeu. L’appui sur la platine manuelle passe par `GM_Lockdown.BeginManualExit`. Le relâchement appelle `CancelManualExit` uniquement pour un maintien actif. Un départ hors des conditions admises par le GameMode annule via la logique existante. Les répétitions de l’appui clavier ne doivent ni redémarrer ni annuler le maintien.
3. Au rafraîchissement, lire `ExitPowered` (booléen), `ManualExitRemaining` (réel), `Energy`, `Remaining` et `ArrivedCount`, puis appliquer le rendu. Priorité à `ExitPowered` pour l’état ouvert, y compris quand le temps restant vaut zéro. Ensuite, un temps positif indique le maintien. À zéro, distinguer le retour d’annulation du repos grâce au retour d’action du GameMode. Le retour d’annulation suit la durée du message d’interaction existant, puis la carte revient à « Commande manuelle » si elle est toujours visée.
4. Calculer le ratio d’affichage avec `Clamp(1 − ManualExitRemaining / ManualExitSeconds, 0, 1)` quand la durée est positive. `ManualExitSeconds` vient de la ligne active de `DT_Balance` (20 s en Exploration). Le décompte à une décimale peut avancer par pas de 0,5 s au rythme de `ManualTick`. Utiliser le dispatcher existant, sans Event Tick d’interface ni second minuteur de gameplay.
5. `PowerExit` ouvre le vantail et met à jour le GameState. La commande manuelle laisse la réserve intacte. Réutiliser le son de mise sous tension et le mouvement d’ouverture déjà déclenchés par le jeu. Le widget se contente de changer la couleur, la jauge, le bandeau et l’objectif à réception du nouvel état.

## Recette sur le prochain paquet

- En Exploration, rejoindre B3 à pied et viser la platine basse. Capturer **1280 × 720** et **environ 920 × 518** avec les mêmes ancrages, depuis le même cadrage. Vérifier les trois valeurs du HUD, la taille du pictogramme et l’absence de texte coupé.
- Sur **chaque largeur**, capturer un maintien en cours, une annulation et une ouverture. Relâcher E vers 2,5 s. La jauge revient à zéro, le sas reste fermé, la réserve reste identique. Reprendre et vérifier que le compteur repart à 20,0 s.
- Garder E enfoncée jusqu’à 20 s. Relever le sas fermé avant la fin et ouvert pendant que E est encore enfoncée. Relâcher, franchir B4 à pied et vérifier que la réserve est identique et que l’objectif a changé. Vérifier aussi l’annulation en quittant la zone de la commande selon la règle existante.
- Viser séparément la platine payante et le levier B3–B6. Vérifier que chacun conserve son action et son invite et que la carte manuelle ne s’affiche pas pour eux.
- Enchaîner G1 puis G2. Vérifier 2 puis 5 sauvés et l’affichage direct du bilan Exploration-4. Vérifier en `Night1` le mur utilisable, le menu, la pause et la reprise.

Retour attendu dans la coordination. Joindre les six captures, indiquer la taille réelle de la zone de jeu et signaler les écarts résiduels entre UMG et la maquette.
