# 11 · Menus de LOCKDOWN.EXE — Le poste de nuit

Proposition de refonte UMG. [Plan de la salle](10_salle_guidage_survivants.md) · [Menu actuel](../captures/nuit_build_fin_anticipee_menu.jpg) · [Intro actuelle](../captures/essai_01_intro.jpg) · [Bilan actuel](../captures/essai_10_fin_evacuation_3_sur_5.jpg).

[Ouvrir la maquette navigable à 720p](../assets_ui/maquette_menus_720p.html). Le parcours de démonstration passe de l’intro à la pause, puis au bilan. Le sélecteur du bilan permet de comparer quatre issues. Le fond du menu reprend une capture du poste actuel. Le cadrage dédié avec le CRT et les radios reste à réaliser dans Unreal.

[Essayer le HUD et le plan mural à 720p](../assets_ui/maquette_hud_mur_720p.html) · [Suivre la fiche de montage UMG du menu principal](12_montage_umg_menu_principal.md).

## 1. Direction visuelle

Le menu actuel juxtapose trois boutons gris identiques sur un fond noir. Il ne montre ni le lieu, ni les personnes à protéger. Dans l’intro, le texte de la salle reste visible derrière les consignes. Au bilan, le même résultat est annoncé plusieurs fois et les crédits sont minuscules. L’inventaire retrouve les textures des boutons dans les écrans de gestion. Le menu principal ne les cite pas directement. Commencer par un composant UMG réutilisable.

**Écran de référence 1920 × 1080.** Marges de 96 px à gauche et à droite, 64 px en haut et en bas. Utiliser Safe Zone, Overlay, Horizontal Box et Vertical Box, dimensionnement DPI et retour à la ligne. Taille de départ pour le titre 88, intertitres 40, boutons 32, corps 28 et légendes 24. Vérifier en 1280 × 720 et 2560 × 1440. Conserver F_ShareTechMono pour le titre, les codes et compteurs. Pour les paragraphes, tester la police standard du projet. Limiter les capitales aux titres courts.

| Usage | Traitement |
|---|---|
| Fond et panneau | Bleu nuit #081219, ardoise #14252D, T_Panel_Main recadré en neuf tranches et T_Panel_Card pour les encarts |
| Texte | Ivoire #F1F4EA, secondaire #B9CDD0. Aplat sombre derrière chaque texte, y compris sur décor clair |
| Action principale | Ambre #F4C76A, texte sombre. Une seule commande remplie par écran |
| Focus | T_Btn_Primary_Focus et T_Focus_Ring, curseur triangulaire et libellé. Contrôler la teinte avec la texture réelle |
| État | G1 orange avec II, G2 bleu avec III, arrivée vert d’eau avec coche, danger rouge avec T_Icon_Warning. Toujours un mot ou symbole |
| Usure | MI_UI_Overlay_Wear aux bordures seulement. MI_UI_Overlay_Fx sur la vitre du CRT uniquement, coupé en effets réduits |

## 2. WBP_MainMenu — Voir le poste avant de jouer

~~~
  SÉCURITÉ CIVILE   /   AILE B                         POSTE 01

  LOCKDOWN.EXE                         ┌──────────────────────────┐
  Une nuit pour évacuer cinq personnes.│    lumière du moniteur   │
                                       │                          │
  ▶  PRENDRE MON POSTE                 │       CRT     ▥          │
     Commandes                         │                          │
     Effets réduits          Non       │    G1 II       G2 III    │
     Crédits                           │    deux talkies éclairés │
     Quitter                           └──────────────────────────┘

  Entrée   Valider                            Échap   Retour
~~~

- Dans L_MainMenu, composer le décor indépendant avec le bureau, le CRT et deux talkies. Utiliser les coordonnées, les cibles et les lumières de la [fiche de placement 3D](13_placement_decor_menu_3D.md). Réserver les 42 % de gauche au titre. Vérifier le cadrage 16:9 et 16:10.
- Caméra fixe via Set View Target dans le PC du menu. Dégradé sombre à gauche avec panneaux superposés. Animation d’entrée du titre puis des actions par fondu court. Boutons utilisables immédiatement. SW_Amb_BasementHum discret, coupé à l’ouverture de la nuit. Aucune alarme avant le départ.
- « Prendre mon poste » appelle la même action que Jouer. « Commandes » et « Crédits » ouvrent des panneaux internes avec retour au focus initial. Le réglage des effets affiche son état réel et le conserve pendant la transition. « Quitter » ouvre une confirmation avec « Rester » sélectionné.

## 3. WBP_Intro — Apprendre avec le plan

~~~
  PRISE DE POSTE                                      5 PERSONNES

   B6 ─── B5 III ─── B4 ↑        01   Isolez le foyer de B2.
                       │         02   À l’ouverture de B4, revenez
   B1 ─── B2 ! ───── B3 II            aux radios de B1.
   VOUS                          03   Donnez un ordre par talkie.

  ▶ Guidé · B2–B3 déjà fermée            Libre · Je gère les verrous
    90 unités après le premier verrou   100 unités
