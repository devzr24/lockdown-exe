# Essai en débutant dans l'exe — 19/12, build du 18/12 22 h 40

Deux parties jouées par Claude (souris et clavier pilotés à l'écran), partie guidée, sans autre aide que l'intro. Captures : `docs/captures/essai_01…10`.
Ce que cet essai mesure : la lisibilité et le rythme. Il ne mesure ni le plaisir, ni le son, ni la compréhension d'un vrai joueur.

## Déroulé
| Partie | Ce qui s'est passé | Résultat |
|---|---|---|
| 1 | Je n'ai pas réussi à orienter la caméra assez vite ; touche 2 sur le premier appel (énergie 90 → 78, signaux 1/3). G2 « Contact perdu » à 28 s, G1 à 40 s | SILENCE RADIO, 0 sur 5 à 40 s (essai_04) |
| 2 | Levier B1-B5 trouvé et verrouillé (vert → rouge, « B1-B5 : VERROUILLÉ », essai_07/08). Puis j'ai marché dans un couloir sombre sans réussir à atteindre B2-B3 ni les talkies. G1 perdu à 56 s | ÉVACUATION 3 sur 5 à 120 s, 0 signal (essai_10) |

## Ce qui fonctionne (vu)
- Le levier : lumière verte puis rouge, bras incliné, étiquette « B1-B5 : VERROUILLÉ », sous-titre clair.
- Les sous-titres du bas : « B4 ouverte · E sur un talkie pour guider G1 ou G2 », « G1 · Contact perdu ». Lisibles, au bon moment.
- Fin de partie : le bilan dit ce qui s'est passé et quoi faire au prochain essai.
- Une seule porte bien choisie (B1-B5) a suffi à sauver G2 sans autre action : 3 sur 5.
- Énergie : 90 au départ (10 u déjà dépensées), 78 après un relais.

## Ce qui bloque (vu)
1. **Se repérer.** Aucun repère de position ni de route vers les leviers et les talkies. Les couloirs sont très sombres. Je suis resté face à un mur noir pendant 10 s sans le comprendre (essai_09). C'est le principal blocage.
2. **Tout se joue avant la première minute.** Avec zéro action, G2 est perdu à 28 s et G1 à 40 s. Le débutant n'a pas le temps de découvrir les commandes.
3. **L'intro est dense** (essai_01) : trois blocs de texte avant de jouer. La partie guidée aide, mais l'écran de départ montre la salle déjà en jeu derrière.
4. **Le premier appel arrive à 0 s** et demande 3 réponses pendant que le joueur cherche à marcher.
5. **Caméra de départ.** Si la souris est mal placée au premier clic, la vue regarde le sol (essai pris en pièce jointe d'écran noir avec « ACCUEIL » au sol). Un vrai joueur a une souris normale, donc à vérifier avec un testeur.
6. **Plaque « DISJONCTEUR B6 » sur le mur** à gauche de la salle (essai_06). Ce n'était pas un reste : c'est l'étiquette du commutateur de choix « sacrifier B6 » (`BP_ChoiceSwitch`). Le nom prêtait à confusion avec le disjoncteur retiré. **Corrigé** : « SACRIFICE B6 » (essai_11).

## Pistes d'amélioration (par ordre)
1. Repères au sol (flèches lumineuses ou bandes de couleur par zone) vers les leviers B2-B3 et B1-B5 et vers les talkies. Éclairer légèrement les couloirs.
2. Retarder le début de la propagation ou le premier appel de 10 à 15 s pour laisser le temps de se repérer, à tester en simulation.
3. Réduire l'intro à une phrase par mécanique, et masquer la salle derrière.
4. Retirer la plaque « DISJONCTEUR » restante.
5. Test humain : 3 personnes sans aide.

## Suite donnée (19/12)
- Plaque renommée (point 4).
- `SpreadProbability` 0,10 → 0,08 (point 2) : voir `docs/journal.md`.
