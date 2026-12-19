# 12 · Montage UMG du menu principal

À intégrer après les lots bilan et guidage. [Maquette navigable à 720p](../assets_ui/maquette_menus_720p.html) · [Capture du menu](../assets_ui/apercu_menu_720p.png) · [Direction visuelle](11_menus_poste.md).

## 1. Préparer la carte et l’entrée

1. Ouvrir `L_MainMenu`. En PIE, vérifier que `PC_Lockdown` affiche une seule instance de `WBP_MainMenu`. Relever d’où viennent le focus, l’option Effets réduits et l’ouverture de `L_Night1_3D`. Les scripts `menus1.py`, `menus2.py` et `menu_test.py` documentent le branchement existant. Dans l’éditeur, vérifier les noms des événements avant de retoucher le widget.
2. Monter le décor avec les transforms de la [fiche de placement 3D](13_placement_decor_menu_3D.md) et son [CSV](../placements_menu_3D.csv). La fiche donne le repère au sol, les échelles d’import, les cibles de caméra et les réglages d’éclairage. Le cadrage du navigateur représente le poste actuel.
3. Depuis le chemin de montage du menu dans le PC, appeler `Set View Target with Blend` vers la caméra du menu avec transition à zéro, puis créer ou réutiliser le widget. Affecter le focus après `Add to Viewport`. Utiliser le mode d’entrée UI Only pendant le menu. Réutiliser le chemin normal d’entrée en jeu au changement de carte.

## 2. Arborescence Designer et cotes

| Parent | Élément | Montage à la référence 1280 × 720 |
|---|---|---|
| Racine | Safe Zone → Overlay | Plein écran. Laisser apparaître la caméra derrière l’UMG |
| Overlay | Image de dégradé | Noir bleuté opaque sous les commandes, dégradé vers le décor autour de X=524. Hit Test Invisible |
| Overlay | Vertical Box à gauche | À X=64. Titre et phrase à Y=117. Zone utile d’environ 460 px de large |
| Colonne gauche | Vertical Box des cinq actions | À partir de Y≈274. Largeur 368 px, 52 px par bouton et 12 px d’écart |
| Overlay | Panneau de sous-menu | Ancré au centre. Largeur cible 590 px. Overlay sombre derrière, Scroll Box pour les crédits |
| Overlay | Barre des commandes | Ancrée en bas avec marges de 64 px sur les côtés. À Y≈636 à 720p |
| Overlay | Cartouche Poste B1 | Ancré en bas à droite, environ 64 px du bord droit et 107 px du bas |

Dans la colonne, placer Prendre mon poste, Commandes, Effets réduits, Crédits, Quitter. Commencer avec titre 60, libellés 23 et corps 21 à 720p. Vérifier les tailles résultantes avec la courbe DPI en place. Les cotes sont une référence visuelle. Préférer Padding, Vertical Box et ancrages aux positions absolues appliquées à tous les enfants.

### WBP_ActionButton

Construire `SizeBox → Button → Overlay`. Le contenu de l’Overlay comprend un libellé, un état optionnel aligné à droite et une image de focus en bordure. Appliquer les textures de `LOCKDOWN/UI/Textures` pour Normal, Hovered, Pressed et Disabled. Tester le rendu de `T_Btn_Primary_Focus` et `T_Focus_Ring`. Les boutons secondaires utilisent le fond ardoise. L’action principale utilise l’ambre avec texte sombre. Garder les sons à un seul endroit pour éviter de doubler les sons déjà joués par les événements du menu.

## 3. Variables, événements et liaisons

| Propriétaire | Variable | Type | Défaut |
|---|---|---|---|
| WBP_ActionButton | Label, StateText | Text | vide |
| WBP_ActionButton | IsPrimary, HasFocusVisual | Boolean | false |
| WBP_MainMenu | ActivePanel | Name | Main |
| WBP_MainMenu | ReturnFocus | Widget Object Reference | None |
| PC_Lockdown | TransitionPending | Boolean | false |

| Événement | Ordre des nodes principaux |
|---|---|
| `Construct` du menu | Récupérer GS → Bind Event à `OnStateChanged` → `RefreshOptions` → lire `ReduceEffects` et afficher Oui ou Non. Actualiser aussi après l’événement d’option existant si celui-ci ne publie pas le dispatcher |
| Bouton réutilisable | OnHovered ou OnAddedToFocusPath → rafraîchir contour → son de survol une fois. OnUnhovered ou OnRemovedFromFocusPath → recalculer les états. OnClicked → dispatcher proposé `OnActivated` → action existante du menu |
| Prendre mon poste | `OnActivated` → chemin existant de Play → garder un seul déclencheur de transition dans le PC → ouvrir la nuit via le chemin actuel. Réinitialiser `TransitionPending` à l’arrivée ou après échec |
| Options | `OnActivated` → événement existant d’option → valeur persistée par le chemin normal → `RefreshOptions`. Tester la persistance à l’ouverture de la nuit avant d’ajouter une nouvelle sauvegarde |
| Commandes ou Crédits | Stocker le bouton dans `ReturnFocus` → afficher le sous-menu → cacher ou désactiver la navigation du menu de fond → donner le focus à Retour |
| Quitter | Afficher la confirmation et donner le focus à Rester → Confirmer appelle l’action de sortie existante. Rester ou Échap clôt la confirmation |
| Retour | Fermer le panneau → rétablir les commandes du menu principal → restaurer `ReturnFocus` s’il est valide, sinon Prendre mon poste |
| `Destruct` | Délier les événements du GS et du widget. Arrêter l’éventuelle ambiance du menu |

Pour le retour clavier ou manette, brancher Échap et la touche Retour du périphérique au chemin de navigation réellement actif en UI Only. Le focus initial va sur le bouton interne si `WBP_ActionButton` enveloppe le Button. Fixer la navigation verticale dans le Designer et exclure les boutons cachés. Aucun Event Tick ni binding de texte réévalué à chaque image.

## 4. Contrôles après montage

1. À 1280 × 720, vérifier que les cinq actions sont visibles, que le titre reste sur une ligne et que le coin droit du décor montre le bureau. Contrôler ensuite à 1920 × 1080 et dans une fenêtre 16:10.
2. Avec clavier seul, ouvrir Commandes, revenir par Échap, ouvrir Crédits puis revenir. Vérifier le retour du focus sur le bouton d’origine. Répéter à la souris puis à la manette si disponible.
3. Basculer Effets réduits, démarrer la nuit et vérifier la valeur au briefing puis en jeu. Contrôler aussi l’aller-retour nuit → menu et deux validations rapides de Prendre mon poste.
4. Vérifier que le son de survol et le clic se déclenchent une fois par geste. Si une ambiance a été ajoutée, elle s’arrête dès l’ouverture de la nuit. Vérifier les chemins Rester et Confirmer avec le menu de sortie.
5. Lancer le paquet sur `L_MainMenu`, suivre le parcours jusqu’à `L_Night1_3D`, puis contrôler le retour et le repli en mode A.
