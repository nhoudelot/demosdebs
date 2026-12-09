% flashback-by-voidman-win32(6) Manuel de Flashback
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Void Main
% 2026-12-08

# NOM
flashback-by-voidman-win32 - lanceur de la démo Flashback de Void Main

# SYNOPSIS
**flashback-by-voidman-win32** [**\--help** | **\--version**]

# DESCRIPTION
**flashback-by-voidman-win32** lance *Flashback*, une démo Windows de
Void Main, classée 8e de la compétition « PC demo » de la Dialogos 2000.

L'exécutable Windows est lancé avec **wine**(1), dans le préfixe Wine
*~/.wine*. La bibliothèque d7vk remplace le DirectDraw et le Direct3D 7
de Wine (Direct3D 7 sur Vulkan). La démo n'a pas de fenêtre de
configuration : elle démarre directement en plein écran.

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
    Exemple : `APP_RES=800x600 flashback-by-voidman-win32`

**APP_NOKEEPRATIO**
:   Avec une valeur quelconque, n'utilise pas gamescope : la démo change
    elle-même le mode de l'écran.

**APP_DXVK_DEBUG**
:   Avec une valeur quelconque, affiche le HUD de d7vk (DXVK_HUD=full).

# FICHIERS
*/usr/share/win32/apps/flashback-by-voidman-win32/*
:   Les fichiers de la démo : flashback.exe, fmod.dll (FMOD 3.3),
    Sound.mp3 et le lien vers le ddraw.dll de d7vk.

*/etc/flashback-by-voidman-win32.conf*
:   Nom, description et exécutable de la démo, lus par le lanceur.

# BOGUES
Sans gamescope, la démo change le mode de l'écran, et si elle est tuée,
l'écran peut rester dans ce mode : rétablissez-le avec **xrandr**(1).

# VOIR AUSSI
**wine**(1), **gamescope**(1), https://www.pouet.net/prod.php?which=5547

# AUTEURS
Flashback a été réalisée par Void Main.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
