% obe-byvirtualdreamsfairlightsumealabs-win32(6) Manuel de OBE
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Virtual Dreams, Fairlight and Sumea Labs
% 2026-12-09

# NOM
obe-byvirtualdreamsfairlightsumealabs-win32 - lanceur de la démo OBE de Virtual Dreams, Fairlight et Sumea Labs

# SYNOPSIS
**obe-byvirtualdreamsfairlightsumealabs-win32** [**\--help** | **\--version**]

# DESCRIPTION
**obe-byvirtualdreamsfairlightsumealabs-win32** lance *OBE*, une démo
Windows de Virtual Dreams, Fairlight et Sumea Labs, classée 10e de la
compétition « combined demo » de l'Assembly 2001.

L'exécutable Windows est lancé avec **wine**(1), dans le préfixe Wine
*~/.wine*. La bibliothèque dxvk remplace le Direct3D 8 de Wine
(Direct3D 8 sur Vulkan). La démo démarre directement, en plein écran en
640x480, sans fenêtre de configuration. Échap quitte la démo.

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
**APP_ARG**=*options*
:   Options passées à obe.exe, listées dans
    */usr/share/doc/obe-byvirtualdreamsfairlightsumealabs-win32/obe.txt* :
    par exemple **-nosound** (sans musique), **-win** (dans une fenêtre),
    **-lowtex** (textures réduites), **-bpp** *n* (16, 24 ou 32 bits par
    pixel).
    Exemple : `APP_ARG=-win obe-byvirtualdreamsfairlightsumealabs-win32`

**APP_RES**=*largeur*x*hauteur*
:   Lance la démo dans un bureau virtuel Wine de cette taille, au lieu du
    plein écran, sans gamescope.
    Exemple : `APP_RES=1024x768 obe-byvirtualdreamsfairlightsumealabs-win32`

**APP_NOKEEPRATIO**
:   Avec une valeur quelconque, n'utilise pas gamescope : la démo passe
    l'écran en 640x480.

**APP_DXVK_DEBUG**
:   Avec une valeur quelconque, affiche le HUD de dxvk (DXVK_HUD=full).

# FICHIERS
*/usr/share/win32/apps/obe-byvirtualdreamsfairlightsumealabs-win32/*
:   Les fichiers de la démo : obe.exe, obe.dat, gd_d3d8.dll (le pilote
    graphique du moteur), fmod.dll (FMOD 3.33), Msvcp60.dll et les liens
    d3d8.dll et d3d9.dll vers les DLL de dxvk.

*/etc/obe-byvirtualdreamsfairlightsumealabs-win32.conf*
:   Nom, description et exécutable de la démo, lus par le lanceur.

# BOGUES
Sans gamescope, l'écran passe en 640x480, et si la démo est tuée,
l'écran peut rester dans ce mode : rétablissez-le avec **xrandr**(1).

# VOIR AUSSI
**wine**(1), **gamescope**(1), https://www.pouet.net/prod.php?which=3300

# AUTEURS
OBE a été réalisée par Virtual Dreams, Fairlight et Sumea Labs : code
par Jani Kajala, graphismes par Jarkko Salminen et Mikko Kodisoja, son
par Sami Arola.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
