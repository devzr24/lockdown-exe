# Outils de création et de test (hors jeu)

Scripts utilisés pour modifier les `.uasset` (dérogation du propriétaire à la règle « on n'édite pas les .uasset ») et pour tester le jeu sans l'éditeur graphique. Rien ici n'est embarqué dans le jeu.

## Prérequis
- Unreal Engine 5.8 installé dans `C:\Program Files\Epic Games\UE_5.8` (sinon adapter les chemins).
- Plugin Python activé (`-EnablePlugins=PythonScriptPlugin` suffit en ligne de commande).

## Dossiers
- `author/` : bibliothèque d'écriture de Blueprints en Python (`lib.py`, `ui.py`, `paste.py`, `structure.py`, `wing_rules.py`…). Variable d'environnement `LOCK_AUTHOR` = ce dossier.
- `tests/` : scripts d'essai (`*_test.py`), de capture (`ui_shot.py`, `ui_rshot.ps1`) et le lanceur `run.ps1`.
- `assets/` : préparation hors Unreal (Python, numpy, Pillow) des modèles .glb et des textures. À lancer depuis un dossier de travail contenant `glb/` et `tex/`.
- `package/pkg.ps1` : empaquetage Windows depuis une **copie propre** du projet.

## Utilisation
1. Copier ces dossiers hors du dépôt (ex. `%TEMP%\lockdown_author_58` et `%TEMP%\lockdown_s4`), car les scripts et `run.ps1` s'attendent à ces chemins ; sinon adapter `run.ps1` (`$env:LOCK_AUTHOR`, chemin du `.uproject`).
2. Fermer l'éditeur Unreal (le projet ne peut pas être ouvert deux fois).
3. `powershell -File run.ps1 -Script b_test.py` ; le journal est écrit à côté (`b_test.log`, lignes `LK ...`). `PASS` / `FAIL` en fin de test. Les lignes d'erreur OpenXR sont normales.
4. Toujours sauvegarder le `.uasset` avant un script qui le modifie.

## Lanceurs parallèles
Ils fonctionnent directement depuis `tools/tests`, sans copie des scripts. Journaux et captures : `%TEMP%\lockdown_out`.

| Lanceur | Rôle |
|---|---|
| `run_copie.ps1` | un ou plusieurs scripts dans l'éditeur, sans rendu ; variable `LOCK_RUNPROJ` |
| `gamep.ps1` | scripts dans le jeu, hors écran, avec captures ; variable `LOCK_GAMEPROJ` |
| `go.ps1` | les deux précédents, sortie courte (`-Game` pour le jeu) |
| `jouer.ps1` | partie entière du menu au bilan (`jouer.py`), jouée à pied dans une fenêtre visible avec le son ; `-Cache` : hors écran et muet ; propagation coupée pendant l'essai, `HASARD=1` la garde ; variable `LOCK_GAMEPROJ` |
| `suite.ps1 1` à `4` | toutes les régressions, en quatre parties |

`LOCK_RUNPROJ` et `LOCK_GAMEPROJ` donnent le `.uproject` à utiliser et sont obligatoires ici. **Pour un script qui écrit, désigner d'abord une copie du projet, et n'en lancer qu'un à la fois.**

```powershell
$env:LOCK_RUNPROJ='C:\chemin\LockdownExe.uproject'
.\go.ps1 -Jobs 'court_test.py','seq_pro_test.py C=walk'
```

## Prologue et épilogue
- Ordre de montage et tests : specs [21](../docs/specs/21_epilogue_releve.md), [22](../docs/specs/22_trajet_b4_cour.md) et [23](../docs/specs/23_prologue_foret.md).
- `tests/msg_step1.py` : message du panneau d'un groupe quand le sas est hors tension. `tests/marche_step1.py` : départ du prologue à 40 s de l'interphone.
- `tests/pathgeo.py` : tracé du sentier et point de départ, partagé par le décor, le masque de texture et la marche simulée.
- `pro_step1.py` et `civ_step1.py` demandent `GEO=1` (plugin GeometryScripting) à la création.
- Variables des imports : `GLB_DIR` (modèles) et `SIGN_TEX` (textures). `glb_foret.py` lit son .glb à un chemin fixe, à adapter.
- `pro_step2.py`, `exit_step3.py` et `exit_step4.py` ne sauvegardent la carte qu'avec `PRO_SAVE=1` ou `EXIT_SAVE=1`.
- Plaques des actionneurs : `tests/plq_bp.py` (Blueprints), puis `tests/plq_save.py` (carte ; `plq_carte.py` seul ne sauvegarde pas). Contrôle : `plaques_test.py` ; captures : `plaques_tour.py`.
- Bloc d'état du HUD : `author/etat_step1.py` (refuse de s'appliquer deux fois), captures par `tests/etat_tour.py` (`NUIT=1` ajoute Night1).
- Pupitres du choix final : `tests/pup_bp.py`, puis `tests/pup_carte.py` avec `EXIT_SAVE=1` ; captures par `pup_tour.py` (`CHOIX=1` : choix ouvert).
- Infectés ([spec 08](../docs/specs/08_objets_ambiance.md)) : `tests/inf_step1.py` (`GEO=1`), `inf_step2.py`, `inf_step4.py`, puis `inf_step3.py` (`INF_SAVE=1`) pour la carte ; les étapes 3 et 4 refusent le projet du dépôt. Sources : `assets/inf_rig.py`, `inf_tex.py`, `inf_son.py` (`inf_vue.py` : aperçu). Contrôle : `inf_test.py` (`SON=1` lance l'éditeur avec le son et exige le râle) ; captures : `inf_tour2.py`, `inf_tour3.py`. Zombie (modèle C) : `assets/zom_make.py`, `tests/zom_step1.py` (`GEO=1 TRI=45000`) avant `inf_step3.py`, `zom_step2.py` pour les crédits ; captures : `zom_tour.py`. Délai avant le bilan : `tests/bilan_step1.py`.
- Plan de l'aile ([spec 24](../docs/specs/24_plan_aile_hud.md)) : `tests/plan_step1.py`, puis `plan_step2.py` (refuse de s'appliquer deux fois) ; les deux refusent le projet du dépôt. Contrôle : `plan_test.py` (C=G1, C=G2) ; captures : `plan_tour.py`.
- Sens du plan : `tests/plan_step3.py`, après `plan_step2.py`.
- Attaque et cœur ([spec 25](../docs/specs/25_attaque_infectes.md)) : `assets/att_son.py`, puis `tests/att_step0.py` à `att_step4.py` et `coeur_step1.py`. Contrôle : `att_test.py` (C=base, garde, zero, zero1, dist), `coeur_test.py` ; captures : `att_tour.py` (`REDUIT=1`).
- Lampe ([spec 26](../docs/specs/26_lampe_torche.md)) : `tests/lampe_step1.py` à `lampe_step3.py` ; contrôle et captures : `lampe_tour.py`.
- Lampe à ramasser et B2 sombre : `tests/torche_step1.py` à `torche_step4.py`. Signal du sas et invite de paiement : `tests/sas_step1.py` à `sas_step5.py`. Cour et compteur : `tests/cour_step1.py`, `cour_step2.py`. Tous refusent le projet du dépôt. Contrôle et captures en jeu : `finition_tour.py` (C=lampe_a, lampe_b, sas, manuel, cour ; `SX` : suffixe des images).
- Infectés mobiles et course ([spec 25](../docs/specs/25_attaque_infectes.md), sections 7 à 9) : `tests/mob_step1.py` à `mob_step6.py`, `assets/course_son.py` puis `tests/run_step0.py` à `run_step4.py`, enfin `dur_step1.py` (difficulté). Tous refusent le projet du dépôt. Contrôle : `mob_test.py` (C=marche, suite, fuite, garde), `course_test.py` (C=nuit, hors), `touches.ps1 -Script course_touches.py` ; captures : `mob_tour.py`. `jouer.py` accepte `COURIR=1`, `LAMPE=0`, `TOUR=1`, `ESSAI_CAPTURE=0`.
- `touches.ps1` lance `touches_test.py` : fenêtre placée hors de l'écran, qui reçoit de vraies frappes (avancer, F).
- `deps.py` liste les fichiers dont dépend la carte, pour reporter une copie vers le projet.

## Pièges connus
- Les scripts d'épilogue et de prologue supposent les étapes précédentes déjà faites ; `menu25.py` contient les aides et les textes communs.
- `LockdownExe.uproject` : l'association moteur par GUID est propre à chaque machine ; pour empaqueter, utiliser une copie avec le `.uproject` du dernier commit.
- Git Bash transforme les options `/MIR` de robocopy : utiliser PowerShell.
- Le rendu des widgets UMG n'apparaît pas dans les captures de l'éditeur ; lire les textes des widgets par script.
- Journal des essais et des limites : `docs/journal.md`.
