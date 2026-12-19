# Jugement argumenté de LOCKDOWN.EXE

Rédigé le 18 décembre 2026 (branche `dev`), à lire avant le gel de dimanche 20 décembre à 18 h. Ce document sépare toujours deux choses :

- **[Mesuré]** : une valeur lue dans un fichier, une capture d'écran, un résultat de simulation ou de test. On peut la vérifier.
- **[Jugé]** : mon avis, fondé sur ces mesures mais pas démontré. Un autre lecteur peut en juger autrement.

Les notes sont sur 5 et supposent un projet de fin de formation réalisé en quelques jours, pas un jeu commercial. Elles ne sont **pas** des résultats d'un test avec des joueurs : il n'y en a eu aucun (voir section 7).

## Mots employés (définis une fois)

- **PIE** (*Play In Editor*) : lancer le jeu à l'intérieur de l'éditeur Unreal, sans passer par l'exécutable. Les tests automatiques du projet se font ainsi.
- **Simulation** : un script (`tools/tests/n_sim.py`) qui joue des nuits entières en PIE, très vite, en appliquant les vrais règles du GameMode (le Blueprint qui décide). Il joue selon des « politiques » fixes (par exemple : « verrouiller B2-B3 et B1-B5, puis relayer les appels »). Un humain ne joue pas exactement ainsi (voir limites en 1.3).
- **Exe** : le jeu empaqueté (`LockdownExe.exe`, dossier `Lockdown-Build-D`), tel que le recevra le correcteur.
- **Juice** : les petits retours visuels et sonores qui rendent une action satisfaisante ou lisible (un clic, une lumière qui change, un son).
- **Signal** : un appel radio auquel on répond « Relais » (coût 12 unités d'énergie). Trois signaux ouvrent le choix de l'aube.
- **MDA** : grille d'analyse (Mécaniques, Dynamiques, Esthétique), expliquée en section 6.

---

## 1. Le jeu est-il jouable ?

### 1.1 Réponse courte

**Oui, il est jouable de bout en bout, mais il n'est pas encore jouable *par un inconnu sans aide*, et cette seconde affirmation n'est pas vérifiée.**

- **[Mesuré]** Quatre nuits ont été jouées dans l'exe avec clavier et souris (`docs/audit_nuit_complete.md`). Le joueur a atteint un talkie, donné des ordres à G1 et G2, répondu à un appel (touche 2 : énergie 90 → 78, signaux 1/3, `docs/captures/touches_123_corrige.jpg`) et lu trois bilans : Silence radio ×2 et Évacuation (`nuit_silence_passif.jpg`, `nuit_bilan_evacuation.jpg`). Aucun plantage n'est noté.
- **[Mesuré]** Le jeu *se gagne* : en simulation, avec le bon plan (verrouiller B2-B3 et B1-B5, relayer trois appels, ordonner dès 46 s), 5 survivants sur 5 dans toutes les parties du lot final (verrou 25 s, 12 parties sur 12, 3 signaux, 14 à 34 unités d'énergie restantes, `n_sim_h25.txt`).
- **[Mesuré]** Il se perd facilement sans le bon plan : nuit passive (aucune action) = 0 survivant sur 2 parties simulées (G1 mort à 32 s et 54 s) et Silence radio à 66 s et 72 s dans l'exe.

### 1.2 Pour qui ?

**[Jugé]**

| Joueur | Verdict |
|---|---|
| Le correcteur qui lit l'écran de consignes en entier | Jouable. La consigne donne maintenant la solution (« fermez d'abord B2-B3 et B1-B5 »). |
| Quelqu'un qui saute les consignes (Entrée tout de suite) | Il perdra probablement : rien d'autre dans la salle ne dit quelles portes fermer. |
| Joueur de jeux d'horreur / gestion | À l'aise avec la visée et la marche ; la difficulté est faible une fois la solution connue. |
| Joueur à la manette | **Non évalué** : README dit « non testée de bout en bout ». |
| Joueur en VR | **Hors périmètre** : aucun casque, jamais testé (GDD §5). |

### 1.3 Réserves

1. **Aucun test humain.** Les simulations ne visent pas, ne marchent pas et ne se trompent pas. Le script appelle directement les fonctions du GameMode (verrou, ordre, réponse radio) aux bons instants. Un humain perd du temps à viser un levier, peut se tromper de talkie, et lit lentement. La simulation donne donc une **borne haute** de réussite, pas une prévision.
2. **L'échantillon est petit.** 6 parties par politique. Zéro échec sur 12 n'établit pas « 0 % d'échec » : avec la règle dite « des trois » (zéro échec sur n essais autorise un taux d'échec jusqu'à environ 3/n), on peut seulement dire que l'échec reste probablement sous 25 %. Preuve de la variabilité : avec le verrou à 20 s, la même politique a donné 6/6 dans une série et 5/6 dans une autre (une défaite, G1 mort à 52 s, `n_sim_h20.txt`).
3. **Les captures viennent d'un exe antérieur au dernier changement** (fin anticipée, section 3.4). D'après les horodatages, la dernière capture de l'exe date de 21 h 19, le script de modification `n_early.py` a tourné après (≈ 21 h 22) et `GM_Lockdown.uasset` est modifié mais non commité (`git status`). L'exe que j'ai vu en capture **ne contient donc pas** ce changement. Je ne l'ai pas relancé (consigne de cette tâche).

---

## 2. Son identité

### 2.1 Le fantasme du joueur

**[Jugé]** Être **le technicien de nuit** seul devant un mur d'écrans, qui n'a que des portes, une réserve d'énergie et une radio pour décider qui vit. Le joueur ne combat pas : il *arbitre*. C'est un fantasme clair et peu courant dans un jeu à la première personne, où l'on attend plutôt une arme.

### 2.2 La promesse : « Tu ne peux pas tout fermer »

La spec 09 (§1) pose : « chaque porte verrouillée protège un groupe et en condamne un autre ».

- **[Mesuré]** Le budget est de 100 unités d'énergie ; un verrou coûte 10 u et dure 25 s (`DT_Balance` : `StartEnergy` 100, `DoorEnergyCost` 10, `DoorHoldSeconds` 25) ; un relais radio coûte 12 u (`RelayCost`).
- **[Mesuré]** Avec deux verrous bien choisis, on sauve les cinq personnes et il reste 26 u dans la plupart des parties (`n_sim_h25.txt`). Il n'y a donc **pas de vrai sacrifice** : on ne « condamne » personne en fermant B1-B5.
- **[Jugé]** La promesse est **tenue comme une énigme** (il faut trouver *quelles* portes), pas comme un **dilemme** (choisir qui perdre). Une fois la solution lue dans l'intro, l'écran ne propose plus de choix douloureux. Le thème dit « tu ne peux pas tout fermer » ; les chiffres disent « ferme ces deux-là et tout va bien ». C'est le point le plus important de cohérence entre thème et mécanique.
- **[Mesuré]** Même constat pour le choix de l'aube : le texte affiché dit « Le nombre de survivants ne change pas » (spec 09 §2). Aucun des deux choix ne coûte quelque chose au joueur ; c'est un choix de sens, pas de risque.

### 2.3 Originalité

**[Jugé]** Modérée. L'idée d'un poste de surveillance où l'on guide des gens par radio existe dans d'autres jeux ; ce qui est propre ici est de la faire **physique** : le mur d'écrans est en lecture seule, on agit en marchant jusqu'aux leviers et en visant les talkies (spec 09 §1, README). Ce choix de « tout passe par un objet de la salle » est le plus identifiable du projet.

### 2.4 Cohérence thème / mécaniques / interface

| Élément | Verdict [Jugé] | Preuve |
|---|---|---|
| Thème sobre, tension lente | Cohérent | Textes courts, couleurs sombres, lumières rouges quand l'infection monte (`nuit_talkie_chance.jpg`). |
| Interface qui se dégrade avec l'infection (GDD) | Prévue, **non vue en jeu par moi** | `MPC_Corruption` existe dans les docs ; je n'ai pas de capture d'un palier de corruption. |
| Mur en lecture seule + objets physiques | Cohérent avec « technicien dans l'aile » | Spec 09 §1 ; `hud_corrige.jpg` montre le mur sans bouton. |
| Direction artistique | **Mélangée** | La salle est un bureau « années 90 » avec cactus et écran CRT (pack Fab), dans un décor industriel science-fiction (Modular SciFi MegaKit) : visible sur `nuit_plaque_talkie_haute.jpg`. Le tout fonctionne, mais le ton « sérieux » du texte contraste avec le cactus. |
| GDD à jour | **Non** | Le GDD §2 dit une nuit de 180 s ; `DT_Balance` donne 120 s. Le GDD décrit encore terminal et courriels, retirés du parcours mode B (spec 09 §2). `docs/guide_rendu_20_decembre.md` cite encore un verrou de 20 s (devenu 25 s). |

---

## 3. Le parcours

### 3.1 Phase 1 : Contenir (0 à 45 s)

- **[Mesuré]** Le joueur apparaît en B1. L'infection part de B2. Il doit viser un levier et appuyer sur E : la porte reste verrouillée 25 s pour 10 u.
- **[Mesuré]** La consigne de l'écran d'accueil, en vrai (`nuit_intro_corrigee.jpg`) : « Visez un levier : E verrouille sa porte 25 s et coûte 10 d'énergie. L'infection part de B2 : fermez d'abord B2-B3 et B1-B5. »
- **[Mesuré]** En bas de l'écran pendant la nuit : « Visez un levier · E pour verrouiller (10 u) » et « AUBE DANS 118 s » (`hud_corrige.jpg`).
- **[Mesuré]** Sans verrou, G2 était « perdu » à 48 s dans l'exe, avant même l'ouverture de B4 (audit nuit complète, G1).
- **[Jugé]** Phase tendue et lisible *si* on a lu la consigne. Elle est courte : 45 s pour traverser l'aile, trouver deux leviers et les actionner (marche à 400 cm/s, zones de 12 m de côté : < 10 s pour traverser l'aile, d'après `audit_jouabilite.md`).
- **[Mesuré]** À réfléchir : un verrou dure 25 s, la phase dure 45 s. Il faut donc **reverrouiller** les deux portes vers 25 s. L'intro ne le dit pas explicitement.

### 3.2 Phase 2 : Évacuer (45 s à 120 s)

- **[Mesuré]** À 45 s, B4 s'ouvre (`ExitOpenSeconds` 45) avec le son `SW_Sys_PowerUp` et l'objectif « B4 ouverte : guidez G1 et G2 » (spec 09 §3). Je n'ai pas entendu ce son.
- **[Mesuré]** On vise un talkie, E donne l'ordre. La plaque affiche la chance d'obéir (« G2 · E : GUIDER VERS B4 · CHANCE 20 % », `nuit_talkie_chance.jpg`). La chance suit le moral (G1 100, G2 65 au départ). Dans l'exe elle est passée par 20 %, 30 %, puis 10 % pour G2 ; G1 a obéi au 3e essai.
- **[Jugé]** Le moment est le plus intéressant du jeu : un pourcentage visible et un message « refuse, réessayez » créent un petit suspense. Mais 10 à 20 % est très bas pour le moment décisif, et le joueur ne sait pas pourquoi cela baisse (le moral baisse sous la menace et quand la route est bloquée : `ThreatMoraleLoss` 10, `BlockedMoraleLoss` 15 ; les appels « Rassurer » rendent 25).
- **[Mesuré]** Des appels radio arrivent aux minutes 0, 0,1, 0,3, 0,55, 0,8, 1,05, 1,3, 1,55, 1,8… de `DT_Events`, soit à environ 0, 6, 18, 33, 48, 63, 78, 93, 108 s (en prenant « Minute » pour de vraies minutes, ce que confirme l'audit pour les cinq premiers). **Neuf appels** tombent avant 120 s ; les trois derniers (126, 144, 165 s) ne peuvent jamais être joués.
- **[Mesuré]** La réponse « Relais » n'est pas toujours à la même place (choix 1, 2 ou 3 selon l'appel : colonne `Consequence1-3` de `DT_Events`). Le joueur doit donc lire chaque appel.

### 3.3 Phase 3 : l'aube et le choix

- **[Mesuré]** À 120 s, ou plus tôt (3.4), les lumières passent au blanc chaud (`BP_ZoneLight`, vérifié en PIE : toutes à (255, 234, 196)). Si au moins 3 signaux et au moins un survivant, deux objets s'allument : la baie serveur (« Préserver les preuves ») et le disjoncteur de B6 (« Sacrifier B6 »). Compte à rebours de 30 s ; sans choix, « Serveur sauvé ».
- **[Mesuré]** Vérifié en PIE uniquement (`b_test` scénarios `choice_sac` et `choice_timeout`, `d_test`). Le journal note que les tests ont réussi.
- **[Non mesuré]** **Jamais vu dans l'exe.** Ni les trois signaux, ni le choix, ni les fins Serveur sauvé et B6 sacrifié (audit nuit complète, « Non vu dans l'exe »).

