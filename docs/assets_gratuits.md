# Assets gratuits pour la version VR

Liste du 14 décembre 2026, établie à partir de recherches web. Chaque entrée est marquée :
- **Confirmé gratuit** : le résultat de recherche indiquait un prix de 0 ou « FREE ». À recontrôler sur la fiche le jour du téléchargement.
- **À vérifier** : je n'ai pas pu lire le prix. Ne pas considérer comme gratuit.

Les offres gratuites de Fab changent chaque semaine. Fab propose un filtre de prix « gratuit » et une page de contenu gratuit : la liste ci-dessous est un point de départ, pas un catalogue complet.

Pour chaque asset retenu : noter nom, lien, auteur, licence dans `docs/credits_assets.md`, et lire la licence (usage scolaire, redistribution dans un build).

## 1. Déjà gratuit avec Unreal (hors Fab)

| Élément | Usage | Statut |
|---|---|---|
| Modèle de projet **VR Template** (Blueprint) | Pawn VR, mains, téléportation, saisie | Fourni avec l'éditeur |
| Mannequins d'Unreal (Manny et Quinn) et leur squelette | Survivants simples, animations compatibles | Fournis avec l'éditeur |
| Plugin **Modeling Tools** (déjà activé dans ton `.uproject`) | Construire la salle avec des formes de base, sans acheter de kit | Gratuit |
| Matériaux, Niagara et formes de base du moteur | Hologramme, écrans, particules | Gratuits |
| Plugins OpenXR et OpenXRInput | VR | Fournis avec le moteur |

## 2. Gratuit sur Fab (confirmé dans les recherches)

