# Outils de création et de test (hors jeu)

Scripts utilisés pour modifier les `.uasset` (dérogation du propriétaire à la règle « on n'édite pas les .uasset ») et pour tester le jeu sans l'éditeur graphique. Rien ici n'est embarqué dans le jeu.

## Prérequis
- Unreal Engine 5.8 installé dans `C:\Program Files\Epic Games\UE_5.8` (sinon adapter les chemins).
- Plugin Python activé (`-EnablePlugins=PythonScriptPlugin` suffit en ligne de commande).

## Dossiers
- `author/` : bibliothèque d'écriture de Blueprints en Python (`lib.py`, `ui.py`, `paste.py`, `structure.py`, `wing_rules.py`…). Variable d'environnement `LOCK_AUTHOR` = ce dossier.
- `tests/` : scripts d'essai (`*_test.py`), de capture (`ui_shot.py`, `ui_rshot.ps1`) et le lanceur `run.ps1`.
- `package/pkg.ps1` : empaquetage Windows depuis une **copie propre** du projet.

## Utilisation
1. Copier ces dossiers hors du dépôt (ex. `%TEMP%\lockdown_author_58` et `%TEMP%\lockdown_s4`), car les scripts et `run.ps1` s'attendent à ces chemins ; sinon adapter `run.ps1` (`$env:LOCK_AUTHOR`, chemin du `.uproject`).
2. Fermer l'éditeur Unreal (le projet ne peut pas être ouvert deux fois).
3. `powershell -File run.ps1 -Script b_test.py` ; le journal est écrit à côté (`b_test.log`, lignes `LK ...`). `PASS` / `FAIL` en fin de test. Les lignes d'erreur OpenXR sont normales.
4. Toujours sauvegarder le `.uasset` avant un script qui le modifie.

## Pièges connus
- `LockdownExe.uproject` : l'association moteur par GUID est propre à chaque machine ; pour empaqueter, utiliser une copie avec le `.uproject` du dernier commit.
- Git Bash transforme les options `/MIR` de robocopy : utiliser PowerShell.
- Le rendu des widgets UMG n'apparaît pas dans les captures de l'éditeur ; lire les textes des widgets par script.
- Journal des essais et des limites : `docs/journal.md`.
