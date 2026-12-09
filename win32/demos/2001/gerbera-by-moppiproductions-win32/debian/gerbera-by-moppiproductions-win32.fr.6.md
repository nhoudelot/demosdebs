% gerbera-by-moppiproductions-win32(6) Manuel de gerbera
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Moppi Productions
% 2026-12-09

# NOM
gerbera-by-moppiproductions-win32 - lanceur de la démo gerbera de Moppi Productions

# SYNOPSIS
**gerbera-by-moppiproductions-win32** [**\--help** | **\--version**]

# DESCRIPTION
**gerbera-by-moppiproductions-win32** lance *gerbera*, une démo Windows
de Moppi Productions, classée 2e de la compétition « combined demo » de
l'Assembly 2001.

L'exécutable Windows, le lecteur du système de démo Demopaja, est lancé
avec **wine**(1), dans le préfixe Wine *~/.wine*, et dessine en OpenGL.
Une petite fenêtre s'ouvre d'abord : laissez « Fullscreen » coché et
cliquez sur « Play ». La démo tourne en 640x480.

Quand **gamescope**(1) est installé, la démo tourne dans gamescope avec
un écran de 640x480, que gamescope affiche en plein écran en gardant le
ratio 4:3 (bandes noires), sans changer le mode de l'écran.

Sans option, la démo est lancée.

# OPTIONS
**\--help**
:   Affiche l'aide et quitte.

**\--version**
:   Affiche le nom du lanceur et le copyright de la démo, puis quitte.

# ENVIRONNEMENT
**APP_RES**=*largeur*x*hauteur*
:   Lance la démo dans un bureau virtuel Wine de cette taille, au lieu du
    plein écran, sans gamescope.
    Exemple : `APP_RES=1024x768 gerbera-by-moppiproductions-win32`

**APP_NOKEEPRATIO**
:   Avec une valeur quelconque, n'utilise pas gamescope : la démo passe
    l'écran en 640x480.

# FICHIERS
*/usr/share/win32/apps/gerbera-by-moppiproductions-win32/*
:   Les fichiers de la démo : PajaPlayer.exe, gerbera.dat, final_001.mp3,
    le dossier plugins, fmod.dll, la bibliothèque sonore FMOD 3.3, et le
    lien ijl11.dll vers l'Intel JPEG Library 1.1.2 du paquet
    ijldll112-win32.

*/etc/gerbera-by-moppiproductions-win32.conf*
:   Nom, description et exécutable de la démo, lus par le lanceur.

# BOGUES
Sans gamescope, l'écran passe en 640x480, et si la démo est tuée,
l'écran peut rester dans ce mode : rétablissez-le avec **xrandr**(1).

# VOIR AUSSI
**wine**(1), **gamescope**(1), https://www.pouet.net/prod.php?which=3286

# AUTEURS
gerbera a été réalisée par Moppi Productions : code, modélisation et
design par Memon, graphismes 3D et design par Gstep, musique et design
par Sumo Lounge.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
