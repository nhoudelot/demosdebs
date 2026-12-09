% volatile-by-addict-win32(6) Manuel de Volatile
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,ADDiCT
% 2026-12-08

# NOM
volatile-by-addict-win32 - lanceur de la démo Volatile d'ADDiCT

# SYNOPSIS
**volatile-by-addict-win32** [**\--help** | **\--version**]

# DESCRIPTION
**volatile-by-addict-win32** lance *Volatile*, une démo rapide d'ADDiCT,
classée 3e de la compétition « PC demo » de la Satellite 2000.

L'exécutable Windows est lancé avec **wine**(1), dans le préfixe Wine
*~/.wine*. La bibliothèque d7vk remplace le DirectDraw et le Direct3D 7
de Wine (Direct3D 7 sur Vulkan). Une fenêtre de configuration du moteur
Dragon, « Renderer Setup », s'ouvre d'abord : gardez le périphérique de
rendu et le périphérique Direct3D « D7VK T&L HAL », choisissez la
résolution, le depth buffer et « Fullscreen », puis cliquez sur « OK ».

Quand **gamescope**(1) est installé, la démo tourne dans gamescope avec
un écran de 640x480, que gamescope affiche en plein écran en gardant le
ratio 4:3 (bandes noires), sans changer le mode de l'écran. Gardez alors
la résolution par défaut « 640 x 480 x 16 bpp ».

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
    Exemple : `APP_RES=1024x768 volatile-by-addict-win32`

**APP_NOKEEPRATIO**
:   Avec une valeur quelconque, n'utilise pas gamescope : la démo passe
    l'écran dans la résolution choisie dans la fenêtre de configuration.

**APP_DXVK_DEBUG**
:   Avec une valeur quelconque, affiche le HUD de d7vk (DXVK_HUD=full).

# FICHIERS
*/usr/share/win32/apps/volatile-by-addict-win32/*
:   Les fichiers de la démo : Volatile.exe, Dragon2.dll (le moteur
    Dragon), volatile.alf, File_id.diz, le lien bass.dll vers la
    bibliothèque BASS 0.8a du paquet bassdll08a-win32 et le lien vers le
    ddraw.dll de d7vk.

*/etc/volatile-by-addict-win32.conf*
:   Nom, description et exécutable de la démo, lus par le lanceur.

# BOGUES
Dans gamescope avec un écran plus grand que 640x480 (par exemple
1024x768), la démo joue sa musique mais n'affiche aucune image. Le
lanceur utilise donc un écran de 640x480, dans lequel la fenêtre de
configuration ne propose pas de résolution plus grande. Dans un bureau
virtuel Wine de 1024x768 (**APP_RES**), l'image s'affiche.

Sans gamescope, l'écran passe dans la résolution choisie, et si la démo
est tuée, l'écran peut rester dans ce mode : rétablissez-le avec
**xrandr**(1).

# VOIR AUSSI
**wine**(1), **gamescope**(1), https://www.pouet.net/prod.php?which=828

# AUTEURS
Volatile a été réalisée par ADDiCT : Bayger, Hex, Reve et Neuroup.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
