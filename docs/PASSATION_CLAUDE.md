# LOCKDOWN.EXE — reprise du 12 décembre 2026

## Où reprendre

Ouvrir le dossier local `C:\Users\6336749\Desktop\lockdown-exe`. Le jeu est jouable du tutoriel à l’aube. La boucle des semaines 1 à 3 fonctionne dans une interface provisoire. La semaine 4 reste à faire. La priorité du propriétaire est d’avancer le jeu en économisant les tokens. Garder les assets et la direction artistique pour plus tard.

### Protéger le travail local

- Branche `dev` du [dépôt GitHub](https://github.com/devzr24/lockdown-exe). Le commit de passation suit `453a4de` (terminal et messagerie). Les scripts temporaires et la version Windows restent sur le PC.
- Commencer par `git status -sb`, `git log -9 --oneline`, `git diff --stat` et `git diff --cached --stat`. Avant tout changement, sauvegarder les fichiers locaux modifiés et non suivis hors dépôt, y compris les binaires. Un simple diff texte ne suffit pas.
- Le commit de passation inclut le tutoriel, les fins, les Blueprints GM_Lockdown, GS_Lockdown et WBP_Main, les données S_Balance et DT_Balance, le CSV et la documentation.
- La modification antérieure de `LockdownExe/LockdownExe.uproject` remplace 5.8 par un GUID local. La laisser intacte et hors commit. Aucun reset, clean, restauration, changement de branche ou push. Éviter `git add .`. Ne jamais committer de scripts temporaires.

## Repères techniques

Lire [AGENTS.md](../AGENTS.md), [README](../README.md), [plan initial](plan-travail.md) et [architecture](specs/00_architecture.md). Le GDD annoncé dans AGENTS.md est absent de ce dossier. Le plan décrit aussi des intentions, notamment des widgets séparés. Le prototype actuel centralise l’interface dans WBP_Main.

Unreal Engine 5.8, projet `LockdownExe/LockdownExe.uproject`, carte `/Game/Maps/L_Night1`. Une nuit, poste plein écran, aucune scène 3D jouable. Blueprints uniquement. Respecter AGENTS.md qui limite les modifications aux specs et CSV et interdit de modifier les .uasset. Toute intervention sur ces assets nécessite une dérogation explicite du propriétaire. Ne jamais éditer les binaires directement. Python temporaire hors dépôt pour les tests, aucune dépendance Python dans le jeu.

- GM_Lockdown porte les règles et valide les actions du terminal et des boutons. GS_Lockdown stocke l’état. PC_Lockdown gère entrées et interface. WBP_Main écoute OnStateChanged via Bind Event, sans Event Tick. Conserver les chemins de validation communs et retirer les liaisons à la destruction.
- [Simulation](specs/01_simulation.md) et [boucle](specs/02_boucle.md) — B1 à B6, sept portes, infection de 0 à 3, caméras, énergie, évacuation vers B4. G1 attend à B3 (2 personnes, moral 100), G2 à B5 (3 personnes, moral 65). Le moral influence l’obéissance. Un refus coûte une transmission.
- [Radio](specs/03_radio.md) — 12 appels à trois choix. Soutien, relais, réserve ou silence. Un appel en attente bloque le suivant. [Terminal et messagerie](specs/03_terminal_messagerie.md) — six courriels, commandes `etat`, `verrouiller B2 B3`, `déverrouiller B2 B3`. Entrée ou Exécuter valide. Échap quitte le jeu Windows.
- [Nuit](specs/04_nuit.md) — StartRescue prépare le poste. BeginShift démarre les minuteurs une seule fois, avec verrouillage B2–B3 facultatif. AdvanceNight fait évoluer la partie. DawnDecision compare RelayCount à RequiredSignals. Sous le seuil, évacuation automatique. Au seuil, ChooseEnding permet de conserver le serveur ou de sacrifier B6 pour reprendre le réseau. La perte totale déclenche Silence radio. Replay recharge le briefing.
- [Équilibrage](../data/DT_Balance.csv) — ligne Night1, 180 s, pas de 2 s, énergie 100, porte 10 pour 8 s, caméra 1/s, radio 3, relais 12, seuil 3. Ne jamais dupliquer ces valeurs dans les graphes. Les changements CSV doivent être synchronisés avec les Data Tables dans Unreal pour affecter le jeu. Voir [appels](../data/DT_Events.csv) et [courriels](../data/DT_Emails.csv).

## Tests et outils locaux

Exécutable Windows Development déjà créé sur le Bureau dans `Lockdown-Build-Nuit\Windows\LockdownExe.exe`. Conserver tout le dossier Windows. Lancement et rendu du briefing vérifiés à 1280 × 720. Échap depuis le champ terminal a été vérifié sur la version Windows précédente. Les quatre scénarios suivants ont réussi dans l’éditeur en temps accéléré, avec le son coupé. Ne pas présenter cela comme une recette complète du dernier exécutable.

1. Attendre 9 s au briefing, vérifier 180 s restantes. Départ guidé, 90 unités, double démarrage sans effet. Envoyer G1, aucun relais, évacuation automatique avec 2 survivants.
2. Rejouer sans aide, 100 unités. Envoyer G1, répondre 2, 2, 1 aux trois premiers appels. À l’aube, Rejouer reste bloqué jusqu’au choix. Sacrifier B6. Un second choix ne change rien.
3. Même trajet avec départ guidé et trois signaux, préserver le serveur.
4. Rejouer sans aide, ne rien faire, vérifier la défaite sans choix final.

Scripts temporaires sur ce PC dans `C:\Users\6336749\AppData\Local\Temp\lockdown_author_58`. Ils peuvent disparaître au nettoyage de Temp. Conserver ailleurs hors dépôt si nécessaire. Ne pas relancer les générateurs de graphes. Le test story_test.py dépend de rescue_test.py. Les anciens tests doors, wing, morale, radio et mail peuvent nécessiter un clic FreeStart depuis l’ajout du briefing.

Relance PowerShell depuis la racine, après lecture des scripts de test et fermeture de toute session Unreal contenant du travail non enregistré.

```powershell
$env:LOCK_AUTHOR = 'C:\Users\6336749\AppData\Local\Temp\lockdown_author_58'
$project = (Resolve-Path 'LockdownExe/LockdownExe.uproject').Path
$engine = 'C:\Program Files\Epic Games\UE_5.8\Engine'
$test = Join-Path $env:LOCK_AUTHOR 'story_test.py'
$log = Join-Path $env:LOCK_AUTHOR 'reprise-nuit.log'
& "$engine\Binaries\Win64\UnrealEditor-Cmd.exe" $project "-ExecutePythonScript=$test" -EnablePlugins=PythonScriptPlugin -unattended -nullrhi -nosound -nosplash -nop4 "-abslog=$log" | Out-Null
$LASTEXITCODE
Select-String -Path $log -Pattern 'LK PASS|LogPython: Error|LogBlueprint: Error|Accessed None|Fatal error|Ensure condition failed'
```

Exiger `LK PASS` et examiner les erreurs, même si le code de sortie vaut zéro. Pour refaire une version Windows Development dans un dossier distinct, réutiliser les variables ci-dessus.

```powershell
$dest = Join-Path ([Environment]::GetFolderPath('Desktop')) ("Lockdown-Build-" + (Get-Date -Format yyyyMMdd-HHmmss))
& "$engine\Build\BatchFiles\RunUAT.bat" BuildCookRun "-project=$project" -noP4 -installed -platform=Win64 -clientconfig=Development -skipbuild -cook -map=L_Night1 -stage -pak -package -archive "-archivedirectory=$dest" -unattended -utf8output
```

## Ordre de reprise recommandé

1. **Équilibrage avant décoration.** Tester en temps réel les deux départs, les refus de G2, les ordres répétés, les portes, le coût des caméras et la panne d’énergie. Mesurer le temps avant la perte des groupes sans intervention et ce qu’il reste à décider après une évacuation rapide. Vérifier si sauver les cinq est possible. Avec des groupes indivisibles de 2 et 3, les seuls bilans possibles sont 0, 2, 3 et 5. Clarifier l’objectif du plan « presque tout le monde » avant de rendre 5 impossible. Consigner les résultats dans docs/journal.md. Ajuster un réglage à la fois.
2. **Interface fonctionnelle.** Écrire docs/specs/04_juice.md. Hiérarchiser temps, énergie, menaces, ordres, appels et messages. Vérifier à 1280 × 720 et 1920 × 1080 les chevauchements, textes longs, contraste, focus clavier et Échap. Garder l’apparence provisoire jusqu’au choix des assets par le propriétaire.
3. **Corruption progressive.** Définir la sévérité à partir de l’infection moyenne normalisée. Publier les changements par événement. Prévoir un matériau UI par panneau si le post-traitement ne touche pas UMG. Garder les commandes et informations vitales lisibles. Prévoir pulsations de porte et d’énergie, alertes, bruit radio et ambiance progressive. Silhouettes et Niagara sont facultatifs.
4. **Recette finale.** Essayer 2, 3 et plus de 3 relais, les deux fins, la défaite, les six mails, les douze appels, la répétition des parties, Échap avec focus terminal et l’audio dans le nouveau build. Faire essayer le tutoriel à une personne sans explications, objectif de compréhension en moins de deux minutes. Préparer la version finale, la vidéo et la documentation pour la remise.

Avancer par petits lots. Pour chaque lot, annoncer le résultat attendu, tester, distinguer les essais réellement exécutés de ceux à faire et rendre compte en français. Limiter les lectures aux fichiers utiles et filtrer les journaux Unreal.
