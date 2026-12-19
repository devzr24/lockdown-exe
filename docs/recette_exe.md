# Fiche de recette de l'exécutable

Lancer `LockdownExe.exe` depuis le paquet à livrer, hors de l’éditeur, en 1280 × 720 si possible. Noter le dossier du paquet, le commit source s’il est connu, la date et la résolution. Pour chaque défaut, indiquer le résultat observé et l’heure de jeu.

## A. Parcours obligatoire (à refaire après chaque correctif)

| N° | Action | Résultat attendu | Résultat |
|---|---|---|---|
| A1 | Lancer l'exe | Menu principal : JOUER, EFFETS RÉDUITS, QUITTER ; curseur visible | |
| A2 | Cliquer JOUER | Écran de consignes, puis Entrée démarre la nuit ; le chrono « AUBE DANS N s » apparaît | |
| A3 | Marcher (ZQSD), regarder (souris) | Déplacement fluide, pas de blocage dans les murs | |
| A4 | Viser un levier, E | Plaque : « VERROUILLÉE · 25 s » ; énergie −10 ; sons de levier | |
| A5 | Rappuyer sur le même levier | Son de refus, aucun coût | |
| A6 | Attendre 45 s | Objectif « B4 ouverte… », porte B4 qui s'ouvre, son | |
| A7 | Viser un talkie, E | Plaque « CHANCE N % » ; ordre accepté ou « refuse, réessayez » | |
| A8 | Répondre à un appel radio (1, 2 ou 3) | Compteur de signaux +1 sur Relais, énergie −12 | |
| A9 | Échap en jeu | Menu pause ; le chrono est figé ; REPRENDRE reprend | |
| A10 | Aller jusqu'à l'aube | Lumières blanc chaud ; le bilan s'affiche | |
| A11 | REJOUER depuis le bilan | Nouvelle nuit, compteurs et chrono remis à zéro | |
| A12 | QUITTER depuis le menu | Le jeu se ferme | |

## B. Bilan et décisions à l’aube

| N° | Scénario | Fin attendue | Résultat |
|---|---|---|---|
| B1 | Lancer en guidé, puis laisser la nuit se terminer sans agir | À B4 = 0. ÉVACUATION MANQUÉE s’il reste des personnes dans l’aile, SILENCE RADIO si les cinq sont perdues. Les trois compteurs totalisent cinq | |
| B2 | Trois signaux relayés, ne pas choisir | Compte à rebours de 30 s, puis SERVEUR SAUVÉ | |
| B3 | Trois signaux, viser le serveur et E | SERVEUR SAUVÉ | |
| B4 | Trois signaux, viser la commande B6 et E | B6 SACRIFIÉ | |
| B5 | Faire évacuer les deux groupes avant 120 s avec trois signaux | Aube anticipée, puis choix final | |
| B6 | Laisser mourir les deux groupes | SILENCE RADIO | |

## C. Garde-fous (spec 09, tests 6 à 9)

| N° | Essai | Résultat attendu | Résultat |
|---|---|---|---|
| C1 | E sur le serveur avant l'aube | Aucun effet, étiquette « verrouillée » | |
| C2 | Énergie à moins de 12, répondre « Relais » | Refus sans coût, signaux inchangés | |
| C3 | Effets réduits activé | Plus de clignotement ; objectif et chrono lisibles | |
| C4 | Appuyer deux fois sur un choix final | Un seul choix pris en compte | |

## D. Première partie d’un débutant en guidé

[Feuille de relevé à remplir pendant l’essai](releve_test_debutant.md).

Laisser la personne lire les consignes du jeu puis jouer une nuit. Prendre le début de la nuit comme t=0. Garder la propagation du paquet de recette à 0,08 pour cette comparaison. L’observateur note les événements. Si le testeur demande de l’aide, relever la question avant de l’aider et marquer la suite comme assistée.

