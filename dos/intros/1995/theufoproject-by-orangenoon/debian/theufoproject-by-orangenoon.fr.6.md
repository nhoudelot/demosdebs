% theufoproject-by-orangenoon(6) The UFO Project | Jeux
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Orange and NoooN
% 2026-12-03

# NOM
theufoproject-by-orangenoon - lance la démo MS-DOS The UFO Project d'Orange et NoooN dans DOSBox-X

# SYNOPSIS
**theufoproject-by-orangenoon** [**\-\-window** | **\-\-fullscreen** | **\-\-debug** | **\-\-version** | **\-\-help**]

# DESCRIPTION
**The UFO Project** est une production pour MS-DOS publiée ensemble par
les groupes Orange et NoooN en décembre 1995. La musique est jouée par
le LCA player 3.02 de Cedric Bermond, qui gère la Gravis UltraSound et
la Sound Blaster.

**theufoproject-by-orangenoon** lance la démo dans DOSBox-X, avec une
Gravis UltraSound émulée et la vitesse du processeur au maximum.
DOSBox-X se ferme à la fin de la démo.

DOSBox-X démarre en plein écran, sans sa barre de menu. **F12+F**
bascule entre plein écran et fenêtre, et **Ctrl+F9** quitte.

# OPTIONS
Une seule option peut être donnée.

**\-\-window**
:   Lance la démo dans une fenêtre.

**\-\-fullscreen**
:   Lance la démo en plein écran (par défaut).

**\-\-debug**
:   Lance DOSBox-X sur le lecteur de la démo, sans la lancer.

**\-\-version**
:   Affiche le nom du lanceur et les informations de copyright, puis quitte.

**\-\-help**
:   Affiche l'aide de la commande et quitte.

# FICHIERS
*/usr/share/theufoproject-by-orangenoon/UFO.EXE*
:   L'exécutable MS-DOS de la démo.

*/usr/share/theufoproject-by-orangenoon/UFO.UFO.init*
:   Le fichier de données de la démo, copié dans
    *$XDG_RUNTIME_DIR/theufoproject-by-orangenoon/UFO.UFO* au lancement.

*$XDG_RUNTIME_DIR/theufoproject-by-orangenoon/*
:   Le dossier de travail de l'utilisateur monté comme lecteur X:, avec
    des liens vers les fichiers de la démo, supprimé à la fermeture de
    DOSBox-X.

*/usr/share/theufoproject-by-orangenoon/theufoproject-by-orangenoon.conf*
:   La configuration de DOSBox-X utilisée par le lanceur.

# INFOS
https://www.pouet.net/prod.php?which=2512

# BOGUES
Aucun bogue connu.

# VOIR AUSSI
**dosbox-x**(1)

# AUTEURS
La démo a été réalisée par Orange et NoooN.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