| Asset | Usage | Statut |
|---|---|---|
| [FREE 90s Stylized Office pack](https://www.fab.com/listings/4883976c-e69a-44fe-bd51-df6d59395121?lang=en) | Moniteurs CRT, claviers, bureau : décor du poste | Confirmé gratuit |
| [Display Terminal](https://www.fab.com/listings/e714dc28-e41a-4303-a647-a20e9970bb68) | Terminal sci-fi simple pour la console | Confirmé gratuit (formats glb, gltf, usdz : import par Datasmith ou glTF, pas un pack Unreal natif) |
| [[FREE] Low Poly Sci-Fi Computers Demo](https://www.fab.com/listings/a51a2fe6-9dee-4866-b9e5-d230d22b6d3a?lang=en) | 4 ordinateurs et consoles rétro-futuristes bas poly | Confirmé gratuit ; démonstration d'un pack payant |
| [Industry Props Pack 6](https://www.fab.com/listings/b5603e44-e1b0-4346-9c3d-04887aa9f87d?lang=en) | Caisses, barils, cartons : décor des couloirs | Confirmé gratuit ; aucun levier ni interrupteur dedans |
| [Survival Character FREE](https://www.fab.com/listings/11d20d01-b764-4936-8163-cb20d05c369e) | Un survivant modulaire sur le squelette Epic | Confirmé gratuit ; fiche ancienne, textures 8K trop lourdes pour la VR : réduire à 1K ou 2K |
| [Free Animation Pack (Gamma Studio)](https://www.fab.com/listings/8de31c5d-93bc-4bd4-9606-ca789ce91b99?lang=en) | 24 animations de déplacement et d'interaction pour Manny/Quinn | Confirmé gratuit ; licence annoncée pour usage commercial |
| [Free Animation Pack (Animaster Studio)](https://www.fab.com/listings/542135c0-074c-4710-aab8-2accf3cacd03?lang=en) | 15 poses d'attente | Confirmé gratuit, mais rôles médiévaux : faible intérêt |

## 3. À vérifier sur Fab (prix non confirmés)

| Besoin | Candidat | Remarque |
|---|---|---|
| Leviers | [Buttons&Levers props (10 pcs, animated)](https://www.fab.com/listings/723bf505-292f-420a-a96d-fe090710ff4c?lang=en) | **Pas confirmé gratuit.** La recherche n'a trouvé aucun levier gratuit sûr |
| Levier simple | [Lever Switch](https://www.fab.com/listings/11d74004-7255-4b79-99da-1525769939fb?lang=ru) | **Payant** (0,99 selon les données de la fiche) |
| Hologramme | [Hologram Material](https://www.fab.com/listings/033878a6-c993-4821-8733-cbe2b8118180?lang=en), [Niagara Hologram Pack](https://www.fab.com/listings/deee89fc-7a07-44d1-9574-689a3475790b) | Aucun prix confirmé |
| Environnement | [JUPITER - Sci-Fi Modular Environment Kit](https://www.fab.com/listings/930196d4-132a-4a28-893a-dc8a05edf8fc?lang=en) | Aucun kit modulaire confirmé gratuit |

Où chercher ensuite : sur Fab, filtre **Prix = Gratuit** avec les mots « sci-fi interior », « lever », « hologram », « radio », « bunker », « monitor ». Les packs offerts temporairement (vente « gratuit ce mois-ci ») se réclament dans le compte : une fois réclamés, ils restent dans la bibliothèque.

## 4. Sons gratuits (hors Fab)

Tu as déjà 11 sons dans `Content/LOCKDOWN/Audio`. Pour les compléter (statique radio, alarmes, relais, combiné) :

| Source | Contenu | Licence |
|---|---|---|
| [OpenGameArt : frequency static sound effects](https://opengameart.org/content/frequency-static-sound-effects) | Statique radio | CC0 d'après la recherche |
| [OpenGameArt : alarmes et sirènes](https://opengameart.org/node/41407) | Alarmes | CC0 d'après la recherche |
| [Mixkit : radio](https://mixkit.co/free-sound-effects/radio/) et [alarmes](https://mixkit.co/free-sound-effects/alarm/) | Radio, alarmes | Licence Mixkit (gratuit, mais pas CC0 : lire les conditions) |
| [ZapSplat : Sci-Fi Radio Interference](https://www.zapsplat.com/?p=155134) | 100 effets d'interférence | Licence ZapSplat à lire (crédit demandé en version gratuite) |
| Sonniss GameAudioGDC | Grandes bibliothèques annuelles gratuites | Licence propre à chaque édition, vérifier |
| Freesound | Banque collaborative | Licence **par fichier** (CC0, CC-BY, CC-BY-NC) : éviter NC pour une vidéo publique |

## 5. À fabriquer soi-même (gratuit, aucun achat)

| Élément | Comment |
|---|---|
| Salle de contrôle et couloirs | Modeling Tools et formes de base dans l'éditeur ; un seul matériau par groupe de pièces |
| Table holographique | Un mesh de table (cylindre et plan), un matériau translucide avec Fresnel et lignes de balayage |
| Écrans CRT et scanlines | Matériaux `M_Screen` et `M_UI_Overlay` déjà spécifiés dans `04_juice.md` |
| Infection | Matériau à paramètre `Infection` (0 à 3) qui mélange bruit et couleur ; décalques simples |
| Étincelles, poussière, vapeur | Niagara (modèles intégrés au moteur) |
| Combiné radio | Cubes et cylindres assemblés, ou récupérer un modèle gratuit à vérifier |
| Haptique | Quatre assets `Haptic Feedback Effect Curve` |
| Icônes UI | Vingtaine d'icônes à dessiner ou à tirer d'un jeu d'icônes sous licence libre |
| Silhouettes des survivants | Mannequin Manny/Quinn en matériau uni (pas besoin de personnage réaliste) |

## 6. Ce que cette liste ne couvre pas, et conséquences

- **Aucun kit de salle modulaire gratuit confirmé.** Il faudra soit construire la salle avec Modeling Tools, soit acheter un pack (voir [assets_fab.md](assets_fab.md)).
- **Aucun levier animé gratuit confirmé.** Un levier se fabrique avec deux cylindres et une rotation d'axe dans un Blueprint.
- **Aucun combiné radio gratuit confirmé.**
- **Quixel Megascans** : je n'ai pas vérifié si les surfaces sont toujours gratuites sur Fab. Vérifier la fiche et les conditions.
- Les assets gratuits d'une même source se mélangent mal : garder une palette limitée (fond sombre, vert, ambre, rouge) pour unifier visuellement avec des matériaux uniformes.

## 7. Plan d'import minimal à 0 euro

1. VR Template, Manny et Quinn, Modeling Tools.
2. FREE 90s Stylized Office pack, Display Terminal, Low Poly Sci-Fi Computers Demo : poste de contrôle.
3. Industry Props Pack 6 : décor de couloir.
4. Free Animation Pack (Gamma Studio) : marche et interaction des survivants.
5. Sons CC0 pour la statique et les alarmes.
6. Tout le reste en matériaux et Blueprints faits dans le projet.
