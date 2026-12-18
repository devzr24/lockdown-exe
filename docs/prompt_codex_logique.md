# Prompt Codex : logique et rendu de LOCKDOWN.EXE

Prompt à coller dans Codex pour visualiser le jeu (storyboard et maquettes). Version du 17 décembre 2026.

---

Tu es directeur artistique et game designer. Je développe LOCKDOWN.EXE, un jeu de gestion de crise en 3D à la première personne (Unreal Engine 5, PC, clavier/souris ou manette). Je veux que tu me fasses VOIR le jeu : un storyboard visuel en une page HTML autonome (`lockdown_storyboard.html`, SVG et CSS, sans dépendance externe), avec 7 scènes numérotées, chacune accompagnée d'une légende de 2 lignes. Ton sobre, en français.

## Identité
Titre : LOCKDOWN.EXE. Phrase d'accroche : « Tu ne peux pas tout fermer. »
Tu es le technicien de nuit d'une aile souterraine infectée. Chaque porte que tu verrouilles protège un groupe de survivants et en condamne un autre. Tension lente, silence, bruit de relais, radio qui grésille. Une seule nuit, 2 min 30 de jeu, une fin claire.
Style : réalisme sobre, industriel, éclairage faible, écrans CRT vert phosphore, infection qui vire les lumières au rouge, interface qui se dégrade (bruit, scanlines) quand l'infection gagne. Palette : noir charbon, gris béton, vert phosphore (#3CFF8A), jaune d'alerte, rouge infection.

## Principe d'interface (important)
AUCUN menu ne gère la partie. Le joueur agit dans le monde 3D, avec des objets physiques. L'interface se limite à :
- un menu principal : Jouer, Options (réduire les effets, volume), Quitter ;
- une pause (Échap) : Reprendre, Recommencer, Quitter ;
- une ligne d'objectif discrète en haut de l'écran (une phrase + le temps restant), qui change à chaque acte ;
- un petit réticule, et une invite « E : verrouiller » quand on vise un objet.
Tout le reste est diégétique : l'information est lue sur des objets de la salle, l'action se fait en les utilisant.

## La salle de contrôle (3D)
Le joueur apparaît dans la salle B1. Autour de lui :
- **Mur d'écrans** (lecture seule, aucun bouton) : plan des six zones B1 à B6, couleur selon l'infection (blanc, jaune, orange, rouge), points pour G1 et G2, grand chrono « relève dans N s ».
- **Sept leviers de porte** sur les murs, un par porte. Visés + E : la porte se verrouille 20 s (coût d'énergie), la lampe du levier passe au rouge et clignote 2 s avant la fin du verrou.
- **Tableau électrique** avec un gros voyant de jauge d'énergie ; une aiguille ou une rangée de LED se vide à chaque action.
- **Combiné radio** posé sur le bureau, qu'on prend en main. Maintenir une touche pour parler, puis 1 = guider G1, 2 = guider G2 vers la sortie B4. Les appels entrants font clignoter la DEL et jouent un grésillement ; on répond avec 1, 2 ou 3, les trois réponses s'affichent en sous-titres comme une conversation radio. Afficher la chance d'obéir (le moral).
- **Fin de nuit** : deux commandes physiques, à gauche le baie serveur « Préserver les preuves », à droite le disjoncteur de B6 « Sacrifier B6 ». Le joueur marche jusqu'à l'une des deux.

## Le parcours en trois actes
1. **Prise de poste (hors chrono)** : écran d'intro de 4 lignes : objectif (faire sortir G1 (2 personnes) et G2 (3 personnes) par B4 avant l'aube), puis comment verrouiller une porte, comment utiliser la radio. Entrée pour commencer.
2. **Acte 1, Contenir (0 à 45 s)** : la zone B2 est déjà infectée. Le joueur verrouille les portes pour ralentir la propagation. Objectif affiché : « Fermez les portes. Relève dans N s. »
3. **Acte 2, Évacuer (45 à 120 s)** : B4 s'ouvre avec un son fort et la porte coulisse. Objectif : « B4 ouverte : guidez G1 et G2. » Le joueur envoie les ordres radio ; les groupes marchent à vue sur le mur d'écrans ; une zone au niveau 3 est mortelle.
4. **Acte 3, Aube (120 s)** : lumière qui vire au blanc chaud. Si au moins 3 signaux radio ont été relayés : choix physique (serveur sauvé ou B6 sacrifié). Sinon : évacuation simple.
Fins : « Silence radio » (aucun survivant, possible à tout moment), « Évacuation » (moins de 3 signaux), « Serveur sauvé » ou « B6 sacrifié ». Toutes mènent à un écran de bilan unique : survivants, signaux, temps, crédits, bouton Rejouer.

## Ce que je veux dans le storyboard (7 scènes)
1. Menu principal (Jouer / Options / Quitter) sur fond de salle sombre.
2. Intro de 4 lignes, style terminal CRT.
3. Vue joueur dans la salle de contrôle (acte 1) : mur d'écrans avec le plan coloré, leviers, ligne d'objectif en haut.
4. Gros plan sur un levier visé : invite « E : verrouiller », lampe rouge, jauge d'énergie.
5. Acte 2 : B4 qui s'ouvre, objectif vert, combiné radio en main avec sous-titres de l'appel.
6. Infection forte : lumières rouges, interface bruitée, un groupe « contact perdu ».
7. Aube et choix : les deux commandes physiques de part et d'autre, puis écran de bilan.
Ajoute un schéma final du parcours (prise de poste, trois actes, quatre fins) et une palette de couleurs avec les polices utilisées.

## Contraintes
Pas de menu de gestion, pas de boutons « Guider » à l'écran. Texte lisible à 4 m dans la 3D. Chaque événement a un retour visuel ET sonore (note-le dans la légende). Reste réaliste : tout doit être faisable en Blueprints Unreal.
