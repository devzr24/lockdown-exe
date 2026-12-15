# LOCKDOWN.EXE — Passation à Claude Code du 14 décembre 2026

**Reprendre à l’étape 4.1, équilibrage et tests en temps réel.** La nuit est jouable du briefing aux conclusions. Garder l’interface provisoire et réserver les achats Fab au choix artistique du propriétaire. Cette passation repose sur une inspection en lecture seule et les essais du 12 décembre. Aucun nouveau test Unreal lancé le 14.

## 1. Projet et chemins

Jeu scolaire de gestion de crise en français, sous Unreal Engine 5.8.4, Blueprints et UMG. Depuis un poste de contrôle plein écran, le joueur contient une infection, gère l’énergie et guide cinq survivants vers B4 avant l’aube. Une nuit avec tutoriel intégré, sans scène 3D jouable.

- Dépôt et racine de cette passation — `C:\Users\6336749\Desktop\lockdown-exe`
- Projet — `C:\Users\6336749\Desktop\lockdown-exe\LockdownExe\LockdownExe.uproject`
- Dossiers d’assets utilisés et fichiers présents dans chacun

| Dossier absolu | Fichiers |
|---|---|
| `C:\Users\6336749\Desktop\lockdown-exe\LockdownExe\Content\Blueprints` | `GM_Lockdown.uasset`, `GS_Lockdown.uasset`, `PC_Lockdown.uasset` |
| `C:\Users\6336749\Desktop\lockdown-exe\LockdownExe\Content\UI` | `WBP_Main.uasset` |
| `C:\Users\6336749\Desktop\lockdown-exe\LockdownExe\Content\Maps` | `L_Night1.umap`, `L_MainMenu.umap` |
| `C:\Users\6336749\Desktop\lockdown-exe\LockdownExe\Content\Data` | `DT_Balance.uasset`, `DT_Emails.uasset`, `DT_Events.uasset`, `S_Balance.uasset`, `S_Email.uasset`, `S_Event.uasset`, `S_Group.uasset`, `E_GroupStatus.uasset` |
| `C:\Users\6336749\Desktop\lockdown-exe\LockdownExe\Content\Audio` | `SFX_DoorRelay.uasset` |
| `C:\Users\6336749\Desktop\lockdown-exe\data` | `DT_Balance.csv`, `DT_Emails.csv`, `DT_Events.csv` |

## 2. Travail réalisé et vérification

Les fichiers du tableau figurent dans les dix commits entre `058290b` et `0e69185`. Les autres changements concernent `.gitignore`, `LockdownExe/Config/DefaultEngine.ini`, `README.md`, `docs/PASSATION_CLAUDE.md` et les six spécifications listées en section 6. Aucun matériau de corruption, pack Fab ou widget séparé de terminal ou de messagerie trouvé dans Content.

- **Simulation.** `L_Night1` est la carte de démarrage de l’éditeur et du jeu. Six zones, sept portes, infection de 0 à 3, caméras et énergie. Ligne `Night1` de DT_Balance — 180 s, pas de 2 s, 100 unités, verrouillage de 8 s pour 10 unités, caméra à 1 unité/s, transmission à 3, relais à 12.
- **Sauvetage.** G1 attend à B3 avec deux personnes et 100 % de moral. G2 attend à B5 avec trois personnes et 65 %. Laisser B3–B4 et B5–B4 ouvertes, donner les deux ordres radio dès le départ. Après un refus, attendre le pas suivant pour réessayer.
- **Communications.** Douze appels à trois réponses, six courriels à 0, 18, 42, 72, 114 et 150 s. Après le briefing, essayer `etat`, `verrouiller B2 B3` puis `déverrouiller B2 B3` avec Entrée ou Exécuter. Vérifier la case et l’énergie. Une répétition ne doit ni refacturer ni prolonger le verrou.
- **Nuit.** `StartRescue` prépare le briefing. `BeginShift` lance les minuteurs. `AdvanceNight` fait progresser la partie. `DawnDecision` compare `RelayCount` à `RequiredSignals`. `ChooseEnding` valide une seule décision. `Replay` recharge le briefing.