~~~

Fond opaque. Réutiliser le plan du mur, ajouter les conduits en pointillés et la légende. Montrer l’effet du mode sur le plan au focus sans débiter d’énergie. Les valeurs viennent du GameMode via le GS. Déporter le rappel 1/2/3 sur le premier appel. Clic, Entrée ou validation manette → BeginShift une seule fois. Bloquer le clic résiduel sur les objets de la salle. Le chrono reste arrêté pendant la lecture.

## 4. WBP_Hud et WBP_Main3D — Jouer sans quitter la salle

- En haut à gauche, phase et objectif unique. En haut à droite, chrono, énergie et signaux. Laisser le centre libre, sauf le point de visée et le retour d’interaction. Exemple « E · Isoler G2 · −10 ». Au verrouillage, remplacer le coût par le cadenas et le temps restant.
- À l’ouverture de B4, afficher les deux lignes G1/G2 décrites dans la spec 10. En bas, réserver un emplacement distinct à l’appel avec les trois réponses et leur effet. Indiquer le relais par son coût et son gain même quand sa touche change. Un refus d’ordre ne doit pas chasser l’appel.
- Sur le mur en lecture seule, plan des six zones à gauche, état détaillé des groupes et historique court à droite. Aucun bouton factice. Au choix final, indiquer le temps restant, les deux conséquences et le choix automatique. Sur les objets physiques, rappeler « Les personnes sauvées restent les mêmes ».

### Lecture de la maquette HUD et mur

Le sélecteur de démo montre la prise de poste, un ordre refusé pendant un appel, puis l’arrivée partielle. Les états et les valeurs sont des exemples. Les boutons de prévisualisation sont extérieurs aux deux écrans de jeu.

| Élément | Ancrage de référence à 720p | Source à relier |
|---|---|---|
| Objectif HUD | Haut gauche, marge 36 px, bloc de 535 px | Phase et consigne publiées par le GM |
| Chrono, énergie, signaux | Haut droite, marge 36 px | Temps restant, Energy et RelayCount du GS |
| Action visée | Sous le réticule, centré sur X, à Y≈395 | Objet visé et interaction permise |
| Deux lignes de groupe | Bas gauche, marge 36 px, largeur 410 px | Statuts GS et dernier résultat d’ordre |
| Appel et réponses | Bas droite, marge 36 px, largeur 604 px | Appel courant et choix de DT_Events, coûts et gains du GM |
| Plan mural et suivi | Deux colonnes, environ 690 et 480 px, marge 42 px | Zones, portes, position du joueur et état des groupes |

Sur le plan, la flèche part de la zone d’origine vers B4 quand le statut vaut Moving. Elle indique un trajet connu. À Evacuated, placer le marqueur à B4. Pour Dead, retirer le marqueur et laisser « Contact perdu » dans la ligne de statut. La maquette représente un joueur à B1. En jeu, placer son repère sur la zone publiée par le GS. Les trois compteurs reprennent le résultat du GM dès qu’il est disponible et le statut des groupes pendant la nuit. Un personnage en marche reste compté dans l’aile.

## 5. WBP_Pause et WBP_End

**Pause.** Geler la nuit et le retour caméra. Voile sombre, colonne gauche « Reprendre / Commandes / Effets réduits / Recommencer / Menu principal ». À droite, recopier l’objectif et l’état des groupes. Reprendre a le focus. Confirmer avant d’abandonner la nuit. Échap ferme d’abord le sous-panneau. Réactiver la souris de jeu sans saut de caméra.

**Bilan.** Exemple d’une évacuation partielle, sans décision à l’aube.

~~~
  RAPPORT DE NUIT                           2 SIGNAUX SUR 3
  3 personnes à B4

  G1  II     2 personnes    Contact perdu en B3
  G2  III    3 personnes    Arrivée confirmée à B4

  À B4     3             Dans l’aile     0          Perdus     2
  Aucun choix à l’aube · un signal manquait.

  ▶ Rejouer                 Menu principal             Crédits
~~~

Utiliser les totaux du GM. Si la zone de perte n’est pas connue, écrire « Contact perdu ». Si les cinq personnes sont vivantes et aucune n’est arrivée, afficher « Évacuation manquée · 5 dans l’aile ». Si trois relais ont ouvert le choix, afficher séparément serveur, décision et conséquence. Remplacer les microcrédits par une page lisible accessible depuis le menu et le rapport. Animer une seule fois l’apparition des lignes, sans bloquer Rejouer. Son court de confirmation ou alarme atténuée en cas de perte totale.

## 6. Montage Blueprint et validation

| Propriétaire | Variable | Type | Défaut |
|---|---|---|---|
| WBP_ActionButton proposé | Label, Hint | Text | vide |
| WBP_ActionButton | IsPrimary, HasFocusVisual | Boolean | false |
| PC_Lockdown | ActivePanel | Name | None |
| PC_Lockdown | ReturnFocus | Widget Object Reference | None |
| PC_Lockdown | TransitionPending | Boolean | false |
| WBP_End | ReportShown | Boolean | false |

