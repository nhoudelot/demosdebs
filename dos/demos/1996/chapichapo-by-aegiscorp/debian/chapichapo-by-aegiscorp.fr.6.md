% chapichapo-by-aegiscorp(6) Chapi Chapo | Jeux
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Aegis Corp.
% 2026-12-05

# NOM
chapichapo-by-aegiscorp - lance la démo MS-DOS Chapi Chapo d'Aegis Corp. dans DOSBox-X

# SYNOPSIS
**chapichapo-by-aegiscorp** [**\-\-window** | **\-\-fullscreen** | **\-\-debug** | **\-\-version** | **\-\-help**]

# DESCRIPTION
**Chapi Chapo** est une démo pour MS-DOS réalisée par le groupe français
Aegis Corp., inspirée de l'émission pour enfants « Chapi Chapo ». Elle
a d'abord été projetée à la Saturne 1996, à Chelles, où elle a fini 3e
de la compétition de démos PC. La musique, presque un échantillon de la
bande originale de l'émission, est jouée par MikMod 2.10 et demande une
Gravis UltraSound.

Code principal : Lone Runner. Code supplémentaire : Manu Too, Number
Six. Graphismes : Shaman, DGM. Direction artistique : Gandalf.

**chapichapo-by-aegiscorp** lance la démo dans DOSBox-X, avec une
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
    **CHAPI** pour la lancer.

**\-\-version**
:   Affiche le nom du lanceur et les informations de copyright, puis quitte.

**\-\-help**
:   Affiche l'aide de la commande et quitte.

# FICHIERS
*/usr/share/chapichapo-by-aegiscorp/CHAPI.EXE*
:   L'exécutable MS-DOS de la démo, avec l'extendeur DOS/32A.

*/usr/share/chapichapo-by-aegiscorp/RESOURCE.DAT*, */usr/share/chapichapo-by-aegiscorp/MUSIC[1-3].XM*
:   Les données et la musique de la démo.

*/usr/share/chapichapo-by-aegiscorp/chapichapo-by-aegiscorp.conf*
:   La configuration de DOSBox-X utilisée par le lanceur.

*/usr/share/doc/chapichapo-by-aegiscorp/CHAPI.DOC*, */usr/share/doc/chapichapo-by-aegiscorp/AEGIS.NFO*
:   Les textes publiés avec la démo.

# INFOS
https://www.pouet.net/prod.php?which=300

# BOGUES
Aucun bogue connu.

# VOIR AUSSI
**dosbox-x**(1)

# AUTEURS
La démo a été réalisée par Aegis Corp. This product uses DOS/32
Advanced DOS Extender technology.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