### Quatre scénarios réussis dans l’éditeur le 12 décembre

1. Attendre 9 s au briefing. Il reste 180 s. Démarrer avec le verrou B2–B3, vérifier 90 unités et l’absence de double départ. Envoyer G1 seul, sans relais. À l’aube, évacuation automatique de deux personnes.
2. Rejouer sans aide avec 100 unités. Envoyer G1, choisir les réponses 2, 2, 1 aux trois premiers appels. À trois relais, Rejouer reste bloqué jusqu’au choix. Sacrifier B6 donne « Réseau repris ». Un second choix reste sans effet.
3. Refaire le trajet avec départ guidé et trois relais. Préserver le serveur donne « Évacuation ».
4. Rejouer sans aide et ne rien faire. La perte des groupes donne « Silence radio ».

Ces essais accélérés utilisaient `-nullrhi -nosound`. Le packaging Windows Development a réussi. Le lancement et le briefing à 1280 × 720 ont été vérifiés sur cette version. Échap avec le focus dans le terminal a été testé sur la version Windows précédente. Refaire les essais avec son et rendu sur la dernière version.

## 3. Reste à faire et points de vigilance

- **4.1 — Équilibrage.** Mesurer le temps avant la perte des groupes, les refus de G2, le coût des caméras, la panne d’énergie et le temps sans décision après une évacuation rapide. Comparer les deux départs, tester 2, 3 et plus de 3 relais. Consigner les mesures avant d’ajuster un paramètre à la fois. Les groupes indivisibles donnent 0, 2, 3 ou 5 survivants. Interdire le sauvetage des cinq plafonnerait le résultat à trois.
- **4.2 — Lisibilité.** Espacer l’horloge et l’énergie dans le bandeau, vérifier les textes longs, le contraste, le focus et les commandes en 1280 × 720 et 1920 × 1080. `L_MainMenu.umap` existe, son parcours reste à valider. Le packaging fourni cible seulement `L_Night1`.
- **4.3 à 4.5 — Présentation.** Préparer `docs/specs/04_juice.md`. Prévoir corruption progressive selon l’infection moyenne, matériaux UMG, pulsations, parasites de caméra, ambiance industrielle et radio. Garder les informations vitales lisibles. Ajouter les assets après choix artistique. Niagara et silhouettes sont facultatifs.
- **4.6 — Livraison.** Rejouer les deux fins et la défaite sous Windows, tester les douze appels, six courriels, sept portes, Échap, l’audio et les redémarrages. Faire essayer le tutoriel sans aide, puis préparer build final, vidéo et documentation.
- **Journal.** `resume.log` contient deux fois `LogAutomationTest: Error: Condition failed` à 15:53:13 UTC, avant l’initialisation du moteur et le chargement de la carte. La cause reste indéterminée. Le test du jeu termine par `LogPython: LK PASS`. Aucune occurrence de `Accessed None` ou `LogBlueprint: Error` relevée dans ce journal. `package.log` contient `BUILD SUCCESSFUL`. Aucun blocage du jeu identifié dans ces essais.

## 4. Conventions et décisions

- Lire `AGENTS.md`. Il autorise les spécifications et CSV et interdit de modifier les `.uasset`. Toute modification de ces assets nécessite une dérogation explicite. Un CSV modifié doit ensuite être réimporté dans Unreal pour prendre effet.
- Blueprints uniquement. `GM_` pour les règles, `GS_` pour l’état sans décision, `PC_` pour entrées et interface, `WBP_` pour widgets, `S_` pour structures, `E_` pour énumérations, `DT_` pour tables, `M_` pour matériaux et `MPC_` pour collections de paramètres.
- Boutons et terminal partagent les fonctions de validation du GM ou GS. `PC_Lockdown` crée `WBP_Main`. Utiliser `Bind Event` et `OnStateChanged`, retirer les liaisons à la destruction. Aucun Event Tick d’interface. Équilibrage dans DT_Balance. Les spécifications décrivent variables, types, défauts, fonctions, événements, dispatchers, ordre des nœuds, tests et retours visuels et sonores.
- **Direction proposée, à valider.** Poste industriel rétro, fond `#050809`, panneaux `#0D1918`, normal `#59F2A7`, communications `#54CDD9`, avertissement `#FFB547`, danger `#FF414D`, texte `#D5E5DF`. Essayer Share Tech Mono et IBM Plex Mono avec accents français. Aucune police personnalisée trouvée dans Content.

