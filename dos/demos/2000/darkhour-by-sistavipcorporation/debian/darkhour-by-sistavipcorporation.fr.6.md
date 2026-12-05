% darkhour-by-sistavipcorporation(6) Dark Hour | Jeux
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Sista Vip Corporation
% 2026-12-05

# NOM
darkhour-by-sistavipcorporation - lance la démo MS-DOS Dark Hour de Sista Vip Corporation dans DOSBox-X

# SYNOPSIS
**darkhour-by-sistavipcorporation** [**\-\-window** | **\-\-fullscreen** | **\-\-debug** | **\-\-version** | **\-\-help**]

# DESCRIPTION
**Dark Hour** est une démo pour MS-DOS codée par Key-Real de Sista Vip
Corporation (devenu ensuite Very Important Pictures), classée 21e dans
la compétition de démos PC de Mekka & Symposium 2000. C'est la version
finale 2.7, publiée en 2012. La musique, un module XM, est jouée par le
Useless Sound System sur une Gravis UltraSound ou une Sound Blaster.

**darkhour-by-sistavipcorporation** lance la démo dans DOSBox-X, avec
une Gravis UltraSound émulée et la vitesse du processeur au maximum. Le
Useless Sound System détecte lui-même la Gravis UltraSound. DOSBox-X se
ferme à la fin de la démo, après environ deux minutes et demie.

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
    **DOSDARK** pour la lancer. La démo accepte les paramètres **M**
    (configuration manuelle du son), **L** (démo en boucle), **S**
    (images 640x480 réduites en 320x200) et **?** (aide).

**\-\-version**
:   Affiche le nom du lanceur et les informations de copyright, puis quitte.

**\-\-help**
:   Affiche l'aide de la commande et quitte.

# FICHIERS
*/usr/share/darkhour-by-sistavipcorporation/DOSDARK.EXE*
:   L'exécutable MS-DOS de la démo, avec l'extendeur WDOSX.

*/usr/share/darkhour-by-sistavipcorporation/DARKHOUR.DAT*, */usr/share/darkhour-by-sistavipcorporation/DARKHOUR.XM*
:   Les données et la musique de la démo.

*/usr/share/darkhour-by-sistavipcorporation/darkhour-by-sistavipcorporation.conf*
:   La configuration de DOSBox-X utilisée par le lanceur.

*$XDG_RUNTIME_DIR/darkhour-by-sistavipcorporation*
:   Le dossier de travail propre à l'utilisateur, avec des liens vers
    les fichiers de la démo, monté par DOSBox-X et supprimé à sa
    fermeture.

# INFOS
https://www.pouet.net/prod.php?which=20543

# BOGUES
Aucun bogue connu.

# VOIR AUSSI
**dosbox-x**(1)

# AUTEURS
La démo a été réalisée par Key-Real de Sista Vip Corporation.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
