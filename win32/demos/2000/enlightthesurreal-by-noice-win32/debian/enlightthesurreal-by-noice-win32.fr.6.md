% enlightthesurreal-by-noice-win32(6) Manuel de Enlight the Surreal
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Noice
% 2026-12-08

# NOM
enlightthesurreal-by-noice-win32 - lanceur de la démo Enlight the Surreal de Noice

# SYNOPSIS
**enlightthesurreal-by-noice-win32** [**\--help** | **\--version**]

# DESCRIPTION
**enlightthesurreal-by-noice-win32** lance *Enlight the Surreal*, une
démo Windows de Noice, classée 9e de la compétition « combined demo » de
l'Assembly 2000.

L'exécutable Windows est lancé avec **wine**(1), dans le préfixe Wine
*~/.wine*. La bibliothèque d7vk remplace le DirectDraw de Wine
(DirectDraw sur Vulkan). Une fenêtre de configuration s'ouvre d'abord :
gardez le pilote « DirectX 7 », choisissez le mode « FullScreen », puis
cliquez sur « Goat Lover » pour lancer la démo (« Looser » quitte).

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
    Exemple : `APP_RES=800x600 enlightthesurreal-by-noice-win32`

**APP_NOKEEPRATIO**
:   Avec une valeur quelconque, n'utilise pas gamescope : la démo change
    elle-même le mode de l'écran.

**APP_DXVK_DEBUG**
:   Avec une valeur quelconque, affiche le HUD de d7vk (DXVK_HUD=full).

# FICHIERS
*/usr/share/win32/apps/enlightthesurreal-by-noice-win32/*
:   Les fichiers de la démo : noc_enl.exe, goadll.dll, data.dat, font.ttf,
    music.mp3, sigtab.txt, le lien BASS.DLL vers la bibliothèque BASS 0.8
    du paquet bassdll08-win32 et le lien vers le ddraw.dll de d7vk.

*/etc/enlightthesurreal-by-noice-win32.conf*
:   Nom, description et exécutable de la démo, lus par le lanceur.

# BOGUES
Sans gamescope, la démo change le mode de l'écran, et si elle est tuée,
l'écran peut rester dans ce mode : rétablissez-le avec **xrandr**(1).

# VOIR AUSSI
**wine**(1), **gamescope**(1), https://www.pouet.net/prod.php?which=124

# AUTEURS
Enlight the Surreal a été réalisée par Noice : code et design par Gnilk,
graphismes et design par Flood, musique par Evade.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
