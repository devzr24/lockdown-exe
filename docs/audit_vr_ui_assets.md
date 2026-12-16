# Audit : passage de LOCKDOWN.EXE en VR, UI avancée et assets

Audit du 14 décembre 2026, fait à partir de `AGENTS.md`, `docs/plan-travail.md`, `docs/specs/*`, `docs/journal.md`, `PASSATION_CLAUDE.md`, `data/*.csv`, `Config/DefaultEngine.ini` et de la liste des fichiers de `Content/`. Je n'ai pas ouvert l'éditeur : tout ce qui touche au contenu des `.uasset` vient des specs et du journal, pas d'une inspection directe.

Hypothèse : « VRM » = **VR** (réalité virtuelle). Si tu pensais au format d'avatar VRM, dis-le, ce n'est pas la même chose.

## 1. Constat : où en est le projet

### Points solides (à garder tels quels)
- Architecture propre : GM = règles, GS = état, PC = entrées/interface, tout passe par des fonctions du GM. **C'est ce qui rend la VR possible sans réécrire le jeu** : un pawn VR appellera les mêmes fonctions que les boutons UMG.
- Dispatchers au lieu du Tick, `DT_Balance` pour l'équilibrage, specs avec essais, tests automatisés Python hors dépôt.
- Spec de juice et de corruption détaillées (animations, sons, ambiance en 3 couches, accessibilité `ReduceEffects`, limite de 3 flashs/s).
- Boucle complète jouable : tutoriel, 12 appels, 6 courriels, terminal, 2 fins, défaite.

