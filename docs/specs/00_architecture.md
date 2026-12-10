# Plan de réalisation de la première nuit

| Ordre | Travail | Critère pour passer à la suite |
|---|---|---|
| 1 | Reprendre le prototype B2 Couloir ↔ B3 Escalier. Avant de modifier les graphes dans Unreal, enregistrer les deux cartes, le widget et le son existants dans Git sur la branche de travail. | Le commit contient les quatre fichiers de Content. |
| 2 | Monter les classes et importer les réglages ci-dessous. Brancher la porte du widget existant selon [la spécification de simulation](01_simulation.md). | Deux essais depuis le même état donnent des résultats différents selon que la porte est ouverte ou verrouillée. |
| 3 | Étendre le plan à six zones et sept portes. Ajouter un groupe, une destination, un ordre radio, le budget partagé et l’aube. | Un ordre et le choix d’une porte changent le sort du groupe. Une partie se termine, puis redémarre correctement dans un build Windows. |
| 4 | Ajouter le deuxième groupe, le moral, les choix radio, le terminal, les courriels et les deux fins du plan de travail. | Les deux fins sont atteignables. Un ordre donné au terminal a le même coût et le même effet qu’un clic. |
| 5 | Choisir les assets de fond et adapter les effets à une nuit déjà jouable. | Un joueur identifie la zone menacée, le coût de son action et son résultat au milieu d’une alerte. |

## Montage dans l’éditeur pour le jalon B2–B3

1. Dans Content/Data, créer une **Structure** appelée `S_Balance`. Créer les huit membres numériques de [DT_Balance.csv](../../data/DT_Balance.csv), dans l’ordre de l’en-tête après `Name`. Utiliser le type Float et le défaut 0 pour chaque membre. Importer le CSV comme **Data Table**, choisir `S_Balance`, puis ouvrir la table et vérifier la ligne `Night1`. La première colonne est le nom de ligne.
2. Créer `S_Zone`, puis `GS_Lockdown` (GameStateBase), `PC_Lockdown` (PlayerController) et `GM_Lockdown` (GameModeBase). Les membres et les graphes à construire sont dans la spécification de simulation.
3. Dans les Class Defaults du GM, choisir le GS et le PC créés. Dans Maps & Modes, choisir ce GM et mettre `L_Night1` comme Game Default Map pour le prototype. Vérifier le GameMode Override dans World Settings de cette carte.
4. Dans `PC_Lockdown.Event BeginPlay` → Create Widget (`WBP_Main`, Owning Player = Self) → Add to Viewport → Set Input Mode UI Only → Show Mouse Cursor = true. Une fois ce chemin branché, retirer la création du même widget dans le Level Blueprint de `L_Night1`. Au lancement, une seule instance doit répondre au clic.
5. Exécuter les essais de la spécification avant de construire les autres zones. Les textes de porte et d’infection, la jauge et le relais suffisent pour les observer.
