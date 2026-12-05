% fashion-by-logicdesign(6) Fashion | Jeux
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Logic Design
% 2026-12-05

# NOM
fashion-by-logicdesign - lance la démo MS-DOS Fashion de Logic Design dans DOSBox-X

# SYNOPSIS
**fashion-by-logicdesign** [**\-\-window** | **\-\-fullscreen** | **\-\-debug** | **\-\-version** | **\-\-help**]

# DESCRIPTION
**Fashion** est une démo pour MS-DOS réalisée par le groupe néerlandais
Logic Design, d'abord prévue pour The Party 1995, et publiée le 7 avril
1996 à la X 1996, où elle a gagné la compétition de démos. Sa musique
demande une Gravis UltraSound.

Code : Jace, Balance. Graphismes : Danny, Lowlife. Musique : Jenkins,
Rogue.

**fashion-by-logicdesign** lance la démo dans DOSBox-X, avec une Gravis
UltraSound émulée sur le port 240h et la vitesse du processeur au
maximum. La démo demande d'abord « Do you want [B]igscreen mode or
[M]onitor mode? » : le lanceur répond **M** avec la commande
**AUTOTYPE** de DOSBox-X. DOSBox-X se ferme à la fin de la démo.

DOSBox-X démarre en plein écran, sans sa barre de menu. **F12+F**
bascule entre plein écran et fenêtre, et **Ctrl+F9** quitte.

# OPTIONS
Une seule option peut être donnée.

**\-\-window**
:   Lance la démo dans une fenêtre.

**\-\-fullscreen**
:   Lance la démo en plein écran (par défaut).

**\-\-debug**
:   Lance DOSBox-X sur le lecteur de la démo, sans la lancer. Tapez
    **FASHION** pour la lancer, puis **M** ou **B**.

**\-\-version**
:   Affiche le nom du lanceur et les informations de copyright, puis quitte.

**\-\-help**
:   Affiche l'aide de la commande et quitte.

# FICHIERS
*/usr/share/fashion-by-logicdesign/FASHION.EXE*
:   L'exécutable MS-DOS de la démo, avec ses données.

*/usr/share/fashion-by-logicdesign/fashion-by-logicdesign.conf*
:   La configuration de DOSBox-X utilisée par le lanceur.

*/usr/share/doc/fashion-by-logicdesign/FASHION.DOC*
:   Le texte publié avec la démo.

# INFOS
https://www.pouet.net/prod.php?which=73

# BOGUES
Aucun bogue connu.

# VOIR AUSSI
**dosbox-x**(1)

# AUTEURS
La démo a été réalisée par Logic Design.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
