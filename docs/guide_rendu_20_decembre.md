# LOCKDOWN.EXE · Guide de production du 17 au 20 décembre 2026

**Livraison dimanche 20 décembre à 22 h, version prête à 18 h.** Chaque soir, lancer une partie depuis son point d’entrée normal, aller jusqu’au bilan et rejouer. Garder une copie du dernier build qui passe ce parcours. Les durées ci-dessous sont des estimations de travail actif, avec le temps de compilation, de recette et d’empaquetage à prévoir en plus.

## Point de départ

Ouvrir `LockdownExe/LockdownExe.uproject`. Le niveau de travail est `/Game/Maps/L_Night1_3D`. Le mode A se vérifie dans `/Game/Maps/L_Night1`. Le [storyboard](../lockdown_storyboard.html) guide le cadrage et la lumière. La [spec 09](specs/09_parcours.md) fixe les règles et ses dix tests servent de recette. À trois relais avec au moins un survivant, **l’absence de choix pendant 30 s donne « Serveur sauvé »**. Le dernier panneau du storyboard indique encore « Évacuation » dans ce cas. Afficher « Sauvegarde automatique des preuves dans N s » au moment du choix.

Le CSV contient déjà 120 s de nuit, 30 s de choix, B4 à 45 s et un verrou de 25 s (20 s avant l'audit du 18/12). Le disjoncteur a été retiré du niveau le 18/12. Vérifier séparément la structure et la table compilée dans Unreal. Les widgets Intro, Main3D et End, la carte 3D, les Blueprints du levier, du talkie, de l’écran et du disjoncteur existent sur disque. Leur comportement reste à valider dans le jeu. L’inspection a également retrouvé les modèles de levier, talkie, tableau électrique et CRT dans le projet.

## Jeudi 17 · Fondations · environ 3 h 50 + essai

1. **15 min — Données.** Dans `/Game/Data/S_Balance`, vérifier ou ajouter le champ entier `DawnChoiceSeconds`. Compiler, puis réimporter [DT_Balance.csv](../data/DT_Balance.csv) dans `/Game/Data/DT_Balance`. Ouvrir la ligne Night1 et lire 120, 30, 45, 20. Vérifier aussi 12 unités par relais et 3 relais requis.
2. **1 h 05 — État.** Créer `E_NightPhase` et `E_FinalChoice` avec les valeurs du §5. Dans `GS_Lockdown`, ajouter phase, objectif, choix ouvert, temps de choix et choix final. Réutiliser `RelayCount` pour les signaux. Initialiser au briefing et lier les écrans à `OnPhaseChanged` et `OnStateChanged`.
3. **1 h — Phases.** `GM_Lockdown.SetPhase` écrit l’état puis notifie les abonnés. `BeginShift` déclenche Contenir après les consignes. `ExpireExitDoor` ouvre B4 et déclenche Évacuer. Tester le briefing immobile, puis relever le temps d’ouverture dans le journal et à l’écran.
4. **1 h — Disjoncteur et refus.** En mode B, empêcher `BP_Breaker` d’activer la consommation des six caméras. Le tester avec une énergie stable pendant 20 s sans autre action. Conserver le refus légitime à énergie insuffisante. Porter la limite d’affichage du motif de 34 à 60 caractères ou afficher le motif court correspondant. Refaire l’essai en mode A.
5. **30 min — Test local.** Adapter `story_test.py` à `ExitOpenSeconds + 2` et aux valeurs de Night1. Ce script n’a pas été retrouvé dans le dépôt ni dans le dossier temporaire inspecté. Reprendre la copie de travail si disponible. Sinon exécuter en PIE les scénarios à probabilité de propagation 0 puis 1, consigner le test manuel et rétablir la valeur normale de 0,1. Garder la restauration du test automatisé dans la liste de recette.

**Sortie du jour.** Vérifier démarrage → B4 à 45 s → bilan → rejouer. Consigner carte, mode, résultat et erreur éventuelle dans [le journal](journal.md), puis sélectionner les changements validés pour le commit sur dev.

## Vendredi 18 · Règles et parcours jouable · environ 7 h 30 + essai

1. **1 h 30 — Aube et fin.** Après une modification de statut de groupe, appeler `CheckEarlyEnd`. Tant qu’un groupe est Alive ou Moving, continuer jusqu’à l’échéance. Si tous sont Dead, terminer immédiatement par Silence radio. Si tous ont été résolus avec des évacués, passer immédiatement à Dawn. Arrêter les minuteurs de la nuit à l’aube. Protéger Dawn et Finish contre un deuxième passage au même instant.
2. **1 h — Radio.** Suivre le chemin existant de la réponse Relais jusque dans `GM_Lockdown`. Assurer exactement un débit de 12 et un incrément de compteur par réponse acceptée. Si la réserve manque, garder l’appel ouvert et afficher le motif. Tester à 11 puis à 12 unités. Pendant un appel, 1/2/3 répondent. Hors appel, transmission maintenue + 1/2 guide G1/G2. Afficher le moral du groupe et confirmer l’ordre. Voir [la spec radio](specs/03_radio.md).
3. **1 h 30 — Choix.** Sous le seuil avec survivants, terminer par Évacuation. Au seuil, préparer ChoiceOpen et ChoiceRemaining avant de notifier les objets. `TickChoice` utilise un timer de 1 s. À zéro, demander Preserve. Le premier choix valide ferme le choix, annule son timer et détermine la fin. Tester un double appui et une pression hors phase. Le total de survivants reste celui de l’aube.
4. **3 h — Salle.** Garder à l’écran objectif, temps, réticule, invite contextuelle et sous-titres. Dans `BP_WallScreen`, présenter B1–B6, G1/G2, chrono, énergie et signaux sur le CRT. Retirer les commandes de gestion du mode B. Utiliser dès aujourd’hui deux volumes interactifs étiquetés pour atteindre physiquement les deux fins.
5. **30 min — Briefing.** Adapter `WBP_Intro` en quatre lignes. Expliquer les cinq personnes à sortir par B4, le levier, la transmission et les réponses aux appels. Entrée démarre la nuit. Vérifier la commande équivalente à la manette.

**Sortie du jour.** Parcourir une nuit en 3D avec le talkie et les deux commandes provisoires. Tester choix manuel, expiration et refus hors phase (§10, tests 3–6). Vérifier qu’une personne peut effectivement recevoir et relayer trois appels avant l’aube anticipée. Conserver un build jouable et commiter.

## Samedi 19 · Objets, ambiance et gel · environ 8 h 15 + compilation

| Durée | Travail dans Unreal | Critère de sortie |
|---|---|---|
| 2 h | Habiller `BP_ServerRack` avec le Server Rack téléchargé, à gauche. Monter `BP_B6Breaker` à droite avec le Switchboard existant. Le disjoncteur général et le choix B6 ont des noms distincts. | À l’aube, le joueur peut lire « preuves conservées, aile isolée » et « réseau rétabli, preuves effacées » avant de confirmer. Les deux commandes produisent la bonne fin. |
| 45 min | Sur chaque `BP_DoorLever`, reporter la vraie paire de zones du GameMode sur une plaque de 14 cm minimum et sur le plan. Associer lampe rouge et texte VERROUILLÉ. | À 4 m, en 720p, un testeur associe le levier à la bonne porte. L’énergie baisse une seule fois. |
| 2 h | Appliquer le tableau visuel et sonore du §9. Réutiliser les sons Doors, UI, Alarms et Ambience sous `/Game/LOCKDOWN/Audio`. B4 coulisse avec `SW_Door_Open`, appel avec DEL et `SW_Radio_Static`, relais avec compteur et `SW_Sys_PowerUp`, aube avec blanc chaud et 1 s de silence. | Entendre les quatre événements même dos au poste. Tester aussi l’alerte à 10 s, les 2 dernières secondes du verrou, la perte d’un groupe et les quatre bilans. ReduceEffects préserve toutes les informations. |
| 1 h | Adapter `WBP_End` aux quatre issues avec survivants, signaux, durée, crédits et Rejouer. Mettre à jour [les crédits](credits_assets.md) à partir de l’inventaire et des notices des assets effectivement intégrés. | Chaque bilan affiche les valeurs de la partie. Rejouer remet compteurs et timers à zéro. |
| 1 h 30 | Pause Échap avec reprise, recommencement et sortie. Vérifier menu principal, Options, volume, manette et carte cuite. Configurer le démarrage pour que Jouer atteigne `L_Night1_3D` après le menu et le briefing. Examiner le diff local du .uproject avant le build. | Sur le .exe, Échap gèle également le délai final. Quitter fonctionne depuis le menu. |
| 1 h | Faire trois parties complètes, dont une à énergie basse et une avec trois relais. Essayer clavier/souris et manette. | Noter les blocages reproductibles. Construire et conserver un premier paquet Windows avant le gel des fonctionnalités. |

## Direction visuelle et import des 14 téléchargements

Sources locales dans `C:\Users\6336749\Desktop\lockdownAssetsFinal`. [Inventaire avec les sources](<C:/Users/6336749/Desktop/lockdownAssetsFinal/Inventaire.csv>). Les identifiants B1 à B6 du jeu restent ceux de la simulation. Les noms de dossiers de collecte indiquent où trouver les ressources.

| Priorité | Source et emplacement | Usage et contrôle |
|---|---|---|
| Essentiel | Déjà intégrés sous `/Game/LOCKDOWN` : `VR/Meshes/cc0_-_lever`, `Environment/Props/Walkie`, `Switchboard` et `Crt` sous `Environment/Props`, `Fonts/F_ShareTechMono` | Réutiliser les modèles sur les acteurs existants. Étiquettes en Share Tech Mono, confirmation vert phosphore #3CFF8A, alerte jaune, infection rouge. Tester portée de visée, collisions, contraste et prise en main. |
| Essentiel | **Server Rack** · `06_Servers/server_rack.glb` | Importer la baie comme mesh statique, vérifier échelle et textures, l’affecter au BP du choix gauche. Une baie provisoire conserve le parcours si l’import dépasse le créneau. |
| Décor principal | **Post Soviet Hospital Corridor** · `01_Reception/CouloirFab` | Ouvrir Environment_Corridor et choisir un module de mur, une porte ou un luminaire visible depuis B1. Dans le navigateur de contenu du pack, migrer les éléments retenus et leurs dépendances vers `LockdownExe/Content`. Habiller le passage vers B4. Vérifier pivot, collisions et éclairage dans L_Night1_3D. |
| Décor secondaire | **Warning Signs**, **Grime and Damage Decal — Leak 01** · `02_Infection`. **Hospital Trolley** · `04_Evacuation` | Extraire les archives hors dépôt, poser une pancarte et une fuite près de la zone contaminée. Placer le chariot sur le côté de B4, puis tester le passage et l’ouverture de la porte. |
| Si visible depuis le poste | **Steel Frame Shelves 01**, **Filing cabinet — green** · `05_Archives` | Une étagère et un classeur suffisent pour identifier les archives derrière une vitre ou sur une caméra. |
| Après validation du parcours | **Pine Tree 01**, **Modular Chainlink Fence**, **Asphalt 01**, **Concrete Wall 001**, **Eltis intercom**, **Rain** · `00_Exterior` | Un seul cadrage extérieur hors chrono pour le menu. Clôture devant les pins, asphalte humide, interphone au seuil en béton. Rain est une image à superposer dans ce plan. Un fond pris dans B1 permet de livrer le menu dès le premier jour. |
| Facultatif | **Niagara Examples Pack** · `07_VFX/NiagaraFab` | Essayer GalleryLevel dans le projet du pack. Si le rendu et le temps le permettent, migrer un seul effet discret au seuil infecté, tester son coût et sa désactivation avec ReduceEffects. |

Après chaque import, sauvegarder, rouvrir le niveau et contrôler les textures dans l’éditeur puis dans le build. Reporter pour chaque ressource livrée le titre, le créateur, la source, la licence indiquée et les modifications. Garder l’inventaire complet sur le Bureau. Importer seulement les éléments visibles dans la version de rendu.

**Génération d’assets.** Aucun modèle 3D supplémentaire n’est nécessaire au parcours prévu. Produire les plaques de porte, le plan mural et les deux étiquettes finales avec du texte natif ou du vectoriel pour contrôler les identifiants. Pour une inspiration originale facultative, reprendre du couloir ses proportions et ses matériaux usés, puis écrire un brief de texture : « plaque en tôle peinte gris béton, vue de face, usure légère aux coins, centre uni, éclairage neutre, sans texte ni logo ». Ajouter les vrais libellés dans Unreal. Si le temps manque, garder les plaques unies et consacrer le créneau à une partie test en 720p.

## Dimanche 20 · Recette et rendu

| Heure | Action | Preuve à conserver |
|---|---|---|
| Matin | 2 ou 3 nouveaux joueurs, deux parties chacun, sans explication pendant la partie. Observer premier levier, premier ordre radio, compréhension du coût et choix à l’aube. | Pour chaque blocage, heure de jeu, action tentée, résultat et répétition sur plusieurs joueurs. |
| Fin de matinée | Corriger les deux blocages qui empêchent le plus souvent de comprendre ou terminer. | Rejouer chaque reproduction avant puis après le correctif. |
| 14 h | Passer les dix tests du §10, story_test P=0/1 et le mode A. Refaire Silence radio, Évacuation, Serveur sauvé et B6 sacrifié, y compris une aube anticipée. | Tableau résultat attendu, observé, réussi/échoué et nom du build. Identifier explicitement toute vérification manuelle de remplacement. |
| 15–17 h | Empaqueter Windows depuis une copie propre de la révision validée. Vérifier que le paquet contient menu, carte 3D et dépendances des meshes. Lancer le .exe hors éditeur, jouer une nuit avec son, ouvrir Échap, rejouer puis quitter. | Archive du paquet complet, identifiant du commit et journal de packaging. Extraire l’archive dans un autre dossier et lancer cet exemplaire. |
| 17–18 h | Finaliser README (lancement, commandes clavier et manette), journal, crédits, capture de B1 et courte vidéo montrant levier, radio, B4 et bilan. | Ouvrir les fichiers du rendu et vérifier la lecture de la vidéo. |
| 18–22 h | Gel total à 18 h. Réserver la marge aux pannes critiques et au dépôt final avant 22 h. | Après correction critique, refaire le test du .exe. Conserver l’archive précédente jusqu’à vérification de la livraison. |

**Gestion des changements.** Travailler sur dev, relire le diff et sélectionner les fichiers avant chaque commit. À l’inspection, dev comptait 17 commits locaux de plus que la référence locale origin/dev et plusieurs assets avaient des modifications en cours. Préserver ce travail. Garder les scripts Python locaux et la modification du .uproject hors des commits conformément à la consigne du projet. Vérifier que la copie propre fonctionne avec le descripteur versionné.
