# Terminal et messagerie

## Commandes

Le terminal accepte `etat` ou `état` pour consulter l’énergie et les verrous actifs. Pour agir sur une porte, saisir `verrouiller B2 B3` ou `deverrouiller B3-B2`. Les identifiants sont insensibles à la casse. La commande accepte aussi la forme accentuée et le tiret demi-cadratin.

1. Dans WBP_Main, Construct lie les boutons et OnTextCommitted. Destruct retire les liaisons. **Entrée** et **Exécuter** transmettent le contenu de ConsoleInput à GM_Lockdown.Terminal. Une perte de focus seule ne valide rien. OnPreviewKeyDown transmet Échap à RequestQuit.
2. Terminal normalise la ligne, puis appelle ReportState ou RunDoorCommand. Le jeu traite uniquement les commandes prévues. Une liaison inconnue produit un message et un son bref.
3. RunDoorCommand retrouve la même fonction de verrouillage que la case correspondante. Cette fonction applique le coût, la durée et les contrôles de fin de nuit. La réponse indique l’état obtenu. Une demande répétée ne prolonge pas le verrou.
4. Le GS publie OnStateChanged. RefreshMail affiche la réponse et actualise les messages, sans écraser le texte en cours de saisie.

## Courriels

Les six lignes de [DT_Emails](../../data/DT_Emails.csv) sont numérotées de 1 à 6 dans l’ordre chronologique. S_Email contient Sender, Subject et Body (String, vide) et UnlockMinute (réel, 0). Les minutes correspondent au temps de jeu écoulé.

| Propriétaire | Variables | Défaut |
|---|---|---|
| GM_Lockdown | CommandLine, DoorCode (String) | Vide |
| GS_Lockdown | ConsoleReply, MailBody, Subject1 à Subject6 (Text) | Vide |
| GS_Lockdown | MailCount, MailOpened (Integer) | 0 |

StartRescue puis AdvanceNight appellent PollMail. La fonction compare le temps écoulé à UnlockMinute × 60, ajoute l’objet du prochain message et joue un signal aigu. Les boutons affichent uniquement les courriels reçus. ReadMail vérifie l’index, charge la ligne et publie l’expéditeur, l’objet et le corps avec un son de confirmation. La réception d’un autre message conserve la lecture en cours. Rejouer réinitialise la sélection.

## Essais

- Commander les sept portes dans les deux sens. Vérifier que le premier verrouillage coûte 10 unités, que la répétition est gratuite et que la case suit la commande. Essayer aussi une liaison impossible entre B2 et B4.
- Lire la consigne initiale puis tenter d’ouvrir le sixième courriel avant l’heure. Sauver G1 pour prolonger la partie et vérifier les arrivées à 0, 18, 42, 72, 114 et 150 secondes. À l’aube, vérifier que les portes sont figées puis relancer.
- Dans le jeu Windows, sélectionner le champ de saisie et vérifier que la touche Échap ferme le jeu.
