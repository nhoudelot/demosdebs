% whitenoisecantjump-by-alienprophet-win32(6) Manuel de White noise can't jump
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Alien Prophets
% 2026-12-08

# NOM
whitenoisecantjump-by-alienprophet-win32 - lanceur de la démo White noise can't jump d'Alien Prophets

# SYNOPSIS
**whitenoisecantjump-by-alienprophet-win32** [**\--help** | **\--version**]

# DESCRIPTION
**whitenoisecantjump-by-alienprophet-win32** lance *White noise can't
jump*, une démo Windows d'Alien Prophets, classée 1re de la compétition
« PC demo » de la TRSAC 2000.

L'exécutable Windows est lancé avec **wine**(1), dans le préfixe Wine
*~/.wine*. La bibliothèque d7vk remplace le DirectDraw de Wine
(DirectDraw sur Vulkan). Une fenêtre de configuration s'ouvre d'abord :
gardez les options du son, cochez « Fullscreen », puis cliquez sur « Run
Demo » (« I'm a pussy » quitte).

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
    Exemple : `APP_RES=800x600 whitenoisecantjump-by-alienprophet-win32`

**APP_NOKEEPRATIO**
:   Avec une valeur quelconque, n'utilise pas gamescope : la démo change
    elle-même le mode de l'écran.

**APP_DXVK_DEBUG**
:   Avec une valeur quelconque, affiche le HUD de d7vk (DXVK_HUD=full).

# FICHIERS
*/usr/share/win32/apps/whitenoisecantjump-by-alienprophet-win32/*
:   Les fichiers de la démo : demo.exe (qui n'est plus compressé avec UPX),
    drikmit.pis, le lien bass.dll vers la bibliothèque BASS 0.8a du paquet
    bassdll08a-win32 et le lien vers le ddraw.dll de d7vk.

*/etc/whitenoisecantjump-by-alienprophet-win32.conf*
:   Nom, description et exécutable de la démo, lus par le lanceur.

# BOGUES
Sans gamescope, la démo change le mode de l'écran, et si elle est tuée,
l'écran peut rester dans ce mode : rétablissez-le avec **xrandr**(1).

# VOIR AUSSI
**wine**(1), **gamescope**(1), https://www.pouet.net/prod.php?which=775

# AUTEURS
White noise can't jump a été réalisée par Alien Prophets, musique par
Nudge.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
