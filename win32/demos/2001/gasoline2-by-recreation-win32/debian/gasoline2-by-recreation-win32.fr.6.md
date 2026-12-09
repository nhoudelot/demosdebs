% gasoline2-by-recreation-win32(6) Manuel de Gasoline 2
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Recreation
% 2026-12-09

# NOM
gasoline2-by-recreation-win32 - lanceur de la démo Gasoline 2 de Recreation

# SYNOPSIS
**gasoline2-by-recreation-win32** [**\--help** | **\--version**]

# DESCRIPTION
**gasoline2-by-recreation-win32** lance *Gasoline 2*, une démo Windows
de Recreation, classée 13e de la compétition « combined demo » de
l'Assembly 2001.

L'exécutable Windows est lancé avec **wine**(1), dans le préfixe Wine
*~/.wine*. La bibliothèque dxvk remplace le Direct3D 8 de Wine
(Direct3D 8 sur Vulkan). Une fenêtre de configuration, « Gasoline 2 by
recreation », s'ouvre d'abord : gardez le périphérique, choisissez la
résolution, laissez « Fullscreen » et « Hardware T&L » cochés, puis
cliquez sur « OK ».

Quand **gamescope**(1) est installé, la démo tourne dans gamescope avec
un écran de 1024x768, que gamescope affiche en plein écran en gardant le
ratio 4:3 (bandes noires), sans changer le mode de l'écran. Choisissez
alors une résolution jusqu'à 1024x768 : une résolution plus petite est
agrandie par gamescope.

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
    Exemple : `APP_RES=1024x768 gasoline2-by-recreation-win32`

**APP_NOKEEPRATIO**
:   Avec une valeur quelconque, n'utilise pas gamescope : la démo passe
    l'écran dans la résolution choisie dans la fenêtre de configuration.

**APP_DXVK_DEBUG**
:   Avec une valeur quelconque, affiche le HUD de dxvk (DXVK_HUD=full).

# FICHIERS
*/usr/share/win32/apps/gasoline2-by-recreation-win32/*
:   Les fichiers de la démo : gasoline2.exe, data.zip, murikka.mp3, le
    lien fmod.dll vers la bibliothèque FMOD 3.20a du paquet
    fmoddll320a-win32 et les liens d3d8.dll et d3d9.dll vers les DLL de
    dxvk.

*/etc/gasoline2-by-recreation-win32.conf*
:   Nom, description et exécutable de la démo, lus par le lanceur.

# BOGUES
Sans gamescope, l'écran passe dans la résolution choisie, et si la démo
est tuée, l'écran peut rester dans ce mode : rétablissez-le avec
**xrandr**(1).

# VOIR AUSSI
**wine**(1), **gamescope**(1), https://www.pouet.net/prod.php?which=3299

# AUTEURS
Gasoline 2 a été réalisée par Recreation : code par Spector, graphismes
2D et 3D par Los, musique par Gspot.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