### 3.4 Le changement récent : la fin anticipée

**Avant.** Dès que les deux groupes étaient évacués ou morts, la nuit passait à l'aube (`CheckEarlyEnd`). Conséquence mesurée : toutes les parties réussies de la simulation se terminaient entre 48 et 56 s. La phase « 45 à 120 s » et le choix de l'aube n'étaient presque jamais joués, car obtenir 3 signaux avant 48 s demandait de répondre à presque tous les premiers appels (audit nuit complète, G4).

**Après (code modifié, non commité).** `n_early.py` change la condition de `CheckEarlyEnd` : elle devient « aucun groupe en vie ou en marche » **ET** (« les deux groupes sont morts » **OU** « signaux ≥ 3 »). En clair :

| Situation | Fin de la nuit |
|---|---|
| Les deux groupes sont morts | tout de suite (Silence radio), comme avant |
| Groupes évacués (ou un évacué, un mort) et ≥ 3 signaux | tout de suite, avec choix de l'aube |
| Groupes évacués (ou un évacué, un mort) et < 3 signaux | **la nuit continue jusqu'à 120 s** |

**[Jugé]** Le raisonnement est bon : le joueur qui a évacué trop vite n'est plus privé de la fin riche. Il peut encore répondre aux appels à 63, 78, 93 et 108 s pour atteindre 3 signaux. Avec les chiffres mesurés (3 relais = 36 u, 26 u restantes avec le bon plan), l'énergie suffit.

