% explicitsupremacy-by-apocalypsedesign-win32(6) Manuel de Explicit Supremacy
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Apocalypse Design
% 2026-12-08

# NOM
explicitsupremacy-by-apocalypsedesign-win32 - lanceur de la démo Explicit Supremacy d'Apocalypse Design

# SYNOPSIS
**explicitsupremacy-by-apocalypsedesign-win32** [**\--help** | **\--version**]

# DESCRIPTION
**explicitsupremacy-by-apocalypsedesign-win32** lance *Explicit
Supremacy*, une démo Windows d'Apocalypse Design, classée 15e de la
compétition « combined demo » de l'Assembly 2000.

L'exécutable Windows est lancé avec **wine**(1), dans le préfixe Wine
*~/.wine*. La bibliothèque d7vk remplace le DirectDraw et le Direct3D 7
de Wine (Direct3D 7 sur Vulkan). Une fenêtre de configuration,
« Apocalypse Design Demo System », s'ouvre d'abord : gardez le
périphérique « D7VK HAL », choisissez le mode vidéo, « Full Screen »,
cochez « No sound » pour couper le son, puis cliquez sur « OK ».

Quand **gamescope**(1) est installé, la démo tourne dans gamescope avec
un écran de 1024x768, que gamescope affiche en plein écran en gardant le
ratio 4:3 (bandes noires), sans changer le mode de l'écran. Choisissez
alors le plus grand mode vidéo proposé.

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
    Exemple : `APP_RES=1024x768 explicitsupremacy-by-apocalypsedesign-win32`

**APP_NOKEEPRATIO**
:   Avec une valeur quelconque, n'utilise pas gamescope : la démo passe
    l'écran dans le mode vidéo choisi dans la fenêtre de configuration.

**APP_DXVK_DEBUG**
:   Avec une valeur quelconque, affiche le HUD de d7vk (DXVK_HUD=full).

# FICHIERS
*/usr/share/win32/apps/explicitsupremacy-by-apocalypsedesign-win32/*
:   Les fichiers de la démo : Explicit.exe, fmod.dll (FMOD 3.3), fby.mp3,
    info.txt, les dossiers scena et le lien vers le ddraw.dll de d7vk.

*/etc/explicitsupremacy-by-apocalypsedesign-win32.conf*
:   Nom, description et exécutable de la démo, lus par le lanceur.

# BOGUES
Sans gamescope, l'écran passe dans le mode vidéo choisi, et si la démo
est tuée, l'écran peut rester dans ce mode : rétablissez-le avec
**xrandr**(1).

# VOIR AUSSI
**wine**(1), **gamescope**(1), https://www.pouet.net/prod.php?which=1541

# AUTEURS
Explicit Supremacy a été réalisée par Apocalypse Design : code par Turbo,
Here et Ska, graphismes par Z3k, Here, Ska et Turbo, musique par FBY.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