## 5. Environnement, Git et commandes

Windows 11 24H2, PowerShell 7.6.9, Git 2.56.1.windows.2, Python 3.13.14 dans `C:\Program Files\Python313\python.exe`, Claude Code dans `C:\Users\6336749\.local\bin\claude.exe`. Unreal fournit son propre Python pour les tests via `PythonScriptPlugin`. Le projet déclare `ModelingToolsEditorMode` pour l’éditeur. Aucun script Python requis pour jouer.

[GitHub — dev](https://github.com/devzr24/lockdown-exe/tree/dev) — `origin` pointe sur `https://github.com/devzr24/lockdown-exe.git`. HEAD local et branche distante vérifiée le 14 décembre au même commit `0e69185aa17d7809b312c7b9bfc176cc07be1c3a`. Seule modification antérieure à cette passation, `LockdownExe/LockdownExe.uproject` porte localement `{DE654792-4F94-CD32-7CF4-489C6D4D0111}` au lieu de `5.8`. Le préserver hors commit. `PASSATION.md` est nouveau et non suivi. Aucun script temporaire à committer. Pas de push sans demande. La lecture distante nécessite le réseau, l’écriture nécessite un compte GitHub autorisé.

### PowerShell — initialiser puis choisir le lancement souhaité

```powershell
Set-Location 'C:\Users\6336749\Desktop\lockdown-exe'
git status -sb
git log -3 --oneline
git ls-remote origin refs/heads/dev
$project = (Resolve-Path 'LockdownExe\LockdownExe.uproject').Path
$engine = 'C:\Program Files\Epic Games\UE_5.8\Engine'
$win = 'C:\Users\6336749\Desktop\Lockdown-Build-Nuit\Windows'
$env:LOCK_AUTHOR = 'C:\Users\6336749\AppData\Local\Temp\lockdown_author_58'
# Jeu Windows existant
& "$win\LockdownExe.exe"
# Ou éditeur, puis Play
& "$engine\Binaries\Win64\UnrealEditor.exe" $project
```

### Test accéléré et packaging — commandes indépendantes après initialisation

Exécuter ultérieurement avec accès en écriture aux dossiers générés par Unreal, au dossier temporaire et au Bureau. Fermer les sessions contenant du travail non enregistré. Lire les scripts avant exécution.

```powershell
$test = Join-Path $env:LOCK_AUTHOR 'story_test.py'
$log = Join-Path $env:LOCK_AUTHOR 'reprise-nuit.log'
& "$engine\Binaries\Win64\UnrealEditor-Cmd.exe" $project "-ExecutePythonScript=$test" -EnablePlugins=PythonScriptPlugin -unattended -nullrhi -nosound -nosplash -nop4 "-abslog=$log" | Out-Null
$LASTEXITCODE
Select-String -Path $log -Pattern 'LK PASS|: Error:|Accessed None|Fatal error|Ensure condition failed'
```

Vérifier le marqueur de réussite et les erreurs même avec un code de sortie nul. Pour produire une nouvelle version Development dans un dossier distinct, utiliser la commande ayant servi au dernier build avec une destination datée.

```powershell
$dest = Join-Path ([Environment]::GetFolderPath('Desktop')) ("Lockdown-Build-" + (Get-Date -Format yyyyMMdd-HHmmss))
& "$engine\Build\BatchFiles\RunUAT.bat" BuildCookRun "-project=$project" -noP4 -installed -platform=Win64 -clientconfig=Development -skipbuild -cook -map=L_Night1 -stage -pak -package -archive "-archivedirectory=$dest" -unattended -utf8output
```

## 6. Éléments à fournir et décisions ouvertes

**Sur ce PC, ouvrir le dépôt local suffit pour commencer.** Les chemins ci-dessous sont relatifs à la racine ou aux variables PowerShell de la section 5. Sur une autre machine, transférer séparément les éléments hors Git.

1. **Dépôt complet sur dev** avec `PASSATION.md` à fournir séparément, `AGENTS.md`, `README.md`, `LockdownExe/`, `data/`, `docs/plan-travail.md` et `docs/PASSATION_CLAUDE.md`. Lire dans `docs/specs/` les fichiers `00_architecture.md`, `01_simulation.md`, `02_boucle.md`, `03_radio.md`, `03_terminal_messagerie.md` et `04_nuit.md`. Certaines premières spécifications décrivent des étapes historiques. `docs/GDD.md` et `docs/journal.md` sont absents. Fournir le GDD et la grille du cours si disponibles.
2. **Dossier temporaire hors Git** — conserver une copie de `$env:LOCK_AUTHOR` avant nettoyage de Temp. `story_test.py` dépend de `rescue_test.py`. Autres essais disponibles — `click_test.py`, `doors_test.py`, `wing_test.py`, `morale_test.py`, `radio_test.py`, `mail_test.py`. Les anciens tests peuvent nécessiter un clic sur `FreeStart`.
3. **Scripts historiques dans ce même dossier** — `lib.py`, `rules.py`, `controller.py`, `wing_rules.py`, `rescue_rules.py`, `morale.py`, `radio.py`, `radioui.py`, `console_rules.py`, `mail_ui.py`, `escape.py`, `end_schema.py`, `story.py` et `story_ui.py`. Consulter pour comprendre le montage. Ne pas rejouer les générateurs sur les assets existants.
4. **Preuves locales** — `resume.log`, `package.log`, `night_windows.log` et `terminal_windows.log` dans `$env:LOCK_AUTHOR`. Conserver tout le dossier `$win` pour lancer le jeu et la capture `$win\LockdownExe\Saved\Screenshots\Windows\ScreenShot00000.png` pour comparer le briefing.
5. **Questions bloquantes au départ — aucune.** Commencer par mesurer le gameplay existant. Avant de changer la difficulté, décider si sauver les cinq doit rester possible. Avant la finition, confirmer style, budget Fab et exigences de remise. Avant toute intervention sur les `.uasset`, clarifier l’autorisation prévue en section 4.

## 7. Mise à jour Claude Code du 14 décembre
Étape 4.1 faite en grande partie : voir `docs/journal.md`. B4 s'ouvre à 70 s (`ExitOpenSeconds`), infection à 0,1. Dérogation `.uasset` accordée par le propriétaire (via scripts Python Unreal, hors Git). `story_test.py` est obsolète (ordres à t=0). Reste : réécrire les tests, vérifier les deux fins, puis 4.2 et suite.

### Mise à jour Claude Code, fin de journée du 14 décembre
- Corruption (logique) livrée : `GS_Lockdown.Corruption` / `CorruptionLevel`, dispatcher `OnCorruptionChanged` sans paramètre, seuils `CorruptionStep1-3` et `LowEnergyRatio` dans `DT_Balance`. Détails et preuves dans `docs/journal.md` et `docs/specs/05_corruption.md`.
- Rythme à 70 s, joueur simple (un seul verrou B2–B3), 24 parties cumulées : 5/5 environ 33 %, défaite environ 37 %, reste entre 2 et 3 survivants. Un joueur qui gère plusieurs portes doit faire mieux. À rejouer à la main avant la remise ; ajuster `ExitOpenSeconds` (60 plus facile, 75 plus dur) ou `SpreadProbability`.
- Tests : `story_test.py` (hors Git, `P=0` puis `P=1`) fait foi ; `rescue_test.py` est obsolète. Mettre à jour la table en mémoire seulement, jamais en sauvegarde.
- Interface : travail de deux autres sessions (`WBP_Main`, `Content/LOCKDOWN`, `docs/specs/04_juice.md`), non commité à ce jour. Reste : packaging Windows après choix graphique, test avec son et rendu, tutoriel sans aide.
