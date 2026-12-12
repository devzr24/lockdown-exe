# Appels radio pendant la nuit

Le panneau des appels prend la place des consignes au départ. La messagerie et les ordres de déplacement restent accessibles pendant un appel. La nuit continue et un message en attente garde la priorité sur les suivants.

## Données

Les noms de lignes de [DT_Events](../../data/DT_Events.csv) sont les entiers consécutifs de 1 à 12. Dans S_Event, Minute est un réel en minutes de jeu écoulées, par défaut 0. Type, Text, Choice1 à Choice3 et Consequence1 à Consequence3 sont des chaînes initialement vides. Les lignes sont de type Radio et classées par minute croissante.

| Objet | Variables | Défaut |
|---|---|---|
| GM_Lockdown | CallIndex (Integer) | 0 puis 1 au démarrage |
| GM_Lockdown | RadioMoraleGain, BackupEnergy, RelayCost (réels) | 0 puis ligne Night1 de DT_Balance |
| GS_Lockdown | CurrentCall (S_Event), CallPending (Boolean) | structure vide, false |
| GS_Lockdown | RelayCount (Integer), CallResult (Text) | 0, vide |

## Déroulement

1. StartRescue → StartRadio → lecture des réglages → PollRadio. AdvanceNight rappelle PollRadio après la résolution des deux groupes. Si la partie est terminée ou qu’un appel attend, sortir. Sinon lire la ligne CallIndex et comparer le temps de jeu à Minute × 60.
2. Quand l’appel arrive, enregistrer CurrentCall et CallPending et jouer le relais à une hauteur plus aiguë. OnStateChanged → RefreshGroups → DisplayCall affiche les réponses et leurs effets. Construct lie chaque bouton à son événement et Destruct retire les liaisons.
3. AnswerCall1 à AnswerCall3 → ApplyChoice. Vérifier l’appel, l’index de réponse, l’aube et la disponibilité du poste. Facturer les caméras avant de calculer le solde. Une réponse trop chère conserve l’appel et émet un signal grave.
4. Après une réponse valide, CompleteCall ferme l’appel, incrémente CallIndex, notifie le widget et joue une confirmation. Le prochain appel arrive au plus tôt au pas suivant. Rejouer recrée la partie.

| Code | Effet avec les valeurs actuelles de DT_Balance |
|---|---|
| Support | Reassure débite une transmission de 3 unités et augmente de 25 points le moral des groupes en attente, au maximum 100. Si aucun groupe n’attend, choisir une autre réponse. |
| Relay | RelaySignal débite 12 unités et ajoute un signal au compteur. Atteindre RequiredSignals débloque le [choix à l’aube](04_nuit.md). |
| Reserve | UseBackup rend jusqu’à 8 unités, dans la limite de l’énergie initiale. |
| Skip | Libère le canal sans dépense supplémentaire. |

## Essais dans Play In Editor

Choisir **Commencer sans aide**. Rassurer les groupes au premier appel et double-cliquer. Vérifier 97 unités et G2 à 90 %. Guider G1 puis recharger au deuxième appel pour retrouver 100 unités. Relayer le troisième et ignorer les suivants. À l’aube, vérifier 12 réponses, un signal et 88 unités. Rejouer sans aide, réduire la réserve à 10, demander le relais puis choisir le silence. Le premier choix est refusé, le second ferme l’appel et la réserve reste à 10.
