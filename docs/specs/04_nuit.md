# Prise de poste et fin de nuit

Le joueur peut lire les consignes et le premier courriel avant de lancer la simulation. Une nuit dure 180 secondes avec les réglages de la ligne Night1 de [DT_Balance](../../data/DT_Balance.csv).

## État

| Propriétaire | Variable | Type | Défaut |
|---|---|---|---|
| S_Balance | RequiredSignals | Integer | 0, réglé à 3 dans Night1 |
| GS_Lockdown | RequiredSignals | Integer | 0 puis valeur de Night1 |
| GS_Lockdown | RelayCount | Integer | 0 |
| GS_Lockdown | ShiftStarted | Boolean | false |
| GS_Lockdown | FinalDecision | Boolean | false |
| GS_Lockdown | Epilogue | Text | vide |

## Événements et ordre des nœuds

1. GM_Lockdown.StartRescue → charger RequiredSignals → StartRadio → notifier le poste. Aucun minuteur de simulation avant la prise de poste. Le GameMode refuse les commandes de jeu tant que ShiftStarted est faux.
2. Dans WBP_Main, lier OnClicked aux événements SelectGuideStart et SelectFreeStart. Les deux appellent BeginShift(Guided). Vérifier Ready et l’absence de départ précédent → initialiser NightStart et LastBilling → activer ShiftStarted → programmer AdvanceNight et Dawn avec SimInterval et NightLengthSeconds. En mode guidé, appeler SetDoorLocked(true) pour appliquer le coût, la durée et le son habituels. Le départ libre joue une confirmation.
3. Bind Event sur OnStateChanged → RefreshGroups → RefreshStory. Remplacer les consignes par les appels et afficher RelayCount / RequiredSignals. Aucun Event Tick.
4. Dawn → DawnDecision → fermer le canal → comparer le compteur au seuil. Sous le seuil, appeler ChooseEnding(false). Au seuil ou au-delà, afficher les deux choix et bloquer Replay. En cas de perte totale, GroupLossCheck affiche « Silence radio » avec le signal de défaite et permet de rejouer directement.
5. SelectEvacEnd ou SelectNetworkEnd → ChooseEnding(Sacrifice). Exiger Finished et FinalDecision → désactiver FinalDecision → écrire Epilogue → NotifyStateChanged → jouer la tonalité de la fin. Préserver le serveur conserve les preuves et laisse l’aile isolée. Sacrifier B6 rend le contrôle du réseau au central et efface les preuves. Le nombre de personnes sauvées reste inchangé.

## Essais dans Unreal

- Attendre neuf secondes avant le départ. Vérifier 180 secondes restantes, 100 unités, B3 saine et un courriel. Choisir le départ guidé puis tenter un second départ. Vérifier 90 unités et un seul démarrage.
- Envoyer G1 à B4 sans relayer de signal. À l’aube, vérifier deux survivants et « Évacuation » sans choix.
- Rejouer sans aide, vérifier 100 unités et zéro signal. Envoyer G1 et choisir les réponses 2, 2 et 1 aux trois premiers appels. À l’aube, vérifier que Rejouer est bloqué. Sacrifier B6 puis tenter de changer de décision. « Réseau repris » doit rester affiché. Refaire le parcours en préservant le serveur.
- Rejouer sans aide et ne donner aucun ordre. Vérifier « Silence radio » puis le retour aux consignes avec Rejouer.
