# LOCKDOWN.EXE — Audit de jouabilité et des assets

19 décembre 2026 · Mode B · [GDD révisé](GDD.md) · [Inventaire des 253 fichiers](inventaire_assets.csv)

**La nuit peut se terminer. Le joueur risque surtout de perdre avant de comprendre où agir.** Priorité au trajet entre le premier levier et le bureau, puis à la fidélité du bilan. Aucun achat nécessaire pour cette passe.

## Ce que montre la partie

Les [deux essais enregistrés](essai_debutant.md) sur le paquet D du 18 décembre à 22 h 40 donnent deux résultats très différents. Au premier, un relais est payé, G2 est perdu à 28 s et G1 à 40 s, avant l’ouverture de B4. Au second, B1–B5 est verrouillée et le bilan affiche 3/5 sans ordre au talkie. Ce sont des essais pilotés à l’écran. Cet audit relit les captures et les fichiers, sans nouvelle partie ni écoute.

**Mise à jour après le correctif du bilan.** Le lot de 30 nuits simulées en départ guidé, propagation à 0,08 et aucune action après le départ, donne 17 pertes totales, 7 nuits avec 2 personnes encore dans l’aile, 3 avec 3 et 3 avec 5. Aucun groupe n’a atteint B4. Sur les 27 nuits avec au moins une perte, la première perte survient entre 38 et 106 s, avec une médiane de 60 s. Dans 3 nuits sur 30, une perte précède l’ouverture de B4 à 45 s. Le guidage doit aider à contenir avant l’ouverture. La prochaine mesure porte sur le temps réel pour trouver le levier et revenir aux talkies. [Sortie brute du lot](captures/sim_passif_30_depart_guide.txt)

| Moment | Problème vérifiable | Correction proposée et signe de réussite |
|---|---|---|
| [Départ](captures/essai_01_intro.jpg) | L’intro conseille deux portes. En guidé, la première est déjà payée. L’appel de 0 s concurrence la découverte de la salle. | Afficher « B2–B3 protégée · −10 · reste 90 » puis « Trouvez B1–B5 pour protéger G2 ». En libre, afficher le foyer B2. Le joueur peut expliquer sa première dépense. |
| [Salle](captures/essai_06_salle_levier_disjoncteur.jpg) | Les triangles rouges se répètent sur plusieurs murs. Une consigne parle encore de bouton à rallumer. La plaque du disjoncteur concurrence le levier. | Réserver les chevrons directionnels aux embranchements. Remplacer l’ancien texte de `BeginShift` par la consigne de phase. Identifier la commande B6 avant de retirer un élément. |
| [Verrou](captures/essai_08_levier_verrouille.jpg) | Le bras et le voyant confirment le geste. Le rouge peut aussi évoquer l’infection. Un verrou posé à 0 s expire 20 s avant B4. | Garder le bras et le bruit. Ajouter un cadenas, le temps restant et le groupe protégé. Au déverrouillage, actualiser aussi le plan. Vérifier que le second appui ne coûte rien. |
| [Ouverture de B4](captures/essai_09_couloir_sombre_B4_ouverte.jpg) | Le message est lisible devant un mur presque noir. Aucune direction de retour visible. | Baliser vers **RADIOS · BUREAU** aux intersections dans les deux sens. B4 est la destination des groupes. Le technicien doit rejoindre les talkies. |
| [Bilan](captures/essai_10_fin_evacuation_3_sur_5.jpg) | Le titre « Évacuation » et le texte sur la relève peuvent récompenser une partie sans ordre. | Afficher « À B4 », « Dans l’aile » et « Perdus » avec les effectifs. Ajouter une explication liée au résultat, par exemple « G2 a tenu. Aucun ordre de départ reçu. » uniquement si l’historique le confirme. |

## Logique à corriger en priorité