1. **Composant réutilisable.** Button → Overlay → Image, Text, icône. Affecter les textures T_Btn_Primary_Default, Hover, Pressed et Disabled au style. OnHovered ou OnAddedToFocusPath → RefreshStyle → contour et SW_UI_Hover une fois. OnUnhovered ou OnRemovedFromFocusPath → relire focus et survol. OnClicked → dispatcher OnActivated → SW_UI_Click unique. Un bouton désactivé expose son motif à côté du bouton.
2. **Navigation.** PC.ShowPanel → stocker le focus précédent → afficher le panneau → Set Input Mode UI Only → Set User Focus sur le premier bouton. OnActivated → PC.HandleMenuAction → GM pour les actions de partie et GS pour la préférence d’effets. Le PC gère le rendu et les entrées. Protéger Start et Replay des doubles validations avec TransitionPending, réinitialisé à l’arrivée ou sur échec. Retour → restaurer ReturnFocus si valide.
3. **Jeu.** Construct → Bind Event à GS.OnStateChanged → Refresh immédiat. Jouer les animations UMG seulement sur changement. Destruct → délier. Rapport final sur état terminé hors choix actif. Réinitialiser ReportShown au rejeu. Aucun Event Tick ou liaison de propriété par image.
4. **Recette.** Parcourir tous les menus souris débranchée, puis à la souris et à la manette si disponible. Vérifier le focus après retour, le maintien des effets réduits, les accents, les trois résolutions et le silence de la simulation en pause. Relancer trois parties de suite. Aucune superposition de sons ni de textes. Tester le cas d’un appel actif à la pause et le retour depuis les crédits.

**Ordre de production.** Réaliser d’abord WBP_ActionButton et le menu principal, puis l’intro avec le plan partagé, le HUD, la pause et le bilan. Garder le décor fixe si les animations nuisent à la lecture. Tous les visuels proposés réemploient les ressources du projet ou des formes UMG simples.

## 7. Cotes de montage à 1280 × 720

Dimensions en pixels à l’écran. Les coordonnées partent du coin supérieur gauche de la référence 16:9. Utiliser des conteneurs ancrés et vérifier l’échelle DPI du projet. Les mesures du tableau sont des cibles de composition pour la maquette. En cas de débordement, laisser le texte revenir à la ligne et faire croître le conteneur.

| Écran | Bloc | X | Y | Largeur | Hauteur |
|---|---|---:|---:|---:|---:|
| Menu | Titre et phrase de présentation | 64 | 117 | 460 | 136 |
| Menu | Colonne des cinq actions | 64 | 274 | 368 | 308 |
| Menu | Cadrage CRT et deux talkies | 536 | 75 | 680 | 552 |
| Menu | Barre des commandes | 64 | 636 | 1152 | 36 |
| Intro | Titre | 64 | 53 | 1152 | 60 |
| Intro | Plan des zones | 64 | 142 | 540 | 288 |
| Intro | Trois consignes | 652 | 142 | 564 | 288 |
| Intro | Carte Guidé | 64 | 484 | 560 | 116 |
| Intro | Carte Libre | 656 | 484 | 560 | 116 |
| Intro | Barre des commandes | 64 | 636 | 1152 | 36 |

- **Menu à 720p.** Titre à 60 px et corps à 21 px. Chaque action mesure 52 px de haut avec 12 px d’écart vertical, ce qui donne 308 px. Libellés de 23 px et marge intérieure de 16 px. Le dégradé protège la colonne gauche jusqu’à X=524. Éclairer les boutons et l’antenne des radios dans la moitié droite du plan. Vérifier que les deux talkies se distinguent au premier regard.
- **Intro à 720p.** Titre à 38 px, consignes à 22 px, légende à 18 px. Cinq passages physiques tracés en continu. Donner une légende aux deux conduits si le plan les affiche. Les cartes Guidé et Libre montrent la décision en première ligne et l’énergie attendue en seconde. L’aide à la validation figure en pied et s’adapte au périphérique actif.
- **États du bouton.** Au repos, fond ardoise pour les actions secondaires et ambre pour l’action principale. Au survol, éclaircir le fond. Au focus clavier ou manette, ajouter une bordure de 2 px et le triangle. À l’appui, utiliser la texture Pressed et garder la taille de la zone cliquable. Désactivé, conserver un libellé lisible et expliquer le motif si nécessaire. Le focus reste discernable en niveaux de gris.
- **Contrôle de la maquette.** À 720p, toutes les actions se voient sans défilement. Les panneaux Commandes et Crédits peuvent défiler seuls si leur contenu dépasse. Vérifier également le retour du focus sur l’action d’origine et l’état du réglage Effets réduits après l’ouverture de la carte.
