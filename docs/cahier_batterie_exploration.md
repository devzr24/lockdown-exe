# Batterie Exploration · cahier des charges du modèle

Créer `SM_Battery`, un boîtier de secours industriel posé au sol ou sur un support. La silhouette doit se reconnaître depuis le passage grâce à une poignée, deux bornes et un voyant vert. Le gabarit et les dimensions ci-dessous servent à la modélisation. [Aperçu de la maquette](assets_ui/apercu_batterie_b2.png)

| Élément | Cible |
|---|---|
| Corps | 28 cm de large × 18 cm de profondeur × 18 cm de haut. Coins biseautés sur environ 1 cm, panneaux latéraux simples et fond plat. |
| Poignée et bornes | Poignée centrée sur le dessus, environ 12 cm de large, avec 3 cm de jour pour la détacher du boîtier. Deux bornes basses et visibles, une rouge sourde et l’autre métal sombre. Hauteur totale maximale de 23 cm. |
| Axes et pivot | Unités en centimètres. Pivot au centre de l’empreinte sur la face inférieure, à Z=0. Z vers le haut, +X vers la face étiquetée, Y dans la largeur. L’origine tombe sur le support à la pose. |
| Grand format | Échelle 1, `Battery_Large`, gain nominal +25 u aux slots `B2_Armoire` et `B5_Maintenance`. |
| Petit format | Même maillage à 0,8, `Battery_Small`, gain nominal +15 u au slot `B4_Chariot`. Corps de 22,4 × 14,4 × 14,4 cm. Étiquette distincte pour garder la lecture à courte portée. |

## Matériaux et lecture

- **Boîtier** — plastique anthracite satiné, rugosité de départ autour de 0,55. Poignée légèrement plus claire. Quelques arêtes d’usure suffisent pour détacher le volume sous la lumière du couloir.
- **Bornes** — métal sombre et repère rouge. Regrouper le boîtier, la poignée et les bornes sur un matériau de corps avec des variations par texture ou couleur de sommets.
- **Étiquette** — ivoire sur fond charbon, intitulé « BATTERIE » et montant nominal « +25 » ou « +15 ». Une variante de matériau par montant suffit. Le HUD continue d’annoncer le gain réel si la réserve atteint le plafond.
- **Voyant** — pastille verte d’environ 1 cm sur la face avant, dans le coin haut près de la poignée. Départ colorimétrique `#78E9A9` et émissif doux, à régler sous l’éclairage de B2, B4 et B5. Le diffuseur reste vert avec les effets réduits. Garder le halo assez faible pour préserver le contour et la lisibilité de l’étiquette.

## Pose et contrôle lors du montage

Associer les deux lignes de `DT_Items` au même `SM_Battery` au moment du raccordement. Conserver le volume de visée de `BP_Pickup` et garder le maillage décoratif sans blocage du joueur. Orienter la face +X vers l’approche du joueur et caler le pivot sur la surface réelle à chaque pose. Les Z indicatifs sont 85 cm en B2 et B5, 90 cm sur le chariot de B4. [Emplacements](placements_exploration_acteurs.csv) · [Slots et gains](../data/DT_Loot.csv)

Après pose, regarder chaque batterie depuis le trajet à 1280 × 720 et à environ 920 px de large. Vérifier qu’on repère le voyant avant de lire le montant à portée. Comparer effets normaux et réduits, tester la visée sur le support, puis vérifier que le ramassage donne le bon gain et que le passage reste libre. Relire la réserve pleine et le gain partiel dans la recette. [Recette Exploration](recette_exploration.md)
