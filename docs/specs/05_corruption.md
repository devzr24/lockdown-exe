# Corruption progressive de l'interface

Spec de logique. Elle ne dépend d'aucun style graphique : l'interface lit un nombre de 0 à 1 et décide de son rendu. Implémentation à faire dans GS_Lockdown et GM_Lockdown après la fin des travaux de l'autre session sur l'éditeur.

## Principe

`Corruption` vaut la moyenne de l'infection des six zones divisée par 3 (0 = aile saine, 1 = toutes les zones à 3). Elle ne décide rien : elle est calculée par le GM et publiée par le GS.

## État

| Propriétaire | Variable | Type | Défaut |
|---|---|---|---|
| GS_Lockdown | Corruption | Float | 0 |
| GS_Lockdown | CorruptionLevel | Integer (0 à 3) | 0 |
| DT_Balance / S_Balance | CorruptionStep1, CorruptionStep2, CorruptionStep3 | Float | 0.15, 0.40, 0.70 |
| GM_Lockdown | CorruptionStep1 à 3 | Float | lus dans Night1 par InitMorale |

Les seuils sont dans DT_Balance, jamais codés en dur.

## Dispatcher

`OnCorruptionChanged(Corruption: Float, Level: Integer)` dans GS_Lockdown. Diffusé seulement quand `CorruptionLevel` change ou que `Corruption` varie d'au moins 0,05. L'interface fait Bind Event, sans Event Tick.

## Fonctions

- GM `UpdateCorruption()` : somme des niveaux d'infection des six zones, divisée par 18. Déterminer le niveau (0 sous Step1, 1 sous Step2, 2 sous Step3, sinon 3). Appeler `ApplyCorruption(Value, Level)` du GS.
- GS `ApplyCorruption(Value, Level)` : écrit les deux variables puis diffuse `OnCorruptionChanged` si la condition ci-dessus est remplie. Aucune décision.
- Appel de `UpdateCorruption` à la fin de `SimulationStep`, après `ApplyInfections`, et dans `StartRescue` (remise à zéro au Replay).

## Effets prévus (retour visuel et sonore, sans choix d'assets)

| Niveau | Interface | Son |
|---|---|---|
| 0 | Normale | Ambiance de base |
| 1 | Léger bruit sur les fenêtres secondaires | Bourdonnement qui monte |
| 2 | Lignes de balayage, décalage de couleur, texte brouillé occasionnel | Statique sur la radio |
| 3 | Fenêtre qui se fige brièvement, fausse alerte occasionnelle | Alarme sourde, silence avant les grands événements |

Les informations vitales (énergie, horloge, état des portes) restent lisibles à tous les niveaux. L'interface doit ne jamais cacher un bouton d'action. Le matériau final dépend du choix graphique du propriétaire : `MPC_Corruption` (paramètre `Corruption`) sera mis à jour par l'interface à la réception du dispatcher.

## Essais

1. Départ : `Corruption` = 0, niveau 0, aucun événement.
2. Propagation à 1, sans porte verrouillée : la valeur monte avec chaque pas de 2 s, un événement par changement de niveau au plus.
3. Toutes les zones à 3 : `Corruption` = 1, niveau 3.
4. Replay : retour à 0 et un événement de remise à zéro.
5. Aucun appel ne passe par Event Tick.