| Mesure | À relever | Résultat |
|---|---|---|
| Premier verrou utile | Temps du verrou confirmé de B1–B5. Cible avant 20 s. Une visée ou une tentative refusée ne compte pas | ___ s / non atteint |
| Retour aux radios | Heure d’ouverture de B4 et heure à laquelle le joueur vise un talkie à portée. Cible dans les 10 s suivant l’ouverture. Si aucun groupe n’attend d’ordre, indiquer « non applicable » et le motif | Ouverture ___ s / talkie ___ s / écart ___ s |
| Premier point d’hésitation | Heure, pièce, objet ou texte regardé, action tentée. Noter une phrase spontanée si elle aide à comprendre | ___ |
| Compréhension du bilan | Demander « Combien ont atteint B4 ? Combien sont encore dans l’aile ? Combien sont perdues ? » Comparer avec l’écran | Réponse ___ / ___ / ___ · Affiché ___ / ___ / ___ |

Si un retour en B1 rencontre une porte B1–B2 verrouillée, relever le message et la présence éventuelle d’une flèche à travers la porte. Si cette situation ne se produit pas, la vérifier lors d’un essai séparé. Capturer le bilan et, si possible, le premier endroit où le joueur s’est arrêté ou a changé de direction. Le [protocole avant gel](recette_avant_gel.md#2-guidage-court) détaille le parcours attendu.

## E. Technique

- Erreurs D3D12 « pipeline state » au démarrage : oui / non (copier le texte).
- Fluidité : images par seconde approximatives dans B1.
- Manette : marche, visée, bouton d'action (à confirmer, non testé).

## F. Identifier le nouveau paquet à partager

Le contrôle porte sur **un même dossier Windows**, avec le guidage, les deux lignes du HUD et le bilan. Indiquer le commit de départ et les éventuelles modifications Unreal incluses en plus. Pour un paquet construit pendant que le guidage est en cours de correction, préciser si la plaque RADIOS et le message de porte bloquée sont inclus.

| À relever à la livraison | Valeur |
|---|---|
| Commit source et éventuels changements Unreal hors commit | ___ |
| Dossier Windows complet et lien direct vers `LockdownExe.exe` | ___ |
| Contrôle de la propagation dans les données de la version construite | 0,08 / autre : ___ |
| Résultat du mode libre et de la régression | ___ |
| Corrections du retour en B1 incluses | Plaque à hauteur de regard : ___ · Message de blocage : ___ |

Pour un contrôle rapide de l’exe, lancer une nuit guidée puis prendre une capture après l’ouverture de B4. Elle doit permettre de regarder les deux lignes G1/G2 et la consigne de retour. Faire une seconde capture à l’entrée de B1 si la plaque a été montée ou déplacée. Relever ensuite les trois compteurs au bilan. Un passage verrouillé peut être contrôlé sur un essai séparé. Indiquer « PIE » pour tout résultat obtenu uniquement dans l’éditeur. [Contrôles et captures du paquet D](recette_avant_gel.md#second-contrôle-du-paquet-d-2026-12-19)

**Référence de comparaison.** Le contenu du paquet D sur le Bureau, côté fichier `LockdownExe-Windows.utoc`, date du 19 décembre à 10 h 45, avant le commit HUD `36f1858`. Le témoin de retour est la [capture à l’entrée de B1](captures/paquet_D_ouverte_entree_B1_vers_radios.jpg), où le texte est coupé. Pour le nouveau paquet, reprendre le même point de vue à hauteur de regard, avec B1–B2 ouverte et un groupe encore en attente. Le témoin du bilan est le [cas 0 à B4 / 2 dans l’aile / 3 perdus](captures/paquet_D_bilan_0_2_3.jpg). Un autre tirage peut donner des effectifs différents. Comparer le sens du titre et de l’épilogue aux compteurs observés.

Partager le dossier avec ses sous-dossiers et le lien vers l’exe qui se trouve dedans. Si la reconstruction du HUD seule se termine avant le correctif de guidage, la présenter comme version intermédiaire en indiquant les changements inclus. Garder le menu 3D pour la version prévue après le gel.
