# Interface, hiérarchie des fenêtres et juice

Spec de WBP_Main (apparence, animations, sons). Aucune règle de jeu ici : le GM décide, le GS publie, l'interface affiche et réagit. Corruption : voir [05_corruption.md](05_corruption.md). Les noms de widgets déjà présents dans WBP_Main (DoorB2B3, ConsoleInput, EnergyHint, DoorCaption, etc.) sont conservés ; les noms ci-dessous marqués « nouveau » sont à ajouter, les autres sont à rapprocher des existants lors du lot d'habillage.

## 1. Identité visuelle (validée sur L_TestScreen)

| Rôle | Couleur sRGB (hex) | Usage |
|---|---|---|
| Fond | #050809 | Arrière-plan plein écran |
| Fenêtre | #0D1918 | Panneaux (T_Panel_Main, T_Panel_Card) |
| Phosphore | #59F2A7 | Texte principal, bordures, boutons (Tint) |
| Cyan | #54CDD9 | Information, caméras, radio |
| Ambre | #FFB547 | Avertissement, énergie basse, infection 1-2 |
| Rouge | #FF414D | Danger, infection 3, perte, refus |
| Texte | #D5E5DF | Corps de texte |

- Police F_ShareTechMono, corps 16 minimum (14 pour les étiquettes secondaires à 1920×1080 seulement). Boutons : T_Btn_Primary_* gris + Tint phosphore, marge intérieure 36.
- Couleurs saisies en hex sRGB, jamais en linéaire. Aucune information portée par la couleur seule : chaque état a aussi un mot ou une icône (T_Icon_Locked, T_Icon_Warning).
- Contraste texte/fond ≥ 4,5:1 (texte #D5E5DF sur #0D1918 ≈ 13:1 ; rouge #FF414D sur #0D1918 ≈ 5,6:1).

## 2. Hiérarchie des fenêtres

Ordre de lecture et de focus clavier (Tab) : [1] à [7]. Une fenêtre = un panneau (Border + T_Panel_Main), un titre « [n] NOM » en phosphore.

| N° | Fenêtre | Contenu | Priorité visuelle |
|---|---|---|---|
| [1] | Plan | Six zones, sept portes, niveau d'infection, groupes, caméra | Centrale, la plus grande (≈ 45 % de la largeur) |
| [2] | Survivants | G1, G2 : effectif, moral, état, ordre de déplacement | Haute, à droite du plan |
| [3] | Caméras | Six cases à cocher, niveau de la zone surveillée, coût par seconde | Moyenne |
| [4] | Radio | Appel en cours, trois réponses, effet de chacune, coût | Haute quand un appel est en attente |
| [5] | Messagerie | Six courriels, lu / non lu | Basse |
| [6] | Terminal | Journal, ConsoleInput, bouton Exécuter | Basse, focus conservé à la saisie |
| [7] | Énergie | Jauge, coût des appareils actifs, relais obtenus | Haute, toujours visible |

Bandeau supérieur permanent (hors fenêtres) : **temps** (restant, mm:ss), **énergie** (valeur et jauge), **menaces** (nombre de zones à infection ≥ 2, zone la plus menacée), **ordres** (dernier ordre accepté ou refusé et son coût). Ces quatre éléments restent lisibles à tous les niveaux de corruption.

Hiérarchie d'alerte (une seule alerte principale à la fois, la plus haute l'emporte) :
1. Perte d'un groupe, défaite, aube : bandeau plein largeur rouge ou phosphore.
2. Appel radio en attente : fenêtre [4] pulse en cyan, voyant dans le bandeau.
3. Infection d'une zone occupée ou voisine d'un groupe : zone ambre ou rouge, texte « Infection détectée ».
4. Énergie basse (< 25 % de StartEnergy) : jauge ambre pulsante ; à 0 : rouge fixe.
5. Information (refus, confirmation) : ligne de texte dans le bandeau « ordres », 4 s.

