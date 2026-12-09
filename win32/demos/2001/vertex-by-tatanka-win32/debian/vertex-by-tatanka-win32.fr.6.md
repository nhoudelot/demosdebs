% vertex-by-tatanka-win32(6) Manuel de Vertex
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Tatanka
% 2026-12-09

# NOM
vertex-by-tatanka-win32 - lanceur de la démo Vertex de Tatanka

# SYNOPSIS
**vertex-by-tatanka-win32** [**\--help** | **\--version**]

# DESCRIPTION
**vertex-by-tatanka-win32** lance *Vertex*, une démo Windows de Tatanka,
gagnante de la compétition « PC demo » de l'Addict Anniversary 2001 à
Varsovie. C'est la version finale (v2).

L'exécutable Windows est lancé avec **wine**(1), dans le préfixe Wine
*~/.wine*, et dessine avec le Direct3D 7 de Wine. Une fenêtre de
configuration s'ouvre d'abord : gardez la musique et le périphérique
vidéo, choisissez la résolution 640x480x32 (les auteurs déconseillent
16 bits par pixel), cochez VSYNC pour une animation plus fluide, puis
cliquez sur « Run demo ».

Quand **gamescope**(1) est installé, la démo tourne dans gamescope avec
un écran de 640x480, que gamescope affiche en plein écran en gardant le
ratio 4:3 (bandes noires), sans changer le mode de l'écran. Choisissez
alors 640x480 : une résolution plus petite resterait dans un coin de
l'écran.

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
    Exemple : `APP_RES=1024x768 vertex-by-tatanka-win32`

**APP_NOKEEPRATIO**
:   Avec une valeur quelconque, n'utilise pas gamescope : la démo passe
    l'écran dans la résolution choisie dans la fenêtre de configuration.

# FICHIERS
*/usr/share/win32/apps/vertex-by-tatanka-win32/*
:   Les fichiers de la démo : vertex.exe, hysteria.MP3 (la musique), les
    objets 3D (*.3d) et le lien BASS.DLL vers la bibliothèque BASS 0.7 du
    paquet bassdll07-win32.

*/etc/vertex-by-tatanka-win32.conf*
:   Nom, description et exécutable de la démo, lus par le lanceur.

# BOGUES
Sans gamescope, l'écran passe dans la résolution choisie, et si la démo
est tuée, l'écran peut rester dans ce mode : rétablissez-le avec
**xrandr**(1).

# VOIR AUSSI
**wine**(1), **gamescope**(1), https://www.pouet.net/prod.php?which=1867

# AUTEURS
Vertex a été réalisée par Tatanka : Pyshtoff, HeY, .misha., Graff, Koshu
et Angel.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
