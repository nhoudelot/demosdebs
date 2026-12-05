% just-by-legenddesign(6) Just | Jeux
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Legend Design
% 2026-12-04

# NOM
just-by-legenddesign - lance la démo MS-DOS Just de Legend Design dans DOSBox-X

# SYNOPSIS
**just-by-legenddesign** [**\-\-window** | **\-\-fullscreen** | **\-\-debug** | **\-\-version** | **\-\-help**]

# DESCRIPTION
**Just** est une démo pour MS-DOS réalisée par le groupe allemand Legend
Design, 2e de la compétition de démos PC de la Wired 1995 (version
finale). La musique est jouée par le système sonore DSIK, et n'est
parfaitement synchronisée qu'avec la Gravis UltraSound.

Code : Pit Bull. Images : Sky, Dawnrazor. Graphismes : Dawnrazor, Sky,
Pit Bull, Alpha, Brian, Steam. Musique : Necros. Jingle GUS : Steam.

**just-by-legenddesign** lance la démo dans DOSBox-X, avec une Gravis
UltraSound émulée et la vitesse du processeur au maximum. Pendant la
démo, **+** et **-** règlent le volume, **M** coupe le son et **Échap**
quitte. DOSBox-X se ferme à la fin de la démo.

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
    **JUST** pour la lancer ; **JUST -?** liste les options de la démo
    (carte son, lecture en boucle avec **-L**, modes VGA standard avec
    **-V**).

**\-\-version**
:   Affiche le nom du lanceur et les informations de copyright, puis quitte.

**\-\-help**
:   Affiche l'aide de la commande et quitte.

# FICHIERS
*/usr/share/just-by-legenddesign/JUST.EXE*
:   L'exécutable MS-DOS de la démo.

*/usr/share/just-by-legenddesign/just-by-legenddesign.conf*
:   La configuration de DOSBox-X utilisée par le lanceur.

*/usr/share/doc/just-by-legenddesign/JUST.DOC*
:   Le texte publié avec la démo.

# INFOS
https://www.pouet.net/prod.php?which=1523

# BOGUES
Aucun bogue connu.

# VOIR AUSSI
**dosbox-x**(1)

# AUTEURS
La démo a été réalisée par Legend Design.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
