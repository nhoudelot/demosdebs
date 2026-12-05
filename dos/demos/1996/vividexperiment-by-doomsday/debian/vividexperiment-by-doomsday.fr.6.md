% vividexperiment-by-doomsday(6) Vivid Experiment | Jeux
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Doomsday
% 2026-12-05

# NOM
vividexperiment-by-doomsday - lance la démo MS-DOS Vivid Experiment de Doomsday dans DOSBox-X

# SYNOPSIS
**vividexperiment-by-doomsday** [**\-\-window** | **\-\-fullscreen** | **\-\-debug** | **\-\-version** | **\-\-help**]

# DESCRIPTION
**Vivid Experiment** est une démo pour MS-DOS réalisée par le groupe
finlandais Doomsday pour l'Assembly 1996, à Helsinki, où elle a fini 3e
de la compétition de démos PC. Ses deux modules XM sont joués par le
MIDAS Sound System.

Code : Doom. Graphismes : Dice. Musique : Wode.

**vividexperiment-by-doomsday** lance la démo dans DOSBox-X, avec une
Gravis UltraSound émulée sur le port 240h et la vitesse du processeur
au maximum. DOSBox-X se ferme à la fin de la démo.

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
    **VIVID** pour la lancer.

**\-\-version**
:   Affiche le nom du lanceur et les informations de copyright, puis quitte.

**\-\-help**
:   Affiche l'aide de la commande et quitte.

# FICHIERS
*/usr/share/vividexperiment-by-doomsday/VIVID.EXE*
:   L'exécutable MS-DOS de la démo, avec ses données et l'extendeur
    DOS/32A.

*/usr/share/vividexperiment-by-doomsday/EXPRMNT1.XM*, */usr/share/vividexperiment-by-doomsday/EXPRMNT2.XM*
:   La musique de la démo.

*/usr/share/vividexperiment-by-doomsday/vividexperiment-by-doomsday.conf*
:   La configuration de DOSBox-X utilisée par le lanceur.

*/usr/share/doc/vividexperiment-by-doomsday/STUPHPH.NFO*
:   Le texte publié avec la démo.

# INFOS
https://www.pouet.net/prod.php?which=2167

# BOGUES
Aucun bogue connu.

# VOIR AUSSI
**dosbox-x**(1)

# AUTEURS
La démo a été réalisée par Doomsday. This product uses DOS/32 Advanced
DOS Extender technology.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
