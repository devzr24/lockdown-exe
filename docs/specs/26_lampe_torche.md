# 26 · Lampe torche

**État : intégrée le 2026-12-22.** Présent dans le paquet Windows 13.

![Lampe allumée en B3](../captures/lampe_920_B3.png)

La lampe se ramasse sur le banc du couloir, avant le poste B1 (« E · Prendre la lampe »). Ensuite : touche **F**, ou bouton **X** de la manette. Éteinte au départ, sans coût d'énergie et sans effet sur les infectés.

## 1. Variables
| Où | Nom | Type | Défaut | Rôle |
|---|---|---|---|---|
| `GS_Lockdown` | `LampOn` | Bool | false | lampe allumée |
| `GS_Lockdown` | `HasLamp` | Bool | false | lampe en main |
| `GI_Lockdown` | `HasLamp` | Bool | false | lampe gardée dans la session, pour « Rejouer » |
| `BP_FPPawn` | `Lampe` | Spot Light | invisible | faisceau fixé à la caméra : intensité 28 (sans unité), portée 30 m, cône 11° à 26°, ombres |

La lumière ne baisse pas au carré de la distance : avec le réglage physique, la fumée proche devenait blanche et le fond restait noir.

## 2. Fonctions
- **`GM.ToggleLamp`** : si la partie est prête, la lampe prise (`HasLamp`), hors capture et hors bilan, inverser `LampOn` → notifier → son. Permise au prologue et à l'épilogue. En pause, la touche est sans effet.
- **`BP_FPPawn`** : F ou X → `GM.ToggleLamp`. L'événement `OnLampe`, lié à `GS.OnStateChanged`, appelle `LampeSuivre`, qui règle la visibilité du faisceau. Pas de Tick.
- **`GM.TakeLamp`** : si la partie est prête et `HasLamp` faux → `HasLamp` vrai (GameState et GameInstance) ; en état 2, objectif « Rejoindre le poste » et sous-titre « F · Allumer la lampe » → notifier → son. Sans effet la seconde fois. Le chrono ne démarre pas.
- **`BP_LampeSol`** : `Interact` → `GM.TakeLamp`. `Refresh`, lié à `GS.OnStateChanged`, masque l'objet et retire sa collision. Formes du moteur, sans source externe. Posé dans la carte sous le nom `Lampe_Couloir`.
- **`GM.StartPrologue`** sans sentier : lampe donnée si elle est déjà prise dans la session, ou si le couloir n'a jamais été proposé. **`GM.BeginShift`** appelée hors du briefing (essais) : lampe donnée. Sinon, lampe oubliée = touche sans effet ; elle reste sur le banc.
- La lampe garde son état après une capture.

## 3. Retour visuel et sonore
Le faisceau, et `SW_UI_Click` : plus aigu à l'allumage, plus grave à l'extinction. La touche est ajoutée à l'écran Commandes, au menu et en pause.

## 4. Montage et essais
Sur une copie : `lampe_step1.py` (GameState, GameMode), `lampe_step2.py` (`BP_FPPawn`), `lampe_step3.py` (Commandes).
- `lampe_tour.py` (jeu réel) : forêt, B1, B2, B3, capture, bilan, écran Commandes. `LUM` et `EXPO` essaient un autre réglage sans l'enregistrer.
- Lampe à ramasser : `torche_step1.py` (règles), `torche_step2.py` (`BP_LampeSol`, prise, invite), `torche_step3.py` (carte), `torche_step4.py` (B2 sombre).
- `finition_tour.py C=lampe_a` (lampe prise) et `C=lampe_b` (lampe ignorée), en jeu et pilotés par script : couloir, B2, batterie, B3, capture, rejeu.
- `touches_test.py` : vraie frappe sur F. Bouton de manette non essayé, faute de manette.

## 5. B2 sombre
| Élément | Réglage |
|---|---|
| `LumZone_B2` | `BaseIntensity` 60 au lieu de 250 |
| `Exposition_B2` | volume limité à B2, biais d'exposition −2 au lieu de −0,5 |
| `Repere_B2_0` à `_2` | trois points froids de 60 lm sur le passage central |
| `Repere_B2_Sortie` | lampe chaude de 180 lm devant la porte de B3 |

Sans lampe, le sol, la batterie, le passage et la sortie restent repérables. Les infectés et les distances de capture ne changent pas.

![Zombie avec la lampe](../captures/lampe-b2-avant-11h/06_B2_zombie_avec_lampe.png)
![Même point sans la lampe](../captures/lampe-b2-avant-11h/07_B2_zombie_sans_lampe.png)
