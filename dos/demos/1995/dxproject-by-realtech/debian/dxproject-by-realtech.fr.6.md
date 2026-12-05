% dxproject-by-realtech(6) DX Project | Jeux
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Realtech
% 2026-12-04

# NOM
dxproject-by-realtech - lance la démo MS-DOS DX Project de Realtech dans DOSBox-X

# SYNOPSIS
**dxproject-by-realtech** [**\-\-window** | **\-\-fullscreen** | **\-\-debug** | **\-\-version** | **\-\-help**]

# DESCRIPTION
**DX Project** est une démo pour MS-DOS réalisée par le groupe français
Realtech, 3e de la compétition de démos PC de l'Assembly 1995. Elle
tourne en Super VGA 640x480, avec une musique en Dolby Surround jouée
par le système sonore MCP/AMP d'Otto Chrons.

Code et design : Execom. Graphismes : Guen. Musique et graphismes 3D :
Toalnkor. Musique : Fairnight.

**dxproject-by-realtech** lance la démo dans DOSBox-X, avec une Gravis
UltraSound émulée et la vitesse du processeur au maximum. La démo
affiche d'abord un écran de configuration qui se manie à la souris :
cliquez sur **START DEMO**. La démo mesure ensuite la vitesse de la
carte graphique (Realstone).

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
    **DX** pour la lancer.

**\-\-version**
:   Affiche le nom du lanceur et les informations de copyright, puis quitte.

**\-\-help**
:   Affiche l'aide de la commande et quitte.

# FICHIERS
*/usr/share/dxproject-by-realtech/DX.EXE*
:   L'exécutable MS-DOS de la démo.

*/usr/share/dxproject-by-realtech/dxproject-by-realtech.conf*
:   La configuration de DOSBox-X utilisée par le lanceur.

*/usr/share/doc/dxproject-by-realtech/DX.NFO*
:   Le texte publié avec la démo.

# INFOS
https://www.pouet.net/prod.php?which=955

# BOGUES
L'écran de configuration demande la souris : le lanceur ne peut pas
démarrer la démo tout seul. Les touches Haut puis Entrée lancent aussi
le test de vitesse, mais son écran de résultat attend ensuite la souris.

# VOIR AUSSI
**dosbox-x**(1)

# AUTEURS
La démo a été réalisée par Realtech.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
