# Recette de l'interface (lots 3 à 7)

Statut au 14 décembre 2026. Distinction stricte : **exécuté** (avec preuve), **à faire**.

## Écart assumé : minuteur `FxStep` au lieu de `WidgetAnimation`
La création de `WidgetAnimation` par Python est impossible en 5.8 (binding invalide, tableaux protégés, contournement `ctypes` plantant). Les animations (ouverture des fenêtres, pulsation d'énergie et de porte, clignotement, tremblement) sont réalisées par la fonction `FxStep` de `WBP_Main`, pilotée par un minuteur de 0,04 s démarré à la demande (`StartFx`) et arrêté dès qu'aucun effet n'est actif. Aucun Event Tick. À refaire dans le Designer si le propriétaire veut de vraies animations UMG ; les déclencheurs sont en place.

## Exécuté
| Sujet | Essai | Résultat |
|---|---|---|
| Disposition 1280×720 et 1920×1080 | Captures de la fenêtre du jeu, briefing et en partie | Aucun chevauchement ni texte coupé ; textes longs à la ligne |
| Contraste (calcul) | Rapports sur #0D1918 : texte 13,8 ; phosphore 12,6 ; cyan 9,5 ; ambre 10,2 ; rouge 5,2 ; texte de bouton sur phosphore 14,0 | Tous ≥ 4,5 |
| Logique après habillage | `story_test.py` P=0 (trois parcours) et P=1 (défaite) | `LK PASS`, sans erreur filtrée (dernier essai après les sons) |
| Corruption | `corr_ui_test.py` : MPC = GS aux niveaux 0, 1, 2, 3 | `LK PASS levels [0, 1, 2, 3]` |
| Corruption visible | Captures niveau 0 et niveau 3 (PIE) | Boutons lisibles et cliquables sous les overlays |
| Animations | `fx_test.py` : ouverture, pulsation d'énergie (13 opacités), porte (1,0 à 1,25), réduction des effets | `LK PASS fx`, minuteur arrêté au repos |
| Sons (exécution) | Les mêmes tests sans erreur `Accessed None` ; partie `-game` avec périphérique audio sans erreur d'exécution | OK (aucune écoute humaine) |

## À faire
1. **Écoute humaine des sons** : clics (hauteur 0,9 à 1,1), alarme d'infection et d'énergie basse, sirène de perte, bruit radio proportionnel à la corruption, trois couches d'ambiance (fondu 1,5 s). Les essais automatisés tournent sans audio.
2. **Focus clavier** : `ButtonStyle` n'a pas de brosse de focus, `T_Focus_Ring` n'est pas branché ; Tab, Entrée et Échap non réessayés. Limite connue, pas de solution propre trouvée par script.
3. ~~Commande terminal `effets`~~ : livrée par l'autre session (`GS_Lockdown.ReduceEffects`, `GM_Lockdown.ToggleReduceEffects`), bouton et commande branchés sur la même source (essai `fx_test` : LK PASS ; essai de la commande terminal côté autre session).
4. **Flashs** : parasite à 8 changements par seconde mais ≤ 18 % d'opacité ; clignotement de plan trois fois en 0,8 s ; à mesurer à l'écran (≤ 3 flashs par seconde sur grandes surfaces).
5. **Performances** : coût GPU des deux overlays non mesuré (`stat unit` en jeu).
6. **Bruit radio** : un bruit synthétique (`SW_Radio_Static`) ; pas de filtre sur la voix, il n'y en a pas.
7. **Son de refus** (`SW_UI_Denied`) non branché : le résultat du refus n'est pas exposé à l'interface.
8. **Fausses alertes, figement, texte brouillé du niveau 3** : non faits.
9. Parcours complets avec 2, 3 et plus de 3 relais, deux fins, défaite, tutoriel : couverts côté logique par `story_test.py` (3 relais, deux choix de fin, défaite) ; 2 relais et plus de 3, essai humain du tutoriel et build Windows final restent à faire.