Le seuil d'énergie basse est dans DT_Balance (nouveau champ `LowEnergyRatio`, 0,25) ; à défaut avant l'ajout, l'interface lit `StartEnergy` et le ratio via une variable de WBP_Main marquée provisoire.

## 3. Variables de WBP_Main (nouvelles)

| Nom | Type | Défaut |
|---|---|---|
| CorruptionValue | Float | 0 |
| CorruptionLevelCached | Integer | 0 |
| ReduceEffects | Boolean | false |
| MPC_CorruptionRef | MaterialParameterCollection | MPC_Corruption |
| LastAlertPriority | Integer | 0 |
| LastFlashTime | Float | -10 |
| AmbientLayers | tableau d'AudioComponent (3) | vide |
| ClickPitchMin / ClickPitchMax | Float | 0,9 / 1,1 |

`ReduceEffects` désactive tremblement, flashs, scanlines animées et fausses alertes ; il est basculé par un bouton « Réduire les effets » dans la fenêtre [6] ou la commande terminal `effets` (via une fonction du GM, comme toute action).

## 4. Fonctions

- `ApplyCorruptionVisuals()` : lit `Corruption` et `CorruptionLevel` dans le GS, appelle Set Scalar Parameter Value sur MPC_Corruption (`Corruption`, `Level`, `ReduceEffects` 0/1), puis `UpdateAmbience`. Aucun appel depuis un Tick.
- `PlayAlert(Priority, Text)` : ignore si `Priority` < `LastAlertPriority` encore actif ; affiche le bandeau, joue l'animation et le son associés ; programme la fin via Set Timer by Event.
- `PlayClick()` : joue SW_UI_Click avec Pitch aléatoire entre ClickPitchMin et ClickPitchMax ; appelée par chaque bouton d'action **après** l'appel au GM, avec `SW_UI_Denied` si le GM refuse.
- `FlashZone(ZoneId, Color)` : lance l'animation de flash d'une zone, refusée si `ReduceEffects` ou si moins de 0,34 s depuis `LastFlashTime` (limite ≤ 3 flashs par seconde sur grandes surfaces).
- `UpdateAmbience()` : voir §7.
- `RadioNoise(Duration)` : voir §8.

Chaque action du joueur (clic, terminal) appelle déjà une fonction du GM/GS ; l'interface n'ajoute que le retour visuel et sonore après le résultat.

## 5. Événements et dispatchers

L'interface s'abonne par Bind Event à la construction et se désabonne à la destruction, pour chaque événement de cette liste ; aucun Event Tick.

| Source (GS_Lockdown) | Réaction de WBP_Main |
|---|---|
| OnStateChanged | Refresh des textes, jauges, boutons (existant) |
| OnDoorChanged(A, B, Locked) | Pulsation de la porte, son relais |
| OnEnergyChanged(Value) | Jauge, pulsation si basse, son si seuil franchi |
| OnZoneChanged(Id, Infection) | FlashZone, alerte priorité 3 si infection ≥ 2 |
| OnGroupChanged(Group) | Texte et animation du groupe ; alerte priorité 1 si Dead |
| OnCameraChanged(ZoneId, Active) | Voyant caméra, son d'activation |
| OnClockChanged(Elapsed) | Horloge ; palier « dernières 30 s » |
| OnNightEnded(Outcome) | Bandeau de fin, silence puis son de fin |
| OnCorruptionChanged (sans paramètre) | Relire Corruption et CorruptionLevel dans le GS, puis `ApplyCorruptionVisuals` |

Dispatchers propres à l'interface : aucun. Les minuteurs (fin d'alerte, fausse alerte, tremblement) utilisent Set Timer by Event.

## 6. Animations UMG (WBP_Main)