**Risques que je vois (non vérifiés) :**

1. **Temps mort.** Un joueur à 2 signaux, ses deux groupes évacués à 50 s, n'a plus rien à protéger : il attend jusqu'à 63 s l'appel suivant. Si l'énergie est tombée sous 12 u, il ne peut plus rien faire du tout jusqu'à 120 s (environ 70 s sans action possible). L'audit du 16 décembre notait déjà ce « temps mort de 90 à 100 s » dans l'ancienne version.
2. **Déclenchement du 3e signal après évacuation.** `CheckEarlyEnd` est appelée « après chaque changement de statut d'un groupe » (spec 09 §6). Je ne sais pas si le relais (`RelaySignal`) la rappelle. Si ce n'est pas le cas, un 3e signal obtenu à 63 s n'arrête pas la nuit : on attend 120 s, puis le choix s'ouvre. Cela fonctionne, mais plus lentement que prévu. À vérifier en PIE.
3. **Fin partielle.** Un groupe mort et un évacué avec < 3 signaux : la nuit continue aussi jusqu'à 120 s (la condition « les deux morts » est fausse). Comportement probablement voulu, mais non annoncé.
4. **Preuves de test.** J'ai lu le diff de `tools/tests/b_test.py` : le test `early` attend maintenant une fin à `el ≥ 118` (avant `el < 115`) et un nouveau scénario `early3` vérifie qu'avec 3 relais le choix s'ouvre avant 110 s. Au moment où j'écris, le journal du test (`b_test.log`) ne montre pas encore de résultat final pour ces scénarios (il s'arrête à « LK 3 relays 64.0 »). **Je ne peux donc pas dire que le changement est validé.** La session voisine termine ces essais.

### 3.5 Comment un nouveau joueur le vit

**[Jugé]**, à partir de ce qui a été observé :

1. *0-15 s* : lit (ou pas) l'écran de consignes. Entrée. Sonore : inconnu.
2. *15-45 s* : cherche un levier. Aucune flèche, aucune marque. Les plaques de levier portent « B2 ↔ B3 » (spec 09), lisibles de près.
3. *45 s* : B4 s'ouvre ; l'objectif en bas change. Il faut deviner que le talkie sur le bureau, derrière lui, sert à guider.
4. *45-60 s* : essais de talkie, refus à 10-30 %. C'est la phase la plus frustrante *et* la plus vivante.
5. *Fin* : bilan lisible (« Survivants : N sur 5 », `nuit_bilan_evacuation.jpg`), bouton REJOUER visible.

Un joueur qui perd comprend-il pourquoi ? Le texte « Silence radio » dit : « Aucun groupe n'a rejoint la sortie. Au prochain essai, verrouillez les portes pour retarder l'infection jusqu'à l'arrivée de la relève » (`nuit_silence_passif.jpg`). **[Mesuré]** Oui, la cause générale est dite ; pas la porte précise.

---

## 4. Évaluation par critère

Légende : note /5 ; certitude **forte** (mesure directe), **moyenne** (mesure partielle + jugement), **faible** (essentiellement un jugement).

| # | Critère | Note | Certitude |
|---|---|---|---|
| 4.1 | Clarté des objectifs | 3,5 | moyenne |
| 4.2 | Boucle centrale | 3 | moyenne |
| 4.3 | Équilibrage et énergie | 3 | moyenne |
| 4.4 | Difficulté et apprentissage | 2,5 | faible |
| 4.5 | Retour visuel et sonore (juice) | 2,5 (visuel) / non noté (son) | faible |
| 4.6 | Lisibilité de l'interface | 3 | moyenne |
| 4.7 | Rejouabilité | 1,5 | forte |
| 4.8 | Narration | 2 | moyenne |
| 4.9 | Accessibilité | 2 | faible |
| 4.10 | Performance et stabilité | 3 (partielle) | faible |
| 4.11 | Finition | 2,5 | moyenne |

### 4.1 Clarté des objectifs — 3,5/5

- **[Mesuré]** Trois niveaux d'information : l'écran d'accueil en trois étapes avec coûts chiffrés (`nuit_intro_corrigee.jpg`), une ligne d'objectif en bas de l'écran qui change selon la phase (« Visez un levier… », « B4 ouverte… », `hud_corrige.jpg`), le chrono « AUBE DANS N s ».
- **[Mesuré]** Corrigé le 18/12 : l'intro nomme les deux portes à fermer, alors qu'avant « fermez des portes » ne suffisait pas (G1 de l'audit).
- **[Jugé]** Bon pour qui lit. Réserves : le chrono apparaît **deux fois** (en haut du mur et en bas à droite, `hud_corrige.jpg`) ; le compte à rebours de fin de verrou n'est plus à l'écran depuis que le bandeau a été masqué (journal du 19/12, « non vérifié ») ; l'objectif de l'aube (« choisissez : serveur ou B6 ») est prévu mais je ne l'ai pas vu.

### 4.2 Boucle centrale — 3/5

- La boucle : **surveiller l'infection → verrouiller une porte (10 u) → guider un groupe (3 u) → répondre à un appel (12 u)**, toutes les décisions payées par la même énergie. Les règles passent par le GameMode (AGENTS.md), ce qui rend la simulation fiable.
- **[Jugé]** Elle est propre et compréhensible. Elle manque de *variation* : une fois la solution trouvée, chaque nuit est la même. Elle manque aussi de *pression continue* après 50 s (3.4).

### 4.3 Équilibrage et économie d'énergie — 3/5

**[Mesuré]** Données (`DT_Balance.csv`) : énergie 100 ; verrou 10 u/25 s ; caméra 1 u/pas ; radio 3 u ; relais 12 u ; propagation 10 % par pas de 2 s ; moral de départ G1 100, G2 65.

**[Mesuré]** Série de simulations, 6 parties par ligne, avant correctif (verrou 20 s) puis après (verrou 25 s) :

| Politique de jeu | Survivants moyens (sur 5) |
|---|---|
| Passif (aucune action) | 0,8 (audit) ; 0 sur 2 parties dans la dernière série |
| Ordres dès 46 s, sans verrou | 3,7 (audit, équilibrage d'avant correctif) |
| Verrou B2-B3 seul | 3,7 (audit) |
| B2-B3 **et** B1-B5, ordres dès 46 s | **5,0** (audit) |
| Idem + trois relais, verrou 20 s | 5,0 dans une série, 4,2 dans une autre ; énergie restante 6 à 14 u |
| Idem + trois relais, **verrou 25 s** | **5,0 (12 parties sur 12)** ; énergie restante 14 à 34 u (le plus souvent 26) |

**[Jugé]** Lecture : l'équilibrage est une **falaise**, pas une pente. Sans les deux bons verrous, on échoue presque sûrement ; avec eux, on réussit presque sûrement. C'est typique d'un jeu à solution unique : il n'y a pas de zone où « presque réussir » est possible, donc peu de nuances de score.

**Avertissement [Mesuré].** Les fichiers `n_sim_base.txt` et `n_sim_x2.txt` contiennent des séries aux résultats très bas (0,0 et 1,8) : l'audit explique qu'une première série était faussée par le harnais (verrous rebasculés chaque seconde). Je ne les cite pas comme preuve.

**Énergie à zéro [Mesuré]** : tout est refusé (verrou, relais, ordres) avec un message court au moment de l'action (« Énergie insuffisante pour transmettre » ; « REFUSÉ - Énergie insuffisante »), mais aucun message permanent. Non corrigé (risque jugé trop grand avant le gel).

### 4.4 Difficulté et courbe d'apprentissage — 2,5/5

- **[Mesuré]** Il n'y a **qu'une nuit** : pas de courbe de difficulté, un seul niveau. L'apprentissage tient dans l'écran d'accueil.
- **[Mesuré]** Avant le correctif d'intro, un joueur novice « perdait presque toujours » (audit 16/12 : 3 victoires sur 30 parties simulées de débutant, avec l'ancien équilibrage ; chiffre historique, plus valable). Sur les quatre nuits jouées dans l'exe le 18/12, trois bilans ont été lus : deux Silence radio (dont la nuit passive) et une Évacuation à 3 survivants sur 5.
- **[Jugé]** Aujourd'hui, le risque s'est déplacé : le jeu est **dur sans la consigne, facile avec**. Le vrai test (un inconnu qui lit à moitié) n'a pas été fait. Le seul « apprentissage » est de se tromper une fois (la partie dure 70 à 120 s, ce qui rend l'échec peu coûteux : c'est un bon point).
- **[Jugé]** Le hasard (10 % de propagation par pas, chance d'obéir) fait varier le résultat sans que le joueur puisse l'anticiper ; à 10-20 % de chance d'obéir, un joueur peut en conclure que le jeu triche.

### 4.5 Retour visuel et sonore (juice) — visuel 2,5/5, son non noté

**Visuel [Mesuré] :**
- Lumières de zone qui passent au rouge avec l'infection, blanc chaud à l'aube (vérifié en PIE).
- Plaques parlantes sur les talkies (chance en %) et les leviers (zones, temps restant).
- Mur d'écrans avec infection 0/3 à 3/3 par zone, moral des groupes, énergie.
- Sous-titres radio.

**Visuel, ce qui manque [Mesuré, journal du 18/12] :** alerte à 10 s avant la relève, clignotement de fin de verrou, confirmation visuelle du relais : **non faits ou non vérifiés**.

**Son :** la spec 09 §9 prévoit un événement ↔ un son (`SW_Sys_PowerUp`, `SW_Door_Open`, `SW_Radio_Static`, `SW_Alarm`…), avec des sons Kenney sous licence CC0. **[Non mesuré]** Je n'ai écouté aucun son. L'audit du 16/12 relevait que tous les événements utilisaient un même bruit de 0,17 s seulement modulé en hauteur : je ne sais pas ce qui a changé depuis, au-delà de ce que le journal déclare.

### 4.6 Lisibilité de l'interface — 3/5

- **[Mesuré]** Bilan clair et cohérent après correction (journal du 19/12 : le titre et les compteurs suivent maintenant le nombre de survivants).
- **[Mesuré]** Plaque du talkie : texte partiellement masqué par l'écran du bureau (`nuit_plaque_talkie_cachee.jpg`, `nuit_talkie_chance.jpg`, où « E : GUIDER VERS B4 » passe derrière le moniteur). Plaque relevée de 51 cm (`nuit_plaque_talkie_haute.jpg`). Le titre « RADIO G2 · B4 FERMÉE » est lisible ; la seconde ligne (« E : GUIDER… CHANCE n % ») sort du cadre vue de côté (journal du 18/12).
- **[Mesuré]** Rouge sur rouge quand la zone est infectée : noté et non traité. Texte des crédits du bilan minuscule à 720p (audit G7).
- **[Jugé]** La lecture de l'écran mural (`hud_corrige.jpg`) est bonne à 1280×720. Plus petit ou plus lointain, je ne sais pas.

### 4.7 Rejouabilité — 1,5/5

- **[Mesuré]** Une carte, une nuit, deux groupes fixes, douze appels fixes dont neuf atteignables, une solution optimale connue (B2-B3 + B1-B5). Seules les variations aléatoires (propagation, obéissance) changent d'une partie à l'autre. Quatre fins existent (Silence radio, Évacuation, Serveur sauvé, B6 sacrifié) : un joueur curieux peut vouloir les voir toutes.
- **[Jugé]** Rejouer une fois pour voir l'autre choix de l'aube : oui. Rejouer dix fois : non. C'est assumé par le périmètre (« Une seule nuit », GDD), donc ce n'est pas une faute, c'est une limite.

### 4.8 Narration — 2/5

- **[Mesuré]** Appels de `DT_Events` : une ligne chacun, émetteur + situation (« B6 · Le serveur relance la séquence de fermeture. »), trois réponses courtes. Les survivants sont anonymes (G1, G2). Les fins sont des paragraphes de deux phrases.
- **[Jugé]** Le ton sobre est tenu, il y a une intrigue de fond (serveur, preuves, ordres de confinement contradictoires), mais elle est **à peine perceptible** en 90 secondes de jeu avec trois lignes à lire. La conséquence de l'aube (« les preuves sont conservées » / « effacées ») n'a ni préparation ni suite : le joueur n'a aucune raison d'y tenir. Le choix de l'aube ne change pas le nombre de survivants, donc ne coûte rien.

### 4.9 Accessibilité — 2/5

- **[Mesuré]** Existe : option « Effets réduits » (coupe clignotements et parasites), sous-titres radio, texte à l'écran pour chaque information importante, la spec 09 §9 double chaque son d'un signal visuel (à vérifier en jeu).
- **[Non mesuré]** Non vérifié : contraste (rouge sur rouge), daltonisme (l'infection est rouge ; le mur mélange jaune, vert et rouge sur `hud_corrige.jpg`), taille du texte sous 720p, remappage des touches, réglage du volume (la fiche de recette le prévoit), manette. Rien sur le mal des transports (FPS en 3D, mouvement de caméra).
- **[Jugé]** Prise en compte de principe, mais sans vérification.

### 4.10 Performance et stabilité — 3/5 (partielle)

- **[Mesuré]** L'exe (paquet D) démarre et reste vivant 25 s au lancement ; quatre nuits y ont été jouées sans plantage noté.
- **[Mesuré]** Six erreurs `D3D12 Failed to create pipeline state (80070057)` au démarrage, **sans plantage, cause non identifiée** (journal du 18/12). Processeur Intel i9, carte graphique non relevée.
- **[Mesuré]** Le titre de la fenêtre dans les captures dit « Development » : c'est un paquet de développement, pas un paquet final (plus lourd et plus lent qu'un « Shipping »). Le paquet pèse 935 Mo.
- **[Non mesuré]** Aucune mesure d'images par seconde, aucun test sur une autre machine, aucune partie longue. Le journal note aussi que le premier clic donne le focus de la fenêtre, et qu'avant ce clic ZQSD et E ne répondent pas : un joueur qui clique sur COMMENCER n'est pas touché.

### 4.11 Finition — 2,5/5

- **[Mesuré]** Corrigés en dernière ligne droite : touches 1-2-3 (n'existaient pas du tout dans le pawn), bilan contradictoire (« SILENCE RADIO · 0 évacué » sous « 3 survivants »), consignes superposées, disjoncteur trompeur retiré, crédits complétés. Chacun a été trouvé en jouant, ce qui montre que le jeu *a été* testé à la main plusieurs fois.
- **[Mesuré]** La fiche de recette `docs/recette_exe.md` (A1-A12, B1-B6, C1-C4) est **vierge** : la colonne « Résultat » est vide. Aucune des 22 lignes n'a été cochée à ma connaissance.
- **[Mesuré]** Deux changements non commités dans le dépôt, hors tests : `LockdownExe.uproject` passe `EngineAssociation` de `"5.8"` à un identifiant local `{DE654792-…}` et ajoute le plugin OpenXR (autorisé : le GDD le garde activé). **[Jugé]** Le premier est vraisemblablement un effet de bord du lancement de l'éditeur en ligne de commande ; commité tel quel, il pourrait empêcher d'ouvrir le projet sur un autre poste. À contrôler avant tout commit.
- **[Jugé]** Le jeu a l'air terminé là où on a regardé, et fragile là où on n'a pas regardé (choix de l'aube, sons, manette).

---

## 5. Ce qui manque, par ordre d'importance

Tailles : **XS** < 30 min, **S** 30 min à 2 h, **M** 2 h à une demi-journée, **L** plus d'une journée. Ce sont des estimations de travail actif, sans compilation ni empaquetage.

| # | Manque | Pourquoi c'est important | Taille |
|---|---|---|---|
| 1 | **Aucun test avec un joueur extérieur** | Tous les autres chiffres viennent d'un script ou d'un testeur qui connaît le jeu. Seul un inconnu dit si la consigne suffit. | S (3 personnes × 15 min) |
| 2 | **Exe à reconstruire et à rejouer avec le changement de fin anticipée** | Le jeu rendu doit être celui qui a été testé. L'exe que j'ai vu ne contient pas ce changement. | S à M (cuisson ≈ 80 s selon le journal, plus empaquetage et relecture de la recette) |
| 3 | **Choix de l'aube jamais vu dans l'exe** | C'est la fin « riche », promise dans le README et la spec. Elle n'est prouvée qu'en PIE. | S (jouer une nuit avec 3 relais) |
| 4 | **Risque de temps mort et question de `RelaySignal`** (3.4) | Si la nuit s'étire à vide, la tension retombe juste après le moment fort. | XS pour vérifier ; S à M pour corriger |
| 5 | **Sons non vérifiés** (alerte 10 s, fin de verrou, relais, aube) | La spec 04 promet un retour sonore par système ; le journal dit que certains ne sont pas faits ou pas écoutés. | S (écouter) à M (ajouter) |
| 6 | **Recette `recette_exe.md` non remplie** | C'est la preuve de qualité que l'on peut montrer au rendu. | S |
| 7 | **Dilemme faible** : une solution unique, aucun sacrifice (2.2) | C'est l'écart entre l'identité annoncée et le jeu réel. | M pour ajuster `DT_Balance` (ex. énergie plus basse ou verrou plus court) **puis re-simuler** ; L si on ajoute une vraie contrainte |
| 8 | **Lisibilité** : plaque du talkie à 1 ligne visible, rouge sur rouge, crédits minuscules, chrono en double | Petits défauts visibles par tous les testeurs. | S chacun |
| 9 | **Message permanent « énergie épuisée »** | Sans lui, un joueur à 0 u ne sait pas pourquoi plus rien ne répond. | S, mais touche des graphes (`BP_DoorLever`, `BP_RadioHandset`) : risqué avant le gel |
| 10 | **Documents désynchronisés** (GDD 180 s, guide 20 s, terminal/courriels) | Un correcteur qui lit le GDD verra des valeurs fausses. | XS |
| 11 | **Fichier `.uproject` à contrôler** avant tout commit (3.4, 4.11) | Un `EngineAssociation` local peut gêner la reprise sur un autre poste. | XS |
| 12 | **Manette** : « non testée de bout en bout » | À déclarer comme non prise en charge si elle n'est pas testée. | S pour tester, ou XS pour retirer la promesse |
| 13 | **Pas de variété** (autres nuits, hasard des appels, scénarios) | Limite la rejouabilité. | L, **hors périmètre** (GDD §6) |

**[Jugé]** Je recommande de ne **rien ajouter** de nouveau au jeu avant le gel : les lignes 1 à 6, 10 et 11 sont de la vérification, pas du développement. Les lignes 7 et 9 sont des choix de conception qui demandent de rejouer la simulation : plus risqués que bénéfiques à moins de 48 h.

---

## 6. Comment un jeu comme celui-ci est évalué, et quoi faire avant dimanche

### 6.1 En pratique

1. **Test de jeu avec des joueurs (*playtest*).** On regarde 3 à 8 personnes jouer, sans les aider, en leur demandant de dire à voix haute ce qu'elles pensent (*think aloud*). On note : où elles hésitent, ce qu'elles ne comprennent pas, quand elles s'ennuient. Un nombre très faible de testeurs suffit déjà à repérer les plus gros défauts (les mêmes problèmes reviennent) ; ce n'est pas une preuve statistique.
2. **Métriques.** Quelques chiffres simples par partie : taux de réussite par fin, temps avant la première action utile, cause et instant des échecs (« mort de G2 à 48 s » est exactement ce type de donnée), énergie restante, nombre d'essais de talkie. Le jeu peut les écrire dans le journal sans interface. La simulation de ce projet fait déjà une partie de ce travail, mais sur un joueur imaginaire.
3. **Grille MDA** (Hunicke, LeBlanc, Zubek). Trois niveaux : les **mécaniques** (les règles : verrou, énergie, radio), les **dynamiques** (ce qui émerge quand on joue : on économise, on hésite entre protéger et relayer) et l'**esthétique** (ce que ressent le joueur : tension, impuissance). Elle sert à vérifier que les règles produisent *vraiment* le ressenti visé. Ici : mécaniques claires, dynamique « trouver la bonne énigme », esthétique visée « dilemme moral », esthétique réelle « énigme sous pression » (2.2).
4. **Heuristiques de jouabilité** (Desurvire, Pinelle) : liste de règles du type « le joueur sait toujours quel est son objectif », « il reçoit un retour à chaque action », « les contrôles sont cohérents », « la difficulté augmente progressivement ». On passe en revue le jeu avec la liste, comme une inspection par un expert. La section 4 en est une version libre.
5. **Questionnaires** après la partie (échelle de plaisir, difficulté perçue, clarté), à garder courts.
6. **Un critère de réussite fixé avant le test** : par exemple « 3 testeurs sur 4 lancent une action utile (verrou) avant 20 s sans aide ». Sans critère, on interprète n'importe quel résultat.

### 6.2 Plan avant le rendu (gel dimanche 18 h, livraison 22 h)

**Vendredi 18 au soir / samedi 19**
1. Attendre le résultat des essais PIE de la fin anticipée (`b_test` : `early`, `early3`) et le lire en entier. S'ils passent, vérifier la question de `RelaySignal` (3.4, risque 2).
2. Contrôler le diff de `LockdownExe.uproject` avant tout commit (ligne 11).
3. Reconstruire le paquet Windows.
4. Remplir la fiche de recette A, B, C (ligne 6) à la main, **avec le son allumé** : la section « Ce que je n'ai pas pu mesurer » ne doit plus compter le son.
5. Jouer une nuit avec 3 relais jusqu'au choix de l'aube (B2, B3, B4) : c'est le plus grand angle mort.

**Samedi 19, après-midi**
6. Faire jouer **3 personnes qui n'ont jamais vu le jeu**, une à la fois, sans consigne orale. Noter le temps jusqu'au premier verrou, la fin obtenue, les phrases dites à voix haute. Limite : une quinzaine de minutes chacune.
7. Corriger **uniquement** ce qui bloque 2 testeurs sur 3 et qui se règle en une ligne de texte ou une valeur de `DT_Balance`. Pas de nouveau mécanisme.

**Dimanche 20**
8. Matin : mise à jour des documents (GDD, guide de rendu) et des crédits ; dernier paquet ; recette complète sur une copie propre du paquet, idéalement sur un autre poste.
9. **18 h : gel.** Plus aucune modification de Blueprint ni de donnée. Commit, copie de sauvegarde du paquet qui passe la recette.
10. 18 h à 22 h : réserve pour un incident (empaquetage, copie, formulaire de rendu). Si un défaut est trouvé après 18 h, ne le corriger que s'il empêche de finir une partie.

---

## 7. Ce que je n'ai pas pu mesurer

Cette section est volontairement séparée : tout ce qui suit est **inconnu**, pas « probablement bon ».

| Non mesuré | Conséquence sur le jugement |
|---|---|
| **Les sons** : je n'ai écouté aucun son, ni dans l'exe ni en PIE (`-nosound`). | Les notes de juice et d'ambiance portent sur le visuel seulement. Les sons listés en spec 09 §9 peuvent être absents, trop forts, ou se confondre. |
| **Aucun test humain.** Tout vient d'un testeur qui connaît les règles ou d'un script. | La clarté (4.1), la courbe d'apprentissage (4.4) et le ressenti (2.2) sont des **hypothèses**. |
| **Manette et VR** : jamais essayées. | Rien à dire sur ces modes. À ne pas promettre. |
| **Choix de l'aube, Serveur sauvé, B6 sacrifié** : jamais vus dans l'exe. | Prouvés en PIE seulement (étiquettes lues par script, lumière d'aube à 255/234/196). Rendu, lisibilité et compte à rebours de 30 s non vus. |
| **Changement de fin anticipée** : code écrit, essais en cours. | Cf. 3.4. L'exe actuel ne le contient pas. |
| **Interface dégradée par l'infection** (`MPC_Corruption`, paliers 0,15 / 0,4 / 0,7). | Aucune capture d'un palier. |
| **Images par seconde**, autres machines, autres résolutions. | La stabilité n'est vérifiée que sur une machine, une résolution (1280×720). Six erreurs D3D12 restent inexpliquées. |
| **Touches 1 et 3 en réel** ; touches pendant la saisie. | Même chemin que la touche 2, mais pas rejoué. |
| **Reverrouillage en jeu** : « effet réel du verrou 25 s en jeu à la main ». | Le journal reconnaît ne pas avoir posé de verrou dans l'exe (viser un levier au pilotage automatique est trop imprécis). Le verrou est prouvé par des tests automatiques (`lever_test`) et la simulation, pas par une vraie partie à la souris. |
| **Appels 10 à 12 de `DT_Events`** (126 à 165 s). | Probablement jamais déclenchés avec une nuit de 120 s (jusqu'à 150 s avec le choix) : je ne l'ai pas testé, c'est une déduction des minutes. |
| **Les parties `partie_*.jpg` du 18/12 (19 h 40)** | Je ne les ai pas relues une à une pour ce document. |

**Mesure et jugement, en une phrase.** Mesuré : le jeu démarre, se joue, se gagne en simulation avec un plan précis et se perd sans plan. Jugé : il est cohérent et propre pour son périmètre, mais court, à solution unique, et aucun humain extérieur n'a encore confirmé qu'il se comprend sans aide.
