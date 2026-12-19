# 09 · Parcours de la nuit (mode B)

Version du 17 décembre 2026. Remplace le déroulé implicite de `docs/specs/02_boucle.md` pour le mode B. Le mode A (`WBP_Main`) n'est pas touché et reste le repli de test.

## 1. Principe

Identité : « Tu ne peux pas tout fermer. » Le joueur est le technicien de nuit ; chaque porte verrouillée protège un groupe et en condamne un autre.
Aucun menu ne gère la partie. Les menus servent à jouer, mettre en pause et quitter. Toute action passe par un objet de la salle ou de l'aile, qui appelle le GameMode. Le mur d'écrans est en lecture seule.

## 2. Décisions (réponse aux remarques de relecture)

| Sujet | Décision |
|---|---|
| Durée | L'aube arrive à `NightLengthSeconds` = 120 s. Si au moins `RequiredSignals` signaux sont relayés, un choix final s'ouvre pendant `DawnChoiceSeconds` = 30 s (fin à 150 s au plus). Sinon la partie se termine à 120 s, sans attente. |
| Sans choix | À la fin des 30 s, la fin **Serveur sauvé** est appliquée. Le compte à rebours est affiché pendant le choix. |
| Signal | Répondre « Relais » à un appel radio coûte `RelayCost` (12 u), ajoute 1 signal, et joue une confirmation sonore. Le compteur « Signaux n/3 » est lu sur le mur d'écrans. |
| Touches radio | Deux talkies posés sur le bureau (`Radio_G1`, `Radio_G2`, déjà en place). E sur un talkie = ordre à ce groupe. Pendant un appel entrant, les touches 1, 2, 3 répondent à l'appel. Aucune touche n'est partagée entre les deux usages. |
| Leviers | Chaque levier porte les deux zones qu'il sépare (« B2 ↔ B3 ») et le même identifiant que la porte sur le plan du mur d'écrans. Les leviers restent dans leur zone (déjà construits) : aller les chercher crée la tension. |
| Choix final | Deux objets physiques, chacun avec une étiquette qui dit la conséquence. Le texte rappelle : « Le nombre de survivants ne change pas. » |
| Lisibilité | Les parasites touchent l'image des écrans et leurs bords seulement. Chrono, objectif, sous-titres radio et compteur de signaux restent nets. `GS.ReduceEffects` coupe clignotements et parasites. |
| Terminal et courriels | Retirés du parcours du joueur en mode B (pas dans l'intro). Le code et `DT_Emails` restent pour le mode A. Décision de reprise dans la version finale : à prendre après la recette. |

## 3. Les phases

| Phase | Début | Fin | Objectif affiché | Signal fort |
|---|---|---|---|---|
| Briefing | lancement | Entrée sur `WBP_Intro` | 4 lignes | — |
| Contenir | `BeginShift` (0 s) | `ExitOpenSeconds` (45 s) | « Fermez les portes · relève dans N s » | bandeau jaune à N = 10 |
| Évacuer | 45 s | 120 s, ou fin anticipée | « B4 ouverte : guidez G1 et G2 » | `SW_Sys_PowerUp` 2D + porte B3–B4 |
| Aube | 120 s | 150 s au plus | « Aube. Choisissez : serveur ou B6 » (si signaux suffisants) | lumière blanc chaud |
| Fin | fin de partie | — | bilan | — |

La fin anticipée exige que chaque groupe soit évacué ou mort. Dans ce cas, la phase passe à Aube dès qu’une des trois conditions est remplie. Tous les groupes sont morts, le nombre de signaux atteint `RequiredSignals` ou l’énergie est strictement inférieure à `RelayCost`. Avec au moins un groupe évacué, moins de trois signaux et une énergie suffisante pour un relais, la nuit continue jusqu’à 120 s et les appels restent disponibles jusque-là.

## 4. Fins

| Fin | Condition |
|---|---|
| Silence radio | aucun survivant, à tout moment |
| Évacuation | au moins un survivant, signaux < `RequiredSignals` |
| Serveur sauvé | signaux ≥ `RequiredSignals`, choix « Préserver » (ou délai écoulé) |
| B6 sacrifié | signaux ≥ `RequiredSignals`, choix « Sacrifier » |

Toutes mènent à `WBP_End` (survivants, signaux, durée, crédits CC BY, bouton Rejouer).

## 5. Variables

| Nom | Où | Type | Défaut |
|---|---|---|---|
| Phase | GS_Lockdown | E_NightPhase (Briefing, Contain, Evacuate, Dawn, Ended) | Briefing |
| ObjectiveText | GS_Lockdown | String | « » |
| Signals | GS_Lockdown | Int | existe déjà sous le nom `RelayCount` : le réutiliser, ne pas créer `Signals` |
| ChoiceOpen | GS_Lockdown | Bool | false |
| ChoiceRemaining | GS_Lockdown | Int (secondes) | 0 |
| FinalChoice | GS_Lockdown | E_FinalChoice (None, Preserve, Sacrifice) | None |
| DawnChoiceSeconds | DT_Balance | Int | 30 |
| NightLengthSeconds | DT_Balance | Int | 120 (était 180) |

Valeurs déjà présentes et conservées : `ExitOpenSeconds` 45, `DoorHoldSeconds` 25 (20 avant l'audit du 18/12), `RelayCost` 12, `RequiredSignals` 3.

## 6. Fonctions du GameMode (GM_Lockdown)

- `SetPhase(NewPhase)` : écrit `GS.Phase` et `GS.ObjectiveText` (texte par phase, `Select String`), puis appelle `GS.OnPhaseChanged`. Seul point d'entrée des changements de phase.
- `BeginShift` (existante) : appelle `SetPhase(Contain)` et lance un minuteur unique `OpenExit` de `ExitOpenSeconds`.
- `OpenExit` (nouvelle) : si la nuit n'est pas finie, appelle `SetPhase(Evacuate)` et joue `SW_Sys_PowerUp` 2D. `ExpireExitDoor` existe déjà mais désigne l'expiration du verrou de la sortie : ne pas l'utiliser pour cet événement (correction du 17/12, constatée dans le graphe : `ExitOpenSeconds` n'était lu que par `RequestMove`, `InitMorale` et `RefreshState`).
- `ChooseEnding(Sacrifice)` (existante, appelée par les deux boutons de `WBP_Main3D` aujourd'hui) : réutilisée par `RequestFinalChoice` ; ses textes de fin restent.
- `CheckEarlyEnd` : appelée après chaque changement de statut d'un groupe ; si aucun groupe n'est en statut Alive ou Moving, appelle `Dawn`.
- `Dawn` (existante) : `SetPhase(Dawn)`. Si `Signals ≥ RequiredSignals` et au moins un survivant : `ChoiceOpen` = vrai, `ChoiceRemaining` = `DawnChoiceSeconds`, minuteur 1 s. Sinon `Finish`.
- `TickChoice` (minuteur 1 s, pas d'Event Tick) : décrémente `ChoiceRemaining` ; à 0, appelle `RequestFinalChoice(Preserve)`.
- `RequestFinalChoice(Choice)` : refusée si `ChoiceOpen` est faux ; sinon enregistre `FinalChoice`, ferme le choix, appelle `Finish`.
- `Finish` : détermine la fin (§4), appelle `GS.OnEnded`.
- `RelaySignal` (appelée par la réponse « Relais » de `CompleteCall`) : débite `RelayCost` (refus sans effet si l'énergie manque), ajoute 1 à `Signals`, joue `SW_Sys_PowerUp` 2D (hauteur 1,2).

## 7. Objets

- **BP_ServerRack** (baie serveur, modèle Server Rack) : étiquette « PRÉSERVER LES PREUVES · aile isolée · survivants inchangés ». `Interact` → `GM.RequestFinalChoice(Preserve)`. Inactif et grisé hors choix.
- **BP_B6Breaker** (disjoncteur de B6) : étiquette « SACRIFIER B6 · réseau rendu, preuves effacées · survivants inchangés ». `Interact` → `GM.RequestFinalChoice(Sacrifice)`. Inactif hors choix.
- Ces deux objets lisent `GS.ChoiceOpen` via `OnPhaseChanged` (liaison, sans Tick). Texte de 14 cm minimum.
- Leviers : étiquette « Bx ↔ By » (14 cm), même identifiant sur le plan.
- Disjoncteur (`BP_Breaker`) : sans coût en mode B (voir audit P0-1) ; sens définitif à décider après la recette (réserve d'énergie une fois, ou retrait).

## 8. Interface (WBP_Main3D en lecture seule)

- Ligne d'objectif en haut : `GS.ObjectiveText` + temps restant, mise à jour sur `OnPhaseChanged` et `OnStateChanged`.
- Mur d'écrans : plan B1 à B6 (couleur selon l'infection), points des groupes, chrono, compteur « Signaux n/3 », jauge d'énergie. Aucun bouton « Guider ».
- Sous-titres radio pour les appels (3 réponses numérotées 1 à 3).
- Menus : principal (Jouer, Options, Quitter), pause Échap (Reprendre, Recommencer, Quitter). Échap n'arrête plus le jeu directement.
- Option `ReduceEffects` : coupe clignotements, parasites, bruit de l'interface.

## 9. Retour visuel et sonore (juice)

| Événement | Visuel | Son |
|---|---|---|
| Début de la nuit | bandeau « Contenir » | `BeginShift` (existant) |
| Relève à 10 s | bandeau jaune | `SW_UI_Hover` |
| B4 s'ouvre | porte qui coulisse, bandeau vert | `SW_Sys_PowerUp` 2D + `SW_Door_Open` |
| Appel entrant | DEL du talkie qui clignote, sous-titre | `SW_Radio_Static` |
| Signal relayé | compteur +1 sur le mur | `SW_Sys_PowerUp` 2D (hauteur 1,2) |
| Verrou bientôt expiré | lampe du levier clignote 2 s | clic `SW_UI_Hover` |
| Groupe perdu | texte « contact perdu en Bx » | `SW_Alarm` 0,5 |
| Aube | lumières vers blanc chaud, étiquettes du choix allumées | silence 1 s, puis `SW_Sys_PowerUp` |
| Fin | `WBP_End` | alarme (défaite) ou `SW_Sys_PowerUp` (autres) |

## 10. Tests

1. Joueur passif : B4 s'ouvre à 45 s, objectif change, aube à 120 s, fin « Évacuation » ou « Silence radio » selon les survivants, sans attente de 30 s.
2. Deux relais pendant la nuit : pas de choix à l'aube (2 < 3), fin « Évacuation ».
3. Trois relais (énergie suffisante) : choix ouvert à l'aube, compte à rebours 30 s visible.
4. Sans choix : à 0, fin « Serveur sauvé ».
5. Choix « Sacrifier » avant la fin du délai : fin « B6 sacrifié », nombre de survivants identique à celui d'avant le choix.
6. `RequestFinalChoice` appelée hors choix (touche sur le rack pendant l'acte 1) : refus, aucun changement.
7. Les deux groupes évacués, moins de trois signaux et énergie au moins égale à `RelayCost` → nuit jusqu’à 120 s (`b_test early`). Les deux groupes évacués avec trois signaux → Aube immédiate (`b_test early3`). Un groupe encore en attente ou en marche → aucune fin anticipée.
8. Les groupes sont évacués ou morts, il reste des rescapés, le seuil de signaux n’est pas atteint et l’énergie est strictement inférieure à `RelayCost` → Aube immédiate (`b_test early_low`).
8. Relais sans énergie : refus sans coût, `Signals` inchangé.
9. `ReduceEffects` actif : plus de clignotement ni de parasites ; objectif et chrono toujours lisibles.
10. `story_test` P=0/1 et mode A inchangés.

## 11. Ordre de réalisation conseillé

1. `DT_Balance` (CSV fourni) puis `E_NightPhase`, `E_FinalChoice`, variables du GS.
2. `SetPhase`, `ExpireExitDoor`, `Dawn`, `RequestFinalChoice`, `Finish` dans le GM.
3. Ligne d'objectif et mur d'écrans lecture seule (`WBP_Main3D`).
4. `BP_ServerRack`, `BP_B6Breaker`, étiquettes de leviers.
5. Sons et lumière d'aube, puis garde-fous (Échap, crédits, carte par défaut).