| Animation | Cible | Durée | Courbe | Déclencheur |
|---|---|---|---|---|
| Anim_WindowOpen | Chaque fenêtre | 0,25 s | Échelle 0,96 → 1,02 → 1 (overshoot léger) + opacité 0 → 1 | Construct (décalage 0,05 s entre fenêtres), ouverture d'un appel |
| Anim_AlertBlink | Bandeau d'alerte | 0,4 s, 3 cycles | Opacité 1 → 0,35 → 1 | PlayAlert priorité ≥ 2 |
| Anim_Shake | Fenêtre [1] ou racine | 0,3 s | Translation ±4 px à 1280 (±6 px à 1920), amortie | Perte de groupe, infection niveau 3 d'une zone occupée |
| Anim_DoorPulse | Icône de porte | 0,5 s | Échelle 1 → 1,25 → 1, couleur ambre → phosphore | OnDoorChanged |
| Anim_EnergyPulse | Jauge et voyant | 1,0 s en boucle tant que bas | Opacité 1 → 0,5 → 1 | Énergie sous le seuil ; arrêt dès le retour au-dessus |
| Anim_ZoneFlash | Case de zone | 0,3 s | Couleur de niveau → blanc cassé → couleur | OnZoneChanged |
| Anim_CallPulse | Fenêtre [4] | 0,8 s en boucle | Bordure cyan 40 % → 100 % | Appel en attente ; arrêt à la réponse |
| Anim_TypeLine | Ligne de terminal | Texte lettre par lettre via minuteur 0,02 s par caractère, plafonné à 0,6 s par ligne | Set Timer by Event, jamais Tick | Réponse du terminal |

Toutes sauf Anim_WindowOpen sont ignorées si `ReduceEffects`. Anim_Shake et Anim_AlertBlink : au plus un déclenchement toutes les 0,34 s (aucun flash ni tremblement plus de 3 fois par seconde).

## 7. Sons

Assets existants : SW_UI_Click, SW_UI_Hover, SW_UI_Denied, SW_Sys_PowerUp, SW_Sys_PowerOff, SW_Alarm, SW_Siren, SW_Amb_Factory, SW_Amb_BasementHum, SW_Amb_Joth_Control, SW_Amb_Joth_Depths.

| Action ou événement | Retour visuel | Son |
|---|---|---|
| Survol d'un bouton | Focus ring T_Focus_Ring | SW_UI_Hover, volume bas |
| Clic accepté (porte, caméra, ordre, réponse radio, Exécuter) | Bouton enfoncé 0,1 s, résultat dans le bandeau « ordres » | SW_UI_Click, Pitch 0,9 à 1,1 |
| Clic refusé (énergie, B4 fermée, groupe en route) | Texte rouge, Anim_AlertBlink courte | SW_UI_Denied |
| Verrouillage / déverrouillage de porte | Anim_DoorPulse, icône T_Icon_Locked | SW_UI_Click puis relais, Pitch plus grave au verrouillage |
| Caméra activée / coupée | Voyant et vue de zone | SW_Sys_PowerUp / SW_Sys_PowerOff |
| Panne d'énergie (0) | Jauge rouge fixe, caméras coupées | SW_Sys_PowerOff, silence 0,5 s |
| Énergie basse | Anim_EnergyPulse | SW_Alarm une fois au franchissement du seuil |
| Infection d'une zone (≥ 2) | Anim_ZoneFlash, alerte priorité 3 | SW_Alarm (volume bas) |
| Perte d'un groupe | Anim_Shake, bandeau rouge priorité 1 | SW_Siren |
| Appel radio entrant | Anim_CallPulse | Relais aigu + `RadioNoise(0,6)` |
| Réponse radio | Fenêtre [4] se referme | SW_UI_Click, `RadioNoise(0,3)` |
| Aube / fin | Bandeau plein largeur | Silence 1 s puis SW_Sys_PowerUp (évacuation) ou SW_Siren (défaite) |

**Ambiance en trois couches**, trois AudioComponent bouclés créés à Construct, volumes réglés par `UpdateAmbience` quand `OnCorruptionChanged` arrive (pas de Tick) :

| Couche | Asset | Volume selon CorruptionLevel (0, 1, 2, 3) |
|---|---|---|
| 1 base | SW_Amb_Factory | 0,6 / 0,5 / 0,4 / 0,3 |
| 2 bourdonnement | SW_Amb_BasementHum | 0 / 0,3 / 0,5 / 0,6 |
| 3 profondeur | SW_Amb_Joth_Depths (niveau 2), SW_Amb_Joth_Control (niveau 3) | 0 / 0 / 0,4 / 0,6 |

