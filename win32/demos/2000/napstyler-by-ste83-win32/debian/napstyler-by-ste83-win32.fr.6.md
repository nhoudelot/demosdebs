% napstyler-by-ste83-win32(6) Manuel de napstyler
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Ste83
% 2026-12-08

# NOM
napstyler-by-ste83-win32 - lanceur de la démo napstyler de Ste83

# SYNOPSIS
**napstyler-by-ste83-win32** [**\--help** | **\--version**]

# DESCRIPTION
**napstyler-by-ste83-win32** lance *napstyler*, une démo Windows de Ste83
(Deluxe, une subdivision de Woorlic), classée 6e de la compétition
« combined demo » de l'Evoke 2000.

L'exécutable Windows est lancé avec **wine**(1), dans le préfixe Wine
*~/.wine*. La bibliothèque d7vk remplace le DirectDraw de Wine
(DirectDraw sur Vulkan). Une petite fenêtre demande d'abord le mode :
cliquez sur « Fullscreen mode » ou « Windowed mode » dans les 3 secondes.

Quand **gamescope**(1) est installé, la démo tourne dans gamescope avec
un écran de 640x480, que gamescope affiche en plein écran en gardant le
ratio 4:3 (bandes noires), sans changer le mode de l'écran. Choisissez
alors « Fullscreen mode ».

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
    Exemple : `APP_RES=800x600 napstyler-by-ste83-win32`

**APP_NOKEEPRATIO**
:   Avec une valeur quelconque, n'utilise pas gamescope : en plein écran,
    la démo change elle-même le mode de l'écran.

**APP_DXVK_DEBUG**
:   Avec une valeur quelconque, affiche le HUD de d7vk (DXVK_HUD=full).

# FICHIERS
*/usr/share/win32/apps/napstyler-by-ste83-win32/*
:   Les fichiers de la démo : COMPU.EXE, COMPU.TAH, KL-JEPP.MP3,
    INFOFILE.TXT, le lien BASS.DLL vers la bibliothèque BASS 0.7 du paquet
    bassdll07-win32 et le lien vers le ddraw.dll de d7vk.

*/etc/napstyler-by-ste83-win32.conf*
:   Nom, description et exécutable de la démo, lus par le lanceur.

# BOGUES
Sans gamescope, le mode plein écran change le mode de l'écran, et si la
démo est tuée, l'écran peut rester dans ce mode : rétablissez-le avec
**xrandr**(1).

# VOIR AUSSI
**wine**(1), **gamescope**(1), https://www.pouet.net/prod.php?which=13615

# AUTEURS
napstyler a été réalisée par Ste83.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
