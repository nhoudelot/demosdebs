% secretultradry-by-broncs(6) Secret Ultra Dry | Jeux
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Broncs
% 2026-12-06

# NOM
secretultradry-by-broncs - lance la démo MS-DOS Secret Ultra Dry de Broncs dans DOSBox-X

# SYNOPSIS
**secretultradry-by-broncs** [**\-\-window** | **\-\-fullscreen** | **\-\-debug** | **\-\-version** | **\-\-help**]

# DESCRIPTION
**Secret Ultra Dry** est une démo pour MS-DOS réalisée par le groupe
tchèque Broncs, une parodie de publicités pour déodorant, classée 3e
dans la compétition de démos PC de Demobit 2000. Elle tourne sur le
moteur de démo Sagvan32b de ReDox, en VESA 2.0 et en haute couleur, et
sa musique est jouée par MIDAS sur une Gravis UltraSound ou une Sound
Blaster.

Crédits (FILE_ID.DIZ) : d.ment, redoks, hellboy (graphismes), pherda
(musique).

**secretultradry-by-broncs** lance la démo dans DOSBox-X, avec une
Gravis UltraSound émulée, 64 Mo de mémoire et la vitesse du processeur
au maximum. MIDAS détecte lui-même la Gravis UltraSound. DOSBox-X se
ferme à la fin de la démo, après environ trois minutes.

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
    **SUD** pour la lancer.

**\-\-version**
:   Affiche le nom du lanceur et les informations de copyright, puis quitte.

**\-\-help**
:   Affiche l'aide de la commande et quitte.

# FICHIERS
*/usr/share/secretultradry-by-broncs/SUD.EXE*, */usr/share/secretultradry-by-broncs/CWSDPMI.EXE*
:   L'exécutable MS-DOS de la démo (DJGPP) et son hôte DPMI.

*/usr/share/secretultradry-by-broncs/SUD.DAT*, */usr/share/secretultradry-by-broncs/SUD.PLG*, */usr/share/secretultradry-by-broncs/SUD.XM*
:   Les données, le script et la musique de la démo.

*/usr/share/secretultradry-by-broncs/secretultradry-by-broncs.conf*
:   La configuration de DOSBox-X utilisée par le lanceur.

# INFOS
https://www.pouet.net/prod.php?which=895

# BOGUES
Aucun bogue connu.

# VOIR AUSSI
**dosbox-x**(1)

# AUTEURS
La démo a été réalisée par Broncs.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
