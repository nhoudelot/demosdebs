% purple-by-orion-win32(6) Manuel de Purple
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Orion
% 2026-12-08

# NOM
purple-by-orion-win32 - lanceur de la démo Purple d'Orion

# SYNOPSIS
**purple-by-orion-win32** [**\--help** | **\--version**]

# DESCRIPTION
**purple-by-orion-win32** lance *Purple* (version finale), une démo
Windows d'Orion, classée 4e de la compétition « PC demo » de la Lucky &
Tigrou Party 2000.

L'exécutable Windows est lancé avec **wine**(1), dans le préfixe Wine
*~/.wine*. La bibliothèque d7vk remplace le DirectDraw et le Direct3D 7
de Wine (Direct3D 7 sur Vulkan). Après le logo d'Orion, un menu rond
s'ouvre : choisissez la résolution (640x480, 800x600 ou 1024x768), la
profondeur de couleurs et « Fullscreen », puis « Launch ».

Quand **gamescope**(1) est installé, la démo tourne dans gamescope avec
un écran de 1024x768, que gamescope affiche en plein écran en gardant le
ratio 4:3 (bandes noires), sans changer le mode de l'écran. Choisissez
alors 1024x768 et 32 bit.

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
    Exemple : `APP_RES=1024x768 purple-by-orion-win32`

**APP_NOKEEPRATIO**
:   Avec une valeur quelconque, n'utilise pas gamescope : la démo passe
    l'écran dans la résolution choisie dans le menu.

**APP_DXVK_DEBUG**
:   Avec une valeur quelconque, affiche le HUD de d7vk (DXVK_HUD=full).

# FICHIERS
*/usr/share/win32/apps/purple-by-orion-win32/*
:   Les fichiers de la démo : orion_purple.exe (qui n'est plus compressé
    avec UPX), purple.pak et le lien vers le ddraw.dll de d7vk.

*/etc/purple-by-orion-win32.conf*
:   Nom, description et exécutable de la démo, lus par le lanceur.

# BOGUES
Sans gamescope, l'écran passe dans la résolution choisie, et si la démo
est tuée, l'écran peut rester dans ce mode : rétablissez-le avec
**xrandr**(1).

# VOIR AUSSI
**wine**(1), **gamescope**(1), https://www.pouet.net/prod.php?which=271

# AUTEURS
Purple a été réalisée par Orion : code par NiaKoOL et JaYLeE, graphismes
par Splif et Kacy|GLOU, musique par Willbe et theBBO.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
