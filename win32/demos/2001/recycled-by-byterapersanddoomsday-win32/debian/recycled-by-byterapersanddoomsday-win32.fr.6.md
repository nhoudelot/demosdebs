% recycled-by-byterapersanddoomsday-win32(6) Manuel de Recycled
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Byterapers Inc. and Doomsday
% 2026-12-09

# NOM
recycled-by-byterapersanddoomsday-win32 - lanceur de la démo Recycled de Byterapers Inc. et Doomsday

# SYNOPSIS
**recycled-by-byterapersanddoomsday-win32** [**\--help** | **\--version**]

# DESCRIPTION
**recycled-by-byterapersanddoomsday-win32** lance *Recycled*, une démo
Windows non accélérée de Byterapers Inc. et Doomsday, classée 3e de la
compétition « combined demo » de l'Assembly 2001.

L'exécutable Windows est lancé avec **wine**(1), dans le préfixe Wine
*~/.wine*. Il dessine en logiciel avec OpenPTC, et la bibliothèque d7vk
remplace le DirectDraw de Wine (DirectDraw sur Vulkan). Une petite
fenêtre s'ouvre d'abord : laissez « Fullscreen » coché et cliquez sur
« Start ». La démo tourne en 640x480.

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
    Exemple : `APP_RES=800x600 recycled-by-byterapersanddoomsday-win32`

**APP_NOKEEPRATIO**
:   Avec une valeur quelconque, n'utilise pas gamescope : la démo passe
    l'écran en 640x480.

**APP_DXVK_DEBUG**
:   Avec une valeur quelconque, affiche le HUD de d7vk (DXVK_HUD=full).

# FICHIERS
*/usr/share/win32/apps/recycled-by-byterapersanddoomsday-win32/*
:   Les fichiers de la démo : recycled.exe, recycled.dat, celebrant.mp3
    (la musique), ptc.dll et hermes.dll (OpenPTC), le lien bass.dll vers
    la bibliothèque BASS 1.6 du paquet bassdll16a-win32 et le lien vers
    le ddraw.dll de d7vk.

*/etc/recycled-by-byterapersanddoomsday-win32.conf*
:   Nom, description et exécutable de la démo, lus par le lanceur.

# BOGUES
Sans gamescope, l'écran passe en 640x480, et si la démo est tuée,
l'écran peut rester dans ce mode : rétablissez-le avec **xrandr**(1).

# VOIR AUSSI
**wine**(1), **gamescope**(1), https://www.pouet.net/prod.php?which=3287

# AUTEURS
Recycled a été réalisée par Byterapers Inc. et Doomsday : code par Sivu
et Mr.Sex, effets par Wode et Dice, graphismes par Wode, Dice et
Kidlove/Scoopex, musique par Firestorm.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