1. **Distinguer survie et évacuation.** Le [lot archivé](captures/sim_nuit_complete_fin.txt) contient une partie passive avec `surv=3`, `evac=0`, bilan « 3 survivants ». [Le simulateur](../tools/tests/n_sim.py) compte tous les statuts sauf Dead pour la survie et seulement Evacuated pour les arrivées. Contrôler les statuts du paquet actuel au bilan. Le cas est démontré dans le lot, les statuts de la capture restent inconnus. Appliquer le §7 du GDD et conserver le choix narratif sur une ligne distincte.
2. **Éviter la double consigne.** À 14 s, le HUD demande à la fois un verrou et un ordre impossible avant 45 s. À l’ouverture, supprimer le rappel initial. Réserver une ligne à l’objectif et une autre à l’appel ou au refus. Ne jamais masquer une réponse en attente avec une alerte d’énergie.
3. **Clarifier l’aube.** Le [test de fin anticipée](../tools/tests/n_early2.py) autorise la fin sous le coût d’un relais une fois les groupes résolus. Avec 2 signaux et 11 unités, une réserve de 8 suivie d’un relais pourrait encore ouvrir le choix. À tester avec deux appels restants. Si ce chemin existe, proposer « Terminer la nuit » ou laisser jouer. Sinon conclure sans attente. Vérifier la priorité de Silence radio si les deux groupes meurent avec trois signaux.
4. **Rendre les appels prévisibles.** [DT_Events](../data/DT_Events.csv) programme 0, 6, 18, 33, 48, 63, 78, 93, 108, 126, 144 et 165 s. Neuf appels sont dans la nuit normale. Garder les trois derniers en réserve, vérifier le gel de la radio pendant le choix. Le relais est en position 2 aux deux premiers appels puis 1 au troisième. Afficher « Relayer −12 · +1 signal » même si le texte narratif dit « Tracer ». Tester les touches 1 et 3, l’appel ignoré et la file à 6 s.
5. **Mesurer avant de durcir.** Deux verrous, trois relais et deux ordres acceptés coûtent 20 + 36 + 6 = 62 unités, premier verrou guidé compris. Renouveler les deux verrous porte le total à 82 hors autres dépenses. Garder 100 au départ. Le simulateur change directement la zone et appelle le GameMode. Ses résultats ne mesurent ni marche ni visée. Si le premier appel gêne encore après balisage, tester une variante de DT_Events à 12, 24 et 36 s pour les trois premiers appels, déplacer aussi le quatrième à 42 s et vérifier la collision avec B4. Garder la version de référence pour comparaison.

## Inventaire vérifié

Lecture des chemins complets de l’index de répertoires de `Lockdown-Build-D/.../LockdownExe-Windows.utoc`, comparés aux 248 fichiers .uasset et 5 cartes .umap de `LockdownExe/Content`. **166 présents, 87 absents**. Un modèle importé peut compter pour plusieurs fichiers. Les dépendances moteur et les téléchargements externes sont exclus. Le CSV donne un indice complémentaire par recherche de chemins dans les sources. Les noms numérotés peuvent partager une base. Une citation peut appartenir à une branche inactive. La présence dans le paquet ne prouve ni affichage, ni interaction, ni lecture sonore. Une absence ne justifie aucune suppression.

| Famille | Dans D / projet | Décision |
|---|---:|---|
| Megakit | 21 / 77 | Garder sols, murs, cadres et portes. Essayer `Prop_Light_Corner` aux virages, `Prop_Light_Small` aux leviers, `Prop_Light_Wide` au bureau. Vérifier l’éclairage réel et la collision de chaque modèle. |
| Office et CRT | 24 / 36 | Le bureau et son écran identifient le poste. Dégager la vue sur les deux radios. Laisser le téléphone et les dossiers en réserve pour éviter une fausse interaction. |
| Walkie | 6 / 6 | Garder les deux instances. Marquer G1 · 2 et G2 · 3 avec les mêmes symboles que sur le plan et les personnages. |
| ServerRack | 15 / 15 | À l’aube, éclairer la baie et afficher « Garder les preuves · aile isolée ». Vérifier la zone de visée. |
| Switchboard | 16 / 16 | `BP_FPPawn` cite `BP_Breaker`. La carte cite `BP_ChoiceSwitch` sans citation directe de `BP_Breaker`. Inspecter les instances et leurs textes. Garder un seul objet B6 identifiable, sans suggérer une recharge. |
| VR / levier importé | 0 / 5 | Le levier jaune visible fonctionne avec les matériaux de `BP_DoorLever`. Le modèle `cc0_-_lever` est une variante facultative. |
| UI | 16 / 22 | Réutiliser `T_Icon_Locked`, `T_Icon_Warning` et `T_Focus_Ring` sur le plan et dans la visée. Garder le texte si la couleur disparaît. |
| Audio | 16 / 17 | `SW_Amb_Joth_Control` absent. `SW_Siren` cité par le mode A. Écouter séparément alarme, parasites et appels avant d’ajouter une ambiance. |
| Personnages | 16 / 16 | Vérifier départ, marche, mort et arrivée. Faire correspondre l’effectif du bilan au groupe, indépendamment du nombre de mannequins visibles. |
| Matériaux, usure et polices | 11 / 11 | Garder les parasites hors des consignes et chiffres. Tester les effets réduits. |
| Blueprints, données et cartes | 25 / 32 | Menu, mode A et nuit 3D inclus. Deux cartes de test, un lanceur et quatre enums sans fichier distinct dans D. Conserver les sources. |