Transitions par Set Volume Multiplier avec Fade (1,5 s), jamais en saut. Les valeurs de volume et de durée sont des variables de WBP_Main (ou DT_Balance si l'autre session les ajoute) ; ne pas les coder dans le graphe. Les ambiances sont des SoundWave en Looping.

**Bruit sur la radio** (`RadioNoise`) : lecture courte d'un bruit (SW_Amb_Joth_Control filtré ou statique importé de LOCKDOWN_Assets si nécessaire) dont le volume vaut `0,15 + 0,35 × Corruption`, et dont la durée vaut la durée de l'appel. Texte de l'appel : au niveau 2 ou plus, remplacement occasionnel (probabilité `Corruption × 0,1` par caractère, hors chiffres et noms de zone) par `▒` ou `#` ; le texte vital (énergie, coûts, noms de groupes) n'est jamais altéré.

## 8. Effets de corruption (rappel, détail au lot M_UI_Overlay)

- `M_UI_Overlay` (domaine User Interface, Translucent) et `MPC_Corruption` (`Corruption`, `Level`, `ReduceEffects`).
- Deux images d'overlay au-dessus des fenêtres, **Visibility = Not Hit-Testable (Self & All Children)**, pour garder les boutons cliquables et lisibles.
- Usure fixe d'environ 10 % (masques en texture sans sRGB), lignes de balayage dès le niveau 2, parasites par paliers selon `Level`.
- Niveau 3 : la fenêtre [1] se fige 0,3 s au plus toutes les 20 s, fausse alerte occasionnelle (bandeau ambre « SIGNAL PERDU », sans conséquence, marquée « SIMULATION » dans le journal pour ne pas tromper le joueur sur l'état réel). Désactivés si `ReduceEffects`.
- Lisible à tous les niveaux : énergie, horloge, état des portes, boutons d'action.

## 9. Vérifications de présentation

- 1280×720 et 1920×1080 : aucun chevauchement, aucun texte coupé (texte long : retour à la ligne, défilement dans [5] et [6]), tout dans la zone sûre (marge 24 px).
- Échelle DPI : règle de courbe du projet ; contrôler les deux résolutions.
- Clavier : Tab suit l'ordre [1] à [7], focus visible (T_Focus_Ring) ; Entrée active le bouton focalisé ; Échap appelle RequestQuit (aussi depuis ConsoleInput via OnPreviewKeyDown).
- Performances : deux overlays, aucune animation permanente hors voyant d'énergie et appel en attente ; pas de Tick.

## 10. Essais

1. Départ : corruption 0, aucune animation en boucle, ambiance couche 1 seule.
2. Clic sur chaque action : un son, Pitch dans [0,9 ; 1,1] sur 20 clics ; un refus joue SW_UI_Denied.
3. Énergie sous le seuil : Anim_EnergyPulse démarre une fois ; retour au-dessus : elle s'arrête.
4. Porte verrouillée : Anim_DoorPulse une fois, état de porte lisible en texte.
5. Appel entrant : Anim_CallPulse jusqu'à la réponse ; bruit radio proportionnel à `Corruption`.
6. Infection forcée (SpreadProbability = 1) : `OnCorruptionChanged` met à jour MPC_Corruption et les volumes d'ambiance aux niveaux 1, 2 et 3 ; les boutons restent cliquables à travers les overlays.
7. `ReduceEffects` actif : pas de tremblement, de flash ni de fausse alerte ; ambiance et textes inchangés.
8. Comptage : aucun flash ni tremblement plus de 3 fois par seconde (journal avec horodatage).
9. Aucun Event Tick dans WBP_Main (recherche dans le graphe), aucun appel d'Unbind manquant à la destruction (Replay 3 fois sans doublons de son).
10. Replay : Corruption retombe à 0, ambiance revient à la couche 1, animations en boucle arrêtées.
