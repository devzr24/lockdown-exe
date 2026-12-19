# Fiche de recette de l'exécutable

Paquet à tester : `Desktop\Lockdown-Build-D\Windows\LockdownExe.exe`. Lancer l'exe hors de l'éditeur, en 1280×720 si possible. Noter le résultat de chaque essai (OK / KO) et l'heure de jeu du défaut.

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

## B. Les quatre fins

| N° | Scénario | Fin attendue | Résultat |
|---|---|---|---|
| B1 | Ne rien faire pendant 120 s | ÉVACUATION (ou SILENCE RADIO si les groupes sont perdus) | |
| B2 | Trois signaux relayés, ne pas choisir | Compte à rebours de 30 s, puis SERVEUR SAUVÉ | |
| B3 | Trois signaux, viser le serveur et E | SERVEUR SAUVÉ | |
| B4 | Trois signaux, viser la commande B6 et E | B6 SACRIFIÉ | |
| B5 | Faire évacuer les deux groupes avant 120 s | Aube anticipée, fin sans attendre | |
| B6 | Laisser mourir les deux groupes | SILENCE RADIO | |

## C. Garde-fous (spec 09, tests 6 à 9)

| N° | Essai | Résultat attendu | Résultat |
|---|---|---|---|
| C1 | E sur le serveur avant l'aube | Aucun effet, étiquette « verrouillée » | |
| C2 | Énergie à moins de 12, répondre « Relais » | Refus sans coût, signaux inchangés | |
| C3 | Effets réduits activé | Plus de clignotement ; objectif et chrono lisibles | |
| C4 | Appuyer deux fois sur un choix final | Un seul choix pris en compte | |

## D. Lisibilité (pour les testeurs extérieurs)

Sans explication pendant la partie, noter pour chaque testeur :

- Comprend-il l'objectif sans aide ? (oui / non, à quelle seconde)
- Trouve-t-il le premier levier ? Le talkie ?
- Comprend-il le coût du verrou et le choix de l'aube ?
- Lit-il la plaque d'un levier à 4 m ? Le texte du bilan ?
- Blocages : heure de jeu, action tentée, résultat, répétition chez d'autres joueurs.

## E. Technique

- Erreurs D3D12 « pipeline state » au démarrage : oui / non (copier le texte).
- Fluidité : images par seconde approximatives dans B1.
- Manette : marche, visée, bouton d'action (à confirmer, non testé).
