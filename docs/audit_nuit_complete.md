# Audit de la nuit complète — LOCKDOWN.EXE (mode B)

Date : 18 décembre 2026, branche `dev`, paquet `Lockdown-Build-D` (exe), fenêtre 1280×720.

## Méthode et limites

- **Exe (réel)** : quatre nuits jouées à la souris et au clavier. J'ai atteint le talkie, ordonné à G1 et G2, répondu à un appel (touche 2) et lu trois bilans (Silence radio ×2, Évacuation). Captures : `docs/captures/nuit_*.jpg`.
- **Non vu dans l'exe** : les 3 signaux, le choix de l'aube, Serveur sauvé, B6 sacrifié. La caméra à la souris et la marche sont trop imprécises par pilotage automatique ; je n'ai pas pu poser un verrou sur un levier de porte. Ces points reposent sur les tests PIE déjà passés (`b_test`, `choice_test`, `d_test`).
- **Simulations PIE** : `tools/tests/n_sim.py`, nuit complète à temps dilaté, 6 parties par politique, règles réelles du GameMode (pas une réimplémentation). Une première série était faussée par mon harnais (verrous rebasculés chaque seconde) : écartée, seules les séries corrigées sont citées. L'échantillon est petit : les moyennes valent à ± 1 survivant.

## Ce qui marche

1. **Consignes d'intro lisibles** : trois étapes, vocabulaire simple, coûts chiffrés (10 u, 3 u).
2. **Plaque du talkie** : « G2 · E : GUIDER VERS B4 · CHANCE 20 % », lue en vrai ; la chance bouge (20, 30, 10 %) et le sous-titre dit « refuse / réessayez » (`nuit_talkie_chance.jpg`).
3. **Plaque « B4 FERMÉE · relève dans 17 s »** : elle donne l'échéance de la phase 1 (vue en vrai).
4. **Bilan** : titre, survivants/perdus, texte de fin, signaux et temps (`nuit_bilan_evacuation.jpg`, `nuit_silence_passif.jpg`). Il est cohérent avec les groupes réels.
5. **Réponse radio à la touche 2** : énergie 90 → 78, signaux 1/3, « Signal reçu par le central ».
6. **Le jeu se gagne** : en simulation, deux verrous bien choisis (B2-B3 et B1-B5), trois relais et des ordres dès 46 s donnent 5 survivants sur 5 avec 3 signaux (6 parties sur 6).

## Défauts, par gravité

