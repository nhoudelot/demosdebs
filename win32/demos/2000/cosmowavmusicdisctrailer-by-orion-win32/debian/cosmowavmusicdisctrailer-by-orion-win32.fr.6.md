% cosmowavmusicdisctrailer-by-orion-win32(6) Manuel de Cosmowav Music Disc Trailer
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Orion
% 2026-12-08

# NOM
cosmowavmusicdisctrailer-by-orion-win32 - lanceur de la démo Cosmowav Music Disc Trailer d'Orion

# SYNOPSIS
**cosmowavmusicdisctrailer-by-orion-win32** [**\--help** | **\--version**]

# DESCRIPTION
**cosmowavmusicdisctrailer-by-orion-win32** lance *Cosmowav Music Disc
Trailer*, une démo Windows d'Orion, classée 8e de la compétition
« combined demo » de la Very Important Party 2000.

L'exécutable Windows est lancé avec **wine**(1), dans le préfixe Wine
*~/.wine*. La bibliothèque d7vk remplace le DirectDraw de Wine
(DirectDraw sur Vulkan). Une fenêtre de configuration s'ouvre d'abord :
gardez le pilote et le périphérique, choisissez la résolution, cochez
« Fullscreen », puis cliquez sur « Start ».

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
    Exemple : `APP_RES=1024x768 cosmowavmusicdisctrailer-by-orion-win32`

**APP_NOKEEPRATIO**
:   Avec une valeur quelconque, n'utilise pas gamescope : la démo passe
    l'écran dans la résolution choisie dans la fenêtre de configuration.

**APP_DXVK_DEBUG**
:   Avec une valeur quelconque, affiche le HUD de d7vk (DXVK_HUD=full).

# FICHIERS
*/usr/share/win32/apps/cosmowavmusicdisctrailer-by-orion-win32/*
:   Les fichiers de la démo : CosmoWave.exe, le lien bass.dll vers la
    bibliothèque BASS 1.6a du paquet bassdll16a-win32 (la démo est sortie
    avec BASS 0.8a, qui ne joue aucun son avec Wine) et le lien vers le
    ddraw.dll de d7vk.

*/etc/cosmowavmusicdisctrailer-by-orion-win32.conf*
:   Nom, description et exécutable de la démo, lus par le lanceur.

# BOGUES
Sans gamescope, l'écran passe dans la résolution choisie, et si la démo
est tuée, l'écran peut rester dans ce mode : rétablissez-le avec
**xrandr**(1).

# VOIR AUSSI
**wine**(1), **gamescope**(1), https://www.pouet.net/prod.php?which=27

# AUTEURS
Cosmowav Music Disc Trailer a été réalisée par Orion : code par NiaKoOL
et JaYLeE, graphismes par Splif, Willbe, Sear et Fra, musique par Willbe
et theBBO.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
