# Prompt de reprise corrigé (version du 18/12/2026, après vérification)

Tu reprends LOCKDOWN.EXE, un jeu de gestion de crise en première personne sous Unreal Engine 5.8, en Blueprints. Dépôt : C:\Users\6336749\Desktop\lockdown-exe, branche dev. Projet : LockdownExe\LockdownExe.uproject. But : livrer une partie complète en mode B (carte L_Night1_3D), du menu au bilan et à Rejouer, le 20/12 à 22 h (version prête à 18 h). Le mode A (L_Night1) reste le repli.

## À lire d'abord
AGENTS.md, docs\guide_rendu_20_decembre.md, docs\specs\09_parcours.md (référence des règles), docs\journal.md (entrées des 17 et 18/12), docs\fiches_unreal_etape_A.md, docs\audit_jouabilite.md, docs\passation_assets_claude.md, docs\credits_assets.md, data\DT_Balance.csv. Le storyboard (lockdown_storyboard.html) guide le visuel ; pour les règles, la spec 09 prévaut. À l'expiration du choix final, l'issue est « Serveur sauvé » (le storyboard indique encore « Évacuation »).

## État réel (18/12, 00 h 45)
- **Étape A faite et commitée (7eb8c18)** : `DawnChoiceSeconds`, `E_NightPhase`, `E_FinalChoice`, variables du GameState, `OnPhaseChanged`, `SetPhase`, `OpenExit` (B4 à 45 s), nuit de 120 s.
- **Étape B faite et commitée (f3682d4)** : `CheckEarlyEnd`, `TickChoice`, `RequestFinalChoice`, phase Ended. Tests PIE `passive`, `early`, `choice_sac`, `choice_timeout`, `relay`, plus `a_test`, `modeA`, `s5_test` : PASS.
- **Reste à faire : étape C** (salle et présentation), puis D (recette et livraison).
- Les `.uasset` sont modifiés par script avec la dérogation du propriétaire : sauvegarde dans `%TEMP%\lockdown_s4\bk_*` avant chaque édition. Sans dérogation, fournis une fiche (chemin de l'asset, variables, ordre des nœuds, valeurs, test).
- `story_test.py` (hors dépôt) est périmé (nuit de 180 s, relève à 70 s) : utilise `a_test.py` et `b_test.py` (mode B, propagation 0) ou la recette manuelle du guide.
- Garde hors commit : scripts Python, `LockdownExe.uproject` local, `WBP_*` et `BP_RadioHandset` modifiés en cours. Commits ciblés seulement.

## Règles de gameplay à respecter (spec 09)
- Radio : deux talkies `Radio_G1` et `Radio_G2` ; E sur un talkie guide ce groupe vers B4. Les touches 1/2/3 répondent aux appels entrants, jamais hors appel. Chaque relais accepté coûte `RelayCost` (12) et ajoute 1 à `RelayCount`.
- Fins : « Silence radio » (aucun survivant), « Évacuation » (moins de 3 relais), « Serveur sauvé » (choix « Préserver » ou expiration des 30 s), « B6 sacrifié » (choix « Sacrifier »). Le nombre de survivants ne change pas.
- Objets du choix final : `BP_ServerRack` (Preserve) et `BP_B6Breaker` (Sacrifice), distincts de `BP_Breaker` (disjoncteur général, sans effet en mode B, sens à décider).
- Écran en mode B : objectif, chrono, réticule, invite contextuelle, sous-titres radio. Le mur d'écrans est en lecture seule (zones, groupes, énergie, signaux). Plus de boutons de gestion.
- Règles dans GM_Lockdown, état dans GS_Lockdown, entrées dans PC_Lockdown ; dispatchers et timers, jamais d'Event Tick pour l'interface.

## Ordre de reprise
1. **Étape C, présentation** : retirer du mur d'écrans les boutons de réponse et de guidage de `WBP_Main3D` et afficher `ObjectiveText` et le temps restant ; compte à rebours du choix (`ChoiceRemaining`) ; `BP_ServerRack`, `BP_B6Breaker` et leurs étiquettes de conséquence ; plaques « Bx ↔ By » à 14 cm sur les sept leviers et sur le plan ; sons du tableau §9 de la spec ; lumière d'aube ; `ReduceEffects` (test 9) ; pause Échap (Reprendre, Recommencer, Quitter) ; `WBP_End` unique pour les quatre fins avec crédits ; carte par défaut (décision du propriétaire : `L_Night1_3D`).
2. **Décor** après validation du parcours : `server_rack.glb`, quelques modules de `01_Reception\CouloirFab`, panneaux, chariot ; extérieur et Niagara facultatifs. Vérifier crédits et provenance (levier CC BY 4.0, bureau `90s_stylized_office` à documenter).
3. **Étape D, recette** : joue les quatre fins, vérifie le mode A, passe les dix tests de la spec 09, puis empaquette depuis une copie propre, extrais le paquet ailleurs et joue une nuit complète depuis le .exe. Prépare README, crédits, journal, capture et vidéo.

Après chaque étape : une partie doit aller du lancement au bilan puis redémarrer. Consigne résultats, tests restants et blocages dans docs\journal.md.
