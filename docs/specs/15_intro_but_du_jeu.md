# Spec 15 · Intro : rendre le but du jeu lisible

**Constat.** Un premier essai a conclu : « Je ne comprends pas le but du jeu ». Le but existe dans la [spec 09](09_parcours.md) mais n'est pas dit au joueur : l'intro actuelle (`WBP_Intro`) donne les touches et les consignes, pas la raison d'agir. Le texte actuel de `WBP_Intro` n'est pas dans `docs/` : à relire dans l'éditeur avant de le remplacer.

**But du jeu, en une phrase.** Cinq personnes sont piégées dans l'aile pendant qu'une infection se propage. Verrouille les bonnes portes, puis guide-les par radio jusqu'au sas B4 avant l'aube.

## 1. Texte d'intro proposé (`WBP_Intro`)

| Ligne | Texte | Rôle |
|---|---|---|
| Titre | « Cinq personnes comptent sur vous. » | Enjeu |
| 1 | « Une infection se propage dans l'aile. Vous êtes le technicien de nuit. » | Situation |
| 2 | « Verrouillez les portes pour ralentir l'infection. Chaque verrou coûte de l'énergie. » | Première action |
| 3 | « Quand B4 ouvre, donnez l'ordre aux radios : G1 et G2 courent vers le sas. » | Seconde action |
| 4 | « Tenez jusqu'à l'aube. Un groupe à B4 est sauvé. » | Condition de réussite |
| Légende | « Déplacement ZQSD · Agir : E · Viser avec le réticule » | Touches, en pied et plus petit |

Ton sobre, français, une idée par ligne. Les touches passent en pied de page : elles ne sont pas le but.

## 2. Rappel du but pendant la partie

| Phase | Objectif HUD proposé |
|---|---|
| Contenir (0–45 s) | « Verrouillez les portes · B4 ouvre dans N s » |
| Évacuer (45–120 s) | « B4 est ouverte · E sur un talkie pour sauver G1 ou G2 » |

Le second texte est déjà celui du HUD actuel. Seul le premier change, pour nommer la raison (B4) plutôt que la relève. Garder les valeurs de durée dans `DT_Balance`, jamais en dur.

## 3. Bilan
Ajouter sous le titre une phrase de lecture : « Sauvés = arrivés à B4. Dans l'aile = encore en vie, pas évacués. Perdus = morts. » Ne change pas les compteurs ni leur somme (cinq).

## 4. Variables et fonctions
Aucune variable ni fonction nouvelle. Texte seulement dans `WBP_Intro`, le texte d'objectif de phase publié par le GameMode et `WBP_End`. Pas d'Event Tick.

## 5. Juice
Visuel : l'intro garde le plan des cinq passages. Surligner brièvement B4 en vert sur le plan à la ligne 3. Sonore : aucun ajout.

## 6. Test
- Un débutant lit l'intro sans aide orale, puis répond à : « À quoi sert le jeu ? ». Réponse attendue : sauver les gens en les menant à B4.
- Il pointe sur le bilan les personnes sauvées, restantes et perdues.
- Relever le premier endroit où il hésite ([feuille de relevé](../releve_test_debutant.md)).
- Régression : le texte de l'intro tient à 1280 × 720 sans masquer les boutons.
