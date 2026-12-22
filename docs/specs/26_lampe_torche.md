# 26 · Lampe torche

**État : intégrée le 2026-12-22.** Paquet Windows non reconstruit.

![Lampe allumée en B3](../captures/lampe_920_B3.png)

Touche **F**, ou bouton **X** de la manette. Éteinte au départ, sans coût d'énergie et sans effet sur les infectés.

## 1. Variables
| Où | Nom | Type | Défaut | Rôle |
|---|---|---|---|---|
| `GS_Lockdown` | `LampOn` | Bool | false | lampe allumée |
| `BP_FPPawn` | `Lampe` | Spot Light | invisible | faisceau fixé à la caméra : intensité 28 (sans unité), portée 30 m, cône 11° à 26°, ombres |

La lumière ne baisse pas au carré de la distance : avec le réglage physique, la fumée proche devenait blanche et le fond restait noir.

## 2. Fonctions
- **`GM.ToggleLamp`** : si la partie est prête, hors capture et hors bilan, inverser `LampOn` → notifier → son. Permise au prologue et à l'épilogue. En pause, la touche est sans effet.
- **`BP_FPPawn`** : F ou X → `GM.ToggleLamp`. L'événement `OnLampe`, lié à `GS.OnStateChanged`, appelle `LampeSuivre`, qui règle la visibilité du faisceau. Pas de Tick.
- La lampe garde son état après une capture.

## 3. Retour visuel et sonore
Le faisceau, et `SW_UI_Click` : plus aigu à l'allumage, plus grave à l'extinction. La touche est ajoutée à l'écran Commandes, au menu et en pause.

## 4. Montage et essais
Sur une copie : `lampe_step1.py` (GameState, GameMode), `lampe_step2.py` (`BP_FPPawn`), `lampe_step3.py` (Commandes).
- `lampe_tour.py` (jeu réel) : forêt, B1, B2, B3, capture, bilan, écran Commandes. `LUM` et `EXPO` essaient un autre réglage sans l'enregistrer.
- `touches_test.py` : vraie frappe sur F. Bouton de manette non essayé, faute de manette.