### G1 — Le joueur ne peut pas deviner quelles portes fermer (bloquant pour un nouveau joueur)
- Preuves (simulation, équilibrage d'avant correctif) : sans verrou mais avec ordres dès 46 s, 3,7 survivants sur 5 ; B2-B3 seul : 3,7 ; **B2-B3 + B1-B5 : 5,0**. Les deux verrous utiles ne sont pas indiqués ; l'intro disait seulement « fermez des portes ».
- Dans l'exe, nuit passive (aucun verrou) : SILENCE RADIO à 66 s et à 72 s ; G2 « PERDU » à 48 s, donc avant que B4 s'ouvre à 45 s.
- Correctif appliqué : l'intro dit « L'infection part de B2 : fermez d'abord B2-B3 et B1-B5 ».

### G2 — L'énergie est trop juste pour sceller et relayer
- Avec verrou de 20 s pour 10 u, sceller deux portes jusqu'à 46 s coûte 60 u ; trois relais coûtent 36 u ; il reste 6 à 14 u de 100 (`n_sim_fix` : `v_b23_b15_appels`). Une erreur de verrou et la partie passe à 0 u, où tout est refusé sans que le joueur voie pourquoi.
- Correctif appliqué : `DoorHoldSeconds` 20 → 25 (DT_Balance). Simulation : 6 parties sur 6 en 5/5 avec 3 signaux et **26 u restantes** (contre 5/6 et 6 à 14 u à 20 s).

### G3 — Le disjoncteur ressemble à un levier de porte et ne fait rien
- Dans l'exe, le levier jaune au pied du bureau (ouest de B1) est `Disjoncteur`, sans effet en mode B ; je l'ai pris pour un levier de porte et j'ai perdu une partie à le viser. Les vrais leviers sont sur les murs des zones.
- Corrigé (18/12, soir) : l'acteur `Disjoncteur` est retiré de `L_Night1_3D` ; le mur ouest est vide dans l'exe reconstruit.

### G4 — Les phases 45–120 s et l'aube ne sont jamais jouées par un bon joueur
- Dès que G1 et G2 sont évacués, la nuit se termine (aube anticipée) : toutes les parties réussies finissent entre 48 et 56 s dans la simulation. L'« aube à 120 s » n'arrive que pour un joueur passif.
- Pour le choix de l'aube, il faut déjà 3 signaux avant 48 s (appels à 0, 6, 18, 33 et 48 s environ), donc répondre à tous les appels : c'est très exigeant, la lecture « 3 signaux » demande ≈ 36 u en plus des verrous.
- Corrigé (18/12, nuit) : la fin anticipée n'a lieu que si tous les groupes sont morts ou si 3 signaux sont relayés (`CheckEarlyEnd`). Avec des évacués et moins de 3 signaux, la nuit va à 120 s et les appels continuent (DT_Events : 63, 78, 93, 108, 126 s…). Non mesuré en simulation depuis ce changement.

### G5 — Les parties se jouent en 30 à 60 s pour un joueur peu sûr
- Simulation, passif : 0,8 survivant sur 5, mort de G1 entre 32 et 118 s ; dans l'exe, silence radio à 66-72 s. Le joueur qui n'a pas posé de verrou avant 20 s ne peut plus rien sauver.
- En simulation, G1 meurt dès 32 s dans certaines parties passives : la propagation est plus rapide que « 10 % par pas » ne le laisse attendre (règle de propagation non relue en détail, à vérifier).

### G6 — Chance d'obéir faible au moment décisif
- Dans l'exe, à 92 s après le début, G2 a 20 %, puis 30 %, puis 10 % : chaque essai coûte 3 u (rendus en cas de refus, d'après le journal) mais le joueur enchaîne sans savoir quand attendre. L'ordre fonctionne : G1 accepté au 3e essai, G2 évacué dans la partie qui a donné 3 survivants.
- Pas de correctif : lisible, mais la valeur de moral de départ de G2 (65) est basse.

### G7 — Lisibilité visuelle
- La plaque du talkie était en partie masquée par l'écran du bureau (`nuit_plaque_talkie_cachee.jpg`). Corrigé : plaque relevée de 51 cm et avancée de 35 cm vers le joueur, lisible sur le mur (`nuit_plaque_talkie_haute.jpg`). Le rouge sur rouge d'une zone infectée n'est pas traité.
- Le texte des crédits du bilan est minuscule à 720p.

### G8 — Autres constats
- **Cas de blocage** : énergie à 0 = verrous, relais et ordres refusés. Relu en PIE (départ à 0 u) : l'ordre radio affiche « Énergie insuffisante pour transmettre. » et le levier « REFUSÉ - Énergie insuffisante » ; il n'y a pas de message permanent « énergie épuisée » quand le joueur n'agit pas (non ajouté : demande de modifier les graphes de `BP_DoorLever` et `BP_RadioHandset`, jugé trop risqué avant le gel).
- **Fin « Silence radio »** : texte clair (« verrouillez les portes pour retarder l'infection »).
- **Son** : non évalué (pas d'écoute possible dans cette session).
- **Clic dans la fenêtre** : le premier clic donne le focus ; avant, ZQSD et E sont sans effet. Un joueur qui clique sur COMMENCER n'a pas ce problème.

## Verdict

Le noyau est cohérent et se gagne, mais un nouveau joueur perd presque toujours, faute de savoir quelles portes fermer, et l'énergie ne pardonne aucune erreur. Les deux correctifs retenus (consigne d'intro, verrou 25 s) sont petits et vérifiés en simulation ; le reste est listé ci-dessus pour décision.
