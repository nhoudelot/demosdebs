% thedaytheearthwasborn-by-theplanetofleathermoomins-win32(6) Manuel de the day the earth was born
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,The Planet Of Leather Moomins
% 2026-12-08

# NOM
thedaytheearthwasborn-by-theplanetofleathermoomins-win32 - lanceur de la démo the day the earth was born de The Planet Of Leather Moomins

# SYNOPSIS
**thedaytheearthwasborn-by-theplanetofleathermoomins-win32** [**\--help** | **\--version**]

# DESCRIPTION
**thedaytheearthwasborn-by-theplanetofleathermoomins-win32** lance *the
day the earth was born* (version corrigée pour Windows 2000), une démo
Windows de The Planet Of Leather Moomins, classée 2e de la compétition
« PC non 3D accelerated demo » de la Remedy 2000.

L'exécutable Windows est lancé avec **wine**(1), dans le préfixe Wine
*~/.wine*. La bibliothèque d7vk remplace le DirectDraw de Wine
(DirectDraw sur Vulkan). La démo n'a pas de fenêtre de configuration :
elle démarre directement en plein écran.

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
    Exemple : `APP_RES=800x600 thedaytheearthwasborn-by-theplanetofleathermoomins-win32`

**APP_NOKEEPRATIO**
:   Avec une valeur quelconque, n'utilise pas gamescope : la démo change
    elle-même le mode de l'écran.

**APP_DXVK_DEBUG**
:   Avec une valeur quelconque, affiche le HUD de d7vk (DXVK_HUD=full).

# FICHIERS
*/usr/share/win32/apps/thedaytheearthwasborn-by-theplanetofleathermoomins-win32/*
:   Les fichiers de la démo : tpolm_-_the_day_that_earth_was_born.exe,
    Lib.dll, Rasterizer.dll, tekno.xm, les dossiers tekstit et texture, le
    lien bass.dll vers la bibliothèque BASS 0.8a du paquet
    bassdll08a-win32 et le lien vers le ddraw.dll de d7vk.

*/etc/thedaytheearthwasborn-by-theplanetofleathermoomins-win32.conf*
:   Nom, description et exécutable de la démo, lus par le lanceur.

# BOGUES
Sans gamescope, la démo change le mode de l'écran, et si elle est tuée,
l'écran peut rester dans ce mode : rétablissez-le avec **xrandr**(1).

# VOIR AUSSI
**wine**(1), **gamescope**(1), https://www.pouet.net/prod.php?which=328

# AUTEURS
the day the earth was born a été réalisée par The Planet Of Leather
Moomins : code par Reiska, graphismes par Fthr, musique par Dune.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