### Faiblesses à corriger, VR ou pas
| # | Problème | Gravité | Action |
|---|---|---|---|
| 1 | `Content/LOCKDOWN/` (sons, polices, textures UI, `WBP_TestScreen`) est **non suivi par Git**. Un disque qui lâche et les assets disparaissent. | Haute | Commit immédiat (Git LFS ou au moins `git add` ciblé). |
| 2 | `docs/GDD.md` est cité dans `AGENTS.md` mais **absent du dépôt**. | Moyenne | Le recréer ; il doit contenir le périmètre VR. |
| 3 | La spec `04_juice.md` parle de widgets séparés ([1] à [7]) alors que tout vit dans un seul `WBP_Main`. Le découpage est nécessaire pour la VR (voir §3). | Haute | Éclater `WBP_Main` en widgets par fenêtre. |
| 4 | Tension concentrée : après la refonte, 20 % de 5/5, 10 % de 3/5, 50 % de 2/5, 20 % de défaite avec une politique naïve ; l'énergie finale tombe à 12-30. La nuit repose sur 12 appels et 6 courriels. Pour un projet final, c'est court. | Moyenne | Plus d'événements, un second type d'événement (panne, fausse alerte, intrusion) et un objectif secondaire. |
| 5 | `L_MainMenu` existe mais le menu n'est pas décrit dans les specs ; pas de réglages (volume, effets, accessibilité), pas de sauvegarde de préférences. | Moyenne | Ajouter menu + réglages (indispensables en VR : confort). |
| 6 | Seulement des builds *Development* ; `uproject` modifié localement (GUID d'engine). | Basse | Build *Shipping* final ; ne pas committer le GUID. |
| 7 | `DefaultEngine.ini` active **Ray Tracing, Substrate, Lumen/Virtual Shadows, DX12 SM6**. C'est inutile pour une interface 2D et **incompatible avec une VR fluide** (voir §2). | Haute pour la VR | Profil de rendu VR dédié. |
| 8 | Un seul niveau de jeu (`L_Night1`), aucune scène 3D. `AGENTS.md` et le plan l'interdisent explicitement. | Décision | À réviser, voir §2. |

## 2. Décision d'abord : ce que « VR » change au périmètre

Le plan de travail et les retours de l'enseignant disent : « aucune scène 3D jouable, une seule nuit, une boucle complète plutôt que des demi-mesures ». La VR contredit la première règle. Je recommande de **ne pas remplacer** le jeu actuel mais d'ajouter la VR comme une couche :

- **Mode A, écran plat** : le jeu actuel, qui reste la version de repli et celle que l'enseignant peut lancer sans casque.
- **Mode B, VR** : une salle de contrôle 3D, un pawn VR, les mêmes `GM_Lockdown` et `GS_Lockdown`.

À faire dans `AGENTS.md` : retirer « aucune scène 3D jouable », ajouter « la VR appelle uniquement les fonctions du GM/GS ; aucune règle dans le pawn VR ».

À valider avec l'enseignant avant de s'engager : si le casque n'est pas disponible le jour de la remise, il faut une démonstration enregistrée. **Teste très tôt qu'un casque est accessible** (le tien, celui de l'école).

### Cible matérielle (à trancher)
| Option | Pour | Contre |
|---|---|---|
| **PC VR via OpenXR** (Quest avec Link/Air Link, Index, etc.) — recommandé | Garde l'architecture actuelle, DX12, budget visuel large, test dans l'éditeur (VR Preview) | Besoin d'un PC et d'un casque branché |
| Quest autonome (Android/Vulkan) | Plus facile à présenter | Rendu mobile à reconstruire, matériaux UI à revoir, budget triangles/overdraw très bas, longs cycles de build |

Je pars sur **PC VR OpenXR**. Plugin `OpenXR` et `OpenXRInput` à activer (le fichier `.uproject` n'active que `ModelingToolsEditorMode`).

### Réglages de rendu à changer pour la VR (à vérifier dans l'éditeur, valeurs indicatives)
- Désactiver `r.RayTracing`, Lumen en réflexions, Virtual Shadow Maps ; préférer l'éclairage statique/stationnaire (`r.AllowStaticLighting=True`) avec lightmaps ou Lumen en qualité basse seulement si 90 fps tiennent.
- *Forward Shading* + MSAA 4x, *Instanced Stereo* activé, aliasing net : le texte fin d'une UI se lit mal avec le TAA en VR.
- Cible : **90 fps stables** (72 sur certains casques). Sous 72 fps, le confort s'effondre. Mesurer avec `stat unit` et le profiler dans le casque, pas à l'écran.
- Pas de post-process plein écran pour la corruption : les effets d'écran (scanlines, décalage RGB) en VR sont à appliquer sur les **matériaux des écrans de la salle**, pas sur la caméra (cause d'inconfort).

## 3. Architecture VR proposée (Blueprints uniquement)

| Nouveau Blueprint | Rôle |
|---|---|
| `BP_VRPawn` | Origine VR, caméra, deux `MotionController`, interaction par widget (`WidgetInteraction` sur chaque main), vignette de confort. Siège/debout. |
| `PC_Lockdown` (étendu) | Détecte `Is Head Mounted Display Enabled` : choisit Mode A (créer `WBP_Main`) ou Mode B (posséder `BP_VRPawn`). |
| `BP_VRInteractable` (parent) | Interface `BPI_Interactable` : `OnHoverStart`, `OnHoverEnd`, `OnGrab`, `OnRelease`, `OnPress`. |
| `BP_VRDoorLever` ×7 | Levier physique par porte. Appelle `GM.SetDoorLocked`. Tire le levier = verrouille. |
| `BP_VRBreaker` | Disjoncteur ou jauge d'énergie physique, lit `OnEnergyChanged`. |
| `BP_VRRadioHandset` | Combiné saisissable ; l'appel entrant le fait vibrer et clignoter ; trois boutons physiques ou widget attaché à la paume. |
| `BP_VRMapTable` | Table holographique 3D du plan : six salles, sept portes, infection par couleur et hauteur, silhouettes des groupes. |
| `BP_VRCameraWall` | Six moniteurs, un par zone (matériau animé ou `SceneCapture` à faible résolution). |
| `BP_VRTerminal` | Écran + clavier virtuel ou boutons de commandes. |
| `BP_VRMailTablet` | Tablette saisissable pour la messagerie. |
| `BP_VRRoomFX` | Éclairage, fumée, clignotements pilotés par `OnCorruptionChanged`. |

Règles :
- **Le fond de l'UI existante est réutilisé** : chaque fenêtre [1] à [7] devient un widget séparé (`WBP_Plan`, `WBP_Survivors`, `WBP_Cameras`, `WBP_Radio`, `WBP_Mail`, `WBP_Terminal`, `WBP_Energy`). En mode A, `WBP_Main` les assemble ; en mode B, chacun est affiché par un `WidgetComponent` sur un objet de la salle.
- **Aucun Tick**, les dispatchers existants suffisent (`OnStateChanged`, `OnCorruptionChanged`, etc.). Ajouter au besoin `OnDoorChanged`, `OnGroupChanged` prévus dans `04_juice.md` §5.
- Les mouvements de rayon et de survol (`WidgetInteraction`) sont natifs ; ne pas les recoder.

## 4. Ce que les jeux VR interactifs ont en général (et quoi retenir)

Références utiles : *Keep Talking and Nobody Explodes* (coopération asymétrique, panneaux à manipuler), *Five Nights at Freddy's: Help Wanted* (poste de surveillance en VR, très proche de ton concept), *Job Simulator* (objets physiques cohérents), *Half-Life: Alyx* (interactions manuelles, UI sur le poignet), *Lone Echo* (UI diégétique). Ce qui revient partout :

| Fonction VR | Pertinent pour LOCKDOWN | Priorité |
|---|---|---|
| **Présence des mains** (mains visibles, doigts qui suivent les gâchettes) | Oui, indispensable | P0 |
| **UI diégétique** : l'interface est un objet de la scène (leviers, écrans, combiné) | Cœur de l'expérience | P0 |
| **Retour haptique** (vibration sur survol, clic, alarme, appel radio) | Oui, très peu coûteux en Blueprint (`Play Haptic Effect`) | P0 |
| **Son spatialisé** : l'alarme vient de l'écran concerné, la radio du combiné | Oui | P0 |
| **Confort** : pas de déplacement libre (poste fixe), pas de secousse de caméra, vignette optionnelle, mode assis/debout, hauteur réglable | Oui, sinon injouable | P0 |
| **Lisibilité du texte** (police assez grande, écran à 0,7-1,2 m, angle d'incidence) | Critique (le jeu est textuel) | P0 |
| **Tutoriel en monde** (le formateur est la radio/Nora, des repères lumineux) | Oui, adapter le tutoriel actuel | P0 |
| **Saisie** : clavier virtuel, voix, ou boutons de commandes pré-remplis | Terminal : commandes rapides par boutons + clavier optionnel | P1 |
| **Objets saisissables** (tablette, combiné, câbles, clés) | Combiné et tablette au minimum | P1 |
| **Réaction de l'environnement** (lumières, fumée, vibrations, objets qui tombent) | Traduit la corruption en 3D, grosse valeur ressentie | P1 |
| **Reconnaissance vocale** (dire « verrouille B2 B3 ») | Fort effet de wow, mais plugin tiers/fiabilité à tester | P2 |
| **Hand tracking** (sans manettes) | Facultatif | P3 |
| **Mixed reality / passthrough** | Hors périmètre | — |
| **Coopération** (un second joueur en radio ou sur la carte) | Fort potentiel, mais multijoueur Blueprint = lourd | P3 |
| **Menu de réglages VR** (volume, confort, texte, effets) | Oui, reprend `ReduceEffects` | P1 |
| **Statistiques et rejouabilité** (score, temps, survivants, rang) | Écran de fin en monde | P2 |
| **Photo / replay** | Non | — |

Idées qui font la différence pour ton sujet :
1. **Le poste est une cabine** : le joueur est assis, les sept portes sont des leviers sur le mur d'en face, la corruption fait grésiller les écrans et fait vaciller les lumières.
2. **La table holographique** montre les zones en 3D et les groupes comme petites silhouettes lumineuses : c'est la scène 3D qui remplace « la vue de zone » optionnelle du plan.
3. **La radio physique** : on décroche le combiné pour répondre, et un refus de groupe se *sent* (grésillement, vibration).
4. **Coupure d'énergie visible** : quand l'énergie tombe, les moniteurs s'éteignent un par un dans la salle (la mécanique actuelle des caméras l'exprime déjà).
5. **Effets de corruption diégétiques** : écran qui se fige, texte qui se brouille, fausse alerte « SIMULATION », jusqu'à une silhouette qui apparaît brièvement derrière la vitre (au niveau 3, rare).

## 5. UI très avancée : cahier des charges

Aujourd'hui : un `WBP_Main` plein écran, 7 fenêtres, couleurs et polices définies, textures de boutons, 8 animations prévues. Pour une UI « très avancée », voici ce qui manque.

### 5.1 Système UI
- **Style central** : `DT_UITheme` ou `MPC_UITheme` (couleurs, tailles) et un widget de base `WBP_Window` (titre, bordure, animation d'ouverture) réutilisé par les 7 fenêtres.
- **Composants** : `WBP_Button` (états default/hover/pressed/disabled/focus, son, haptique), `WBP_Gauge`, `WBP_Tag` (étiquette d'état), `WBP_Toast` (alerte), `WBP_ListItem` (courriel, appel).
- **Navigation** : clavier (Tab), manette, rayon VR ; mêmes actions pour tous.
- **Accessibilité** : `ReduceEffects`, taille du texte (3 paliers), daltonisme (formes + libellés, déjà prévu), sous-titres des appels radio, mode assis/debout.
- **Localisation** : tous les textes via `String Table` (FR + EN) ; aujourd'hui le texte est dans les CSV et dans des Blueprints.

### 5.2 UI du plan et de l'état
- Plan animé avec flux : lignes de propagation de l'infection, portes avec verrou animé, halo d'alerte.
- Courbe de l'énergie sur la nuit (mini-graphe), prévision « autonomie » (« 34 s à ce rythme »).
- Barre de moral par groupe, avec icône d'état (E_GroupStatus).
- Indicateur de menace directionnel (flèche vers la zone la plus menacée).
- Journal d'événements horodaté (qui a dit quoi, quel ordre, quel coût).
- Boutons de commandes rapides du terminal (VERROUILLER, DÉVERROUILLER, ÉTAT) pour éviter la saisie en VR.

### 5.3 UI du début et de la fin
- Menu principal avec mise en scène (PowerUp, animation d'écran, logo `LOCKDOWN.EXE`).
- Écran de briefing, écran de réglages, écran de fin avec bilan : survivants, relais, énergie restante, décisions clés, **épilogue selon les choix** (bon retour de l'enseignant sur la rejouabilité).
- Écran de pause (la VR utilise un bouton de menu, pas Échap : prévoir la correspondance).

### 5.4 Effets
- `MPC_Corruption` + `M_UI_Overlay` (déjà spécifiés) : scanlines, grain, décalage de canaux, texte brouillé, gel d'une fenêtre.
- Matériaux d'écran : allumage CRT, extinction, interférences.
- Hologramme : fresnel, lignes de balayage, léger bruit en vertex.
- Tout doit rester lisible à tous les niveaux pour l'énergie, l'horloge, l'état des portes (déjà dans `04_juice.md`).

## 6. Audit des assets

### 6.1 Existant (d'après `Content/`)
| Catégorie | Éléments | État |
|---|---|---|
| Sons UI | `SW_UI_Click`, `SW_UI_Hover`, `SW_UI_Denied`, `SW_Sys_PowerUp`, `SW_Sys_PowerOff` | OK pour le 2D ; à spatialiser pour la VR |
| Sons d'alerte | `SW_Alarm`, `SW_Siren` | OK |
| Ambiances | `SW_Amb_Factory`, `SW_Amb_BasementHum`, `SW_Amb_Joth_Control`, `SW_Amb_Joth_Depths` | OK (3 couches prévues) |
| Son de porte | `SFX_DoorRelay` (hors `LOCKDOWN/`) | Seul relais, à doubler |
| Polices | `F_ShareTechMono`, `FF_ShareTechMono` | OK, vérifier la licence (OFL) |
| Textures UI | 5 états de bouton, `T_Panel_Main`, `T_Panel_Card`, `T_Focus_Ring`, `T_Icon_Locked`, `T_Icon_Warning` | Bon début, très insuffisant (2 icônes) |
| Blueprints | `GM_`, `GS_`, `PC_Lockdown`, `WBP_Main`, `BP_TestScreenLauncher` | Logique prête |
| Données | `DT_Balance`, `DT_Events`, `DT_Emails`, `S_*`, `E_GroupStatus` | OK |
| Cartes | `L_Night1`, `L_MainMenu`, `L_TestScreen` | Aucune scène 3D |

### 6.2 Manquant, par priorité

**P0 : sans cela, pas de VR**
| Type | Asset | Détail |
|---|---|---|
| Environnement 3D | Salle de contrôle modulaire (murs, sol, plafond, vitre, porte) | Kit sci-fi industriel/bunker ; 20 à 40 pièces ; faible poly, matériaux partagés |
| Mobilier | Pupitre, siège, console, étagères | 5 à 10 modèles |
| Contrôles physiques | Levier de porte (×7, un modèle), disjoncteur, boutons, interrupteurs, voyants | Animables (rotation d'un axe) |
| Écrans | Moniteurs CRT/plats (×8 à 10), un grand écran mural | Matériau d'écran avec `RenderTarget` ou widget |
| Radio | Combiné et base | 1 modèle avec boutons |
| Mains VR | Mains ou gants (ceux du **VR Template** d'Unreal conviennent) | Squelette + poses de saisie |
| Matériaux | `M_Screen`, `M_Hologram`, `M_Emissive_Status`, `M_Metal`, `M_Concrete`, `M_Glass`, `M_Cable` | Instances partagées |
| MPC / post | `MPC_Corruption`, `MPC_UITheme`, `M_UI_Overlay` | Déjà spécifiés |
| Lumières | Rig : lumière principale tamisée, lampes d'urgence rouges, néons clignotants | Éclairage cuit + 2-3 dynamiques |
| Sons spatiaux | Alarme, relais de porte, bourdonnement, bip d'appel, combiné décroché, crépitement de statique | Atténuation et spatialisation à configurer ; une sortie *Sound Attenuation* partagée |
| Haptique | `HF_Click`, `HF_Alarm`, `HF_Radio`, `HF_Denied` | `Haptic Feedback Effect Curve` (4 petits assets) |

**P1 : ce qui fait « avancé »**
| Type | Asset |
|---|---|
| Niagara | `NS_Sparks` (étincelles de panneau), `NS_Dust` (poussière), `NS_Steam` (vapeur de tuyau), `NS_GlitchBurst` (parasites), `NS_HoloDots` (particules de l'hologramme) |
| Matériaux animés | CRT (allumage, extinction), glitch, bruit de neige, scanlines, noise de texte |
| Icônes UI | Une vingtaine : énergie, caméra, radio, terminal, mail, menace, groupe, évacué, perdu, alerte, réseau, serveur, porte ouverte/fermée, pause, réglages, volume, effets réduits |
| Table holographique | Modèle de l'aile (6 zones), fond translucide, marqueurs de groupe, silhouettes |
| Silhouettes | 5 petites figures lumineuses ou formes abstraites (pas de personnage animé réaliste, voir plan) |
| Sons | 3 variantes par clic et par porte (pour éviter la répétition), combiné qui se décroche, interrupteur, sirène de zone, bruit radio avec voix filtrée, silence avant événement |
| Voix | Voix de radio pour les 12 appels (acteur ou synthèse : à valider droits/licence), au moins en rapide pour 3-4 appels clés |
| Menu et fin | Écran-titre 3D, logo animé, séquence de fin |
| Réglages | Matériau de vignette de confort |

**P2 : si le temps le permet**
| Type | Asset |
|---|---|
| Mise en scène | Vitre donnant sur le couloir avec silhouette qui passe au niveau 3 ; porte qui tremble ; plafonnier qui tombe |
| Props de décor | Gobelets, papiers, cartes, tableau blanc, post-it (cohérence du lieu de travail) |
| Tablette et messagerie | Modèle de tablette |
| Séquence d'intro | Court plan d'ouverture (sas, ordinateur qui démarre) |
| Cinématique/vidéo de démonstration | Pour la remise |

**P3 : hors périmètre sauf surplus**
Hand tracking, coopération, voix avec reconnaissance, photo mode, plusieurs nuits.

### 6.3 Où trouver les assets (à vérifier au moment du téléchargement)
- **VR Template d'Unreal (Blueprint)** : pawn, mains, téléportation, `Grab Component` ; point de départ le plus rapide.
- **Fab** (gratuit et payant) : kits « sci-fi interior / bunker / control room », consoles, moniteurs. Vérifier : licence, format UE 5.8, comptes de triangles, matériaux Substrate ou non.
- **Quixel Megascans** (via Fab) : surfaces de béton, métal.
- Sons : Freesound, Sonniss, Fab ; voix : acteur ou outil de synthèse vocale **seulement si la licence permet l'usage commercial/scolaire**.
- Licence : garder un fichier `docs/credits_assets.md` (nom, source, licence, auteur) mis à jour à chaque import.

### 6.4 Budgets techniques indicatifs (PC VR)
| Élément | Cible |
|---|---|
| Fréquence d'image | 90 fps (ou 72 selon le casque) |
| Triangles à l'écran | Environ 1 à 2 millions maximum ; viser moins |
| Lumières dynamiques | 2 à 4 |
| Taille des textures | 1k-2k en général, 4k seulement pour de grands écrans |
| Résolution d'un `WidgetComponent` | 1024×768 à 1600×1200, texte ≥ 24 px à cette échelle (à ajuster dans le casque) |
| Plans de matériau d'UI | 1 matériau d'écran partagé par instance |

À mesurer dans le casque, pas à l'écran.

## 7. Plan proposé (par petits lots, un build jouable à chaque fin)

| Lot | Contenu | Critère de sortie |
|---|---|---|
| V0 | Commit de `Content/LOCKDOWN/`, recréer `GDD.md` avec périmètre VR, mettre à jour `AGENTS.md`, activer OpenXR, profil de rendu VR | Le casque affiche une carte vide à 90 fps |
| V1 | Éclater `WBP_Main` en 7 widgets ; `BP_VRPawn` ; salle blanche (cubes) avec les 7 widgets sur `WidgetComponent` | On joue une nuit entière en VR avec les mêmes règles |
| V2 | Contrôles physiques : leviers de portes, disjoncteur, combiné ; haptique ; sons spatialisés | Chaque action a une main, un son, une vibration |
| V3 | Environnement final, table holographique, moniteurs, lumières | Lisibilité et ambiance validées dans le casque |
| V4 | Corruption diégétique (matériaux d'écran, lumières, particules), menu, réglages, bilan de fin | Les trois niveaux de corruption se voient et s'entendent |
| V5 | Équilibrage et plus de contenu (nouveaux événements), recette, build *Shipping*, vidéo | Deux personnes comprennent le tutoriel en moins de 2 minutes (critère déjà au plan) |

Gardes-fous :
- Le mode A reste jouable à chaque étape.
- Si le retard s'installe : couper la voix, la coopération, la reconnaissance vocale et les props, jamais les P0.
- Tester l'inconfort : sessions courtes (10-15 min), jamais plus de 3-4 secousses ; **aucune** secousse de caméra ou accélération artificielle.

## 8. Risques
| Risque | Parade |
|---|---|
| Pas de casque le jour de la présentation | Mode A prêt + vidéo capturée en VR |
| Texte illisible dans le casque | Test dès V1, police et taille variables |
| Performances (rendu actuel lourd) | Profil VR dès V0 |
| Le jeu reste « une UI dans une salle » | V2 (interactions physiques) avant l'habillage graphique |
| Travail Blueprint binaire non fusionnable | Un seul auteur par `.uasset` à la fois (déjà la règle des deux sessions) |
| Dérive du périmètre | Garder la nuit unique ; la VR est une couche, pas un nouveau jeu |

## 9. Questions ouvertes pour toi
1. Casque disponible (modèle) et date de la remise ?
2. L'enseignant accepte-t-il l'ajout d'une scène 3D pour la VR ?
3. Voix : acteur, synthèse, ou texte seul ?
4. Budget d'assets (gratuit uniquement ou achats sur Fab) ?
