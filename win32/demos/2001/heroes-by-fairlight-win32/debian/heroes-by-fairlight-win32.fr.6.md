% heroes-by-fairlight-win32(6) Manuel de heroes
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Fairlight
% 2026-12-09

# NOM
heroes-by-fairlight-win32 - lanceur de la cracktro heroes de Fairlight

# SYNOPSIS
**heroes-by-fairlight-win32** [**\--help** | **\--version**]

# DESCRIPTION
**heroes-by-fairlight-win32** lance *heroes*, une cracktro Windows de
Fairlight, avec des super-héros des comics Marvel.

L'exécutable Windows est lancé avec **wine**(1), dans le préfixe Wine
*~/.wine*. La bibliothèque d7vk remplace le DirectDraw de Wine
(DirectDraw sur Vulkan). La cracktro démarre directement, en plein écran
en 640x480, sans fenêtre de configuration.

Quand **gamescope**(1) est installé, la cracktro tourne dans gamescope
avec un écran de 640x480, que gamescope affiche en plein écran en
gardant le ratio 4:3 (bandes noires), sans changer le mode de l'écran.

Sans option, la cracktro est lancée.

# OPTIONS
**\--help**
:   Affiche l'aide et quitte.

**\--version**
:   Affiche le nom du lanceur et le copyright de la cracktro, puis quitte.

# ENVIRONNEMENT
**APP_RES**=*largeur*x*hauteur*
:   Lance la cracktro dans un bureau virtuel Wine de cette taille, au
    lieu du plein écran, sans gamescope.
    Exemple : `APP_RES=1024x768 heroes-by-fairlight-win32`

**APP_NOKEEPRATIO**
:   Avec une valeur quelconque, n'utilise pas gamescope : la cracktro
    passe l'écran en 640x480.

**APP_DXVK_DEBUG**
:   Avec une valeur quelconque, affiche le HUD de d7vk (DXVK_HUD=full).

# FICHIERS
*/usr/share/win32/apps/heroes-by-fairlight-win32/*
:   Les fichiers de la cracktro : 0xdeadbeef.exe, les images JPEG,
    ijl10.dll, l'Intel JPEG Library 1.0.5, et le lien vers le ddraw.dll de
    d7vk.

*/etc/heroes-by-fairlight-win32.conf*
:   Nom, description et exécutable de la cracktro, lus par le lanceur.

# BOGUES
Sans gamescope, l'écran passe en 640x480, et si la cracktro est tuée,
l'écran peut rester dans ce mode : rétablissez-le avec **xrandr**(1).

# VOIR AUSSI
**wine**(1), **gamescope**(1), https://www.pouet.net/prod.php?which=3394

# AUTEURS
heroes a été réalisée par Fairlight : code par Macaw, musique par
Andromeda, logo et police par Graffik.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
