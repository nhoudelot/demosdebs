% caillou-by-mandarine-win32(6) Manuel de Caillou
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Mandarine
% 2026-12-08

# NOM
caillou-by-mandarine-win32 - lanceur de la démo Caillou de Mandarine

# SYNOPSIS
**caillou-by-mandarine-win32** [**\--help** | **\--version**]

# DESCRIPTION
**caillou-by-mandarine-win32** lance *Caillou*, une démo Windows de
Mandarine, classée 7e de la compétition « PC demo » de la Lucky & Tigrou
Party 2000.

L'exécutable Windows est lancé avec **wine**(1), dans le préfixe Wine
*~/.wine*. La bibliothèque d7vk remplace le DirectDraw et le Direct3D 7
de Wine (Direct3D 7 sur Vulkan). Une fenêtre de configuration, « Select
Rendering DLL », s'ouvre d'abord : gardez le moteur rivaGE D3D et le
pilote, choisissez la résolution, cochez « Fullscreen », puis cliquez sur
« OK ».

Quand **gamescope**(1) est installé, la démo tourne dans gamescope avec
un écran de 1024x768, que gamescope affiche en plein écran en gardant le
ratio 4:3 (bandes noires), sans changer le mode de l'écran. Choisissez
alors la plus grande résolution proposée.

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
    Exemple : `APP_RES=1024x768 caillou-by-mandarine-win32`

**APP_NOKEEPRATIO**
:   Avec une valeur quelconque, n'utilise pas gamescope : la démo passe
    l'écran dans la résolution choisie dans la fenêtre de configuration.

**APP_DXVK_DEBUG**
:   Avec une valeur quelconque, affiche le HUD de d7vk (DXVK_HUD=full).

# FICHIERS
*/usr/share/win32/apps/caillou-by-mandarine-win32/*
:   Les fichiers de la démo : Caillou.exe, le moteur rivaGE (rivaGE.dll,
    rivD3D.dll), Artworks2D, Artworks3D, Music, le lien BASS.DLL vers la
    bibliothèque BASS 0.8a du paquet bassdll08a-win32 et le lien vers le
    ddraw.dll de d7vk.

*/etc/caillou-by-mandarine-win32.conf*
:   Nom, description et exécutable de la démo, lus par le lanceur.

# BOGUES
Sans gamescope, l'écran passe dans la résolution choisie, et si la démo
est tuée, l'écran peut rester dans ce mode : rétablissez-le avec
**xrandr**(1).

# VOIR AUSSI
**wine**(1), **gamescope**(1), https://mandarine.planet-d.net/#Productions

# AUTEURS
Caillou a été réalisée par Mandarine : code par Tuo et Analogue,
graphismes par Danube, Fra et Alexkidd, musique par Kenet et Redribbon.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
