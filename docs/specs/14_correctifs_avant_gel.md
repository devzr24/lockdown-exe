# Spec 14 · Correctifs avant le gel

Deux correctifs à intégrer par Claude Code : le libellé de refus dans le HUD G1/G2 et l'épilogue du bilan quand personne n'est arrivé à B4. Aucune règle, aucun équilibrage ni aucune collision ne change. Propagation inchangée à 0,08.

## 1. Libellé de refus dans le HUD G1/G2

**But.** Quand un ordre est refusé alors que le groupe reste `Alive`, la ligne du groupe affiche « Refus · Réessayez au prochain pas ». Aujourd'hui le motif n'apparaît que dans le sous-titre radio.

**Variables (GS_Lockdown, sans décision)**

| Nom | Type | Défaut |
|---|---|---|
| `G1RefusedFlag` | Boolean | false |
| `G2RefusedFlag` | Boolean | false |

**Fonctions**
- `GM_Lockdown.RequestMove` : à chaque refus d'un ordre pour un groupe, appelle `GS_Lockdown.SetRefused(GroupId, true)`. Le motif existant et `SW_UI_Denied` restent inchangés.
- `GS_Lockdown.SetRefused(GroupId, Value)` : écrit le drapeau, puis appelle le dispatcher `OnStateChanged`.
- Remise à false : à la modification du statut du groupe (`Moving`, `Evacuated`, `Dead`) et au prochain pas de simulation (`SimInterval`), via la fonction du GameMode qui avance le pas.

**Événements et dispatchers.** Aucun nouveau dispatcher : `OnStateChanged` existe déjà et le HUD y est lié.

**Ordre des nodes (HUD, fonction de libellé d'un groupe)**
1. `Dead` → « Contact perdu ».
2. `Evacuated` → « À B4 · arrivée confirmée ».
3. `Moving` → « En route vers B4 ».
4. `Alive` et drapeau de refus à true → « Refus · Réessayez au prochain pas ».
5. `Alive` et B4 ouverte → « Attend un ordre ».
6. `Alive` sinon → « Attend · B4 fermée ».

Le refus est donc prioritaire sur l'attente seulement. Le libellé garde G1 ou G2 et l'effectif. Ne jamais déduire `Moving` d'une dépense d'énergie ou d'une animation.

**Juice.** Visuel : ligne en ambre pendant le refus, retour à la couleur normale ensuite. Sonore : `SW_UI_Denied` déjà joué par le refus, ne pas le doubler.

**Test**
- B4 ouverte, énergie sous le coût radio, viser un talkie et appuyer sur E : la ligne du groupe passe à « Refus · Réessayez au prochain pas » puis revient à « Attend un ordre » au pas suivant.
- Ordre accepté ensuite : « En route vers B4 », sans trace du refus.
- Pendant un appel entrant, la ligne reste visible. À relever dans l'exe, pas seulement en PIE.
- Régression : `hud_lines_test` et `b_test` passent.

## 2. Épilogue quand personne n'est arrivé à B4

**Constat.** Au cas 0 / 2 / 3, l'épilogue commence par « ÉVACUATION · » et annonce une prise en charge, alors que les deux personnes restantes sont encore dans l'aile.

**Règle.** Dans `GM_Lockdown.ChooseEnding`, quand `EvacuatedCount = 0` et `InsideCount > 0` :
- titre : « ÉVACUATION MANQUÉE », inchangé ;
- épilogue : « Aucun groupe n'a atteint B4. Des personnes sont encore dans l'aile. » ;
- aucune mention de prise en charge.

Sans effet sur « SERVEUR SAUVÉ », « B6 SACRIFIÉ » et « SILENCE RADIO » (0 / 0 / 5). Le sort du serveur reste sur sa ligne dédiée.

**Test (cas du bilan)**

| Cas | À B4 / aile / perdus | Attendu |
|---|---|---|
| B01 · Aucun ordre | 0 / 3 / 2 | ÉVACUATION MANQUÉE, nouveau paragraphe |
| Paquet D | 0 / 2 / 3 | ÉVACUATION MANQUÉE, nouveau paragraphe |
| B06 · Départ impossible | 0 / 5 / 0 | ÉVACUATION MANQUÉE, nouveau paragraphe |
| B02 · Un groupe arrivé | 2 / 3 / 0 | ÉVACUATION, texte actuel |
| B04 · Perte totale | 0 / 0 / 5 | SILENCE RADIO, texte actuel |

Rejouer ensuite un cas avec arrivée à B4 pour vérifier qu'il garde son résultat. Les trois compteurs valent toujours cinq au total.

## 3. Livraison
- Un commit par correctif, puis un paquet Windows identifié par son commit.
- Consigner dans `docs/coordination_claude_codex.md` : commit, chemin de l'exe, résultats dans l'exe et résultats en PIE seulement.