**Seul ajout graphique conseillé** si les formes existantes ne suffisent pas, une planche de marquages avec flèche, radio, silhouettes G1/G2 et identifiants B1 à B6. La tester d’abord avec textes et géométrie simples. Reporter tout achat de décor ou personnage.

## Spécification Blueprint proposée pour le guidage et le bilan

| Propriétaire | Variable | Type | Défaut |
|---|---|---|---|
| GS_Lockdown | GuidanceTarget | Name | None |
| GS_Lockdown | EvacuatedCount, InsideCount, LostCount | Integer chacun | 0 |
| PC_Lockdown | LastGuidanceTarget | Name | None |
| BP_GuideMarker, acteur proposé | Destination | Name | None, renseigné par instance |

- **Départ et transitions.** Événements `BeginShift`, changement de verrou, ouverture de B4, changement de statut ou de phase → `GM_Lockdown.UpdateGuidance` → lire phase, aide, groupes et verrous → choisir une cible → écrire le GS → dispatcher `OnStateChanged`. En guidé, B1–B5 si G2 est menacé et le passage libre, puis B2–B3 si G1 est exposé, sinon poste. Dès B4 ouverte, bureau si un groupe attend un ordre. Si tous sont en route, afficher le suivi. À l’aube, indiquer les deux commandes sans choisir pour le joueur. En libre, conserver uniquement les repères fixes et l’objectif de phase.
- **Affichage.** BeginPlay ou Construct → Bind Event à `OnStateChanged` → `Refresh` immédiat. Chaque marqueur affiche la direction préorientée correspondant à la cible. PC actualise le HUD et joue une seule confirmation au changement de cible. Utiliser `SW_Sys_PowerUp` déjà prévu à B4 sans le doubler. Refus d’ordre → `SW_UI_Denied` et motif écrit. Destruct ou EndPlay → délier. Aucun Event Tick d’interface.
- **Bilan.** Avant de figer le résultat, `GM_Lockdown.ComputeRescueTotals` → remettre les compteurs à zéro → pour chaque S_Group, Switch on E_GroupStatus → additionner Size dans Evacuated, Alive/Moving ou Dead → publier les trois valeurs dans GS → `OnStateChanged` → `WBP_End.Refresh`. Conserver les totaux pendant la décision finale. Confirmation visuelle de chaque arrivée et son bref distinct de l’alarme. Lire tous les coûts et délais dans DT_Balance.

## Recette avant livraison

1. Faire jouer trois débutants sans explication. Objectif proposé pour au moins deux personnes sur trois, atteindre B1–B5 et actionner le levier avant 20 s, puis trouver un talkie dans les 10 s suivant B4 si un groupe attend. Relever séparément temps, erreurs et décès. Refaire le trajet sans couleur et avec effets réduits.
2. Vérifier en PIE les triplets **B4 / aile / perdus** de 0/3/2, 2/3/0, 5/0/0 et 0/0/5. Leur somme doit égaler les effectifs initiaux. Tester aussi un groupe Moving à l’aube, les refus sans débit, le verrou expiré puis renouvelé et les deux départs.
3. Dans un nouveau paquet, tester les deux commandes finales, le délai sans action, pause, reprise, rejeu, son, manette et mode A. Vérifier que le rejeu ne double ni le débit ni les sons. `BP_ChoiceSwitch` local est plus récent que D. La nouvelle étiquette B6 reste à vérifier en jeu.
4. Contrôler dans l’éditeur les références de BP_Breaker et les collisions de visée. Comparer le registre du prochain paquet au CSV. Vérifier les [crédits](credits_assets.md) pour les sons Joth, la police et les textures. Le README attribue globalement les sons à Kenney. Vérifier aussi l’association moteur locale du .uproject sur un autre poste et la carte de démarrage de l’éditeur, actuellement L_Night1 dans DefaultEngine.ini.

Les modifications décrites ici concernent la conception. Aucun Blueprint, niveau, réglage de partie ou paquet Windows n’a été modifié par cet audit.
