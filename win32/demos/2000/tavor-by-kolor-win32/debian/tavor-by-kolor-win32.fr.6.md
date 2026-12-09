% tavor-by-kolor-win32(6) Manuel de Tavor
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Kolor
% 2026-12-08

# NOM
tavor-by-kolor-win32 - lanceur de la démo Tavor de Kolor

# SYNOPSIS
**tavor-by-kolor-win32** [**\--help** | **\--version**]

# DESCRIPTION
**tavor-by-kolor-win32** lance *Tavor*, une démo Windows de Kolor,
classée 8e de la compétition « PC demo » de la Mekka & Symposium 2000.

L'exécutable Windows est lancé avec **wine**(1), dans le préfixe Wine
*~/.wine*. Il dessine avec la bibliothèque OpenPTC, et la bibliothèque
d7vk remplace le DirectDraw de Wine (DirectDraw sur Vulkan). La démo n'a
pas de fenêtre de configuration : elle démarre directement en plein écran
en 640x480.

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
    Exemple : `APP_RES=800x600 tavor-by-kolor-win32`

**APP_NOKEEPRATIO**
:   Avec une valeur quelconque, n'utilise pas gamescope : la démo passe
    elle-même l'écran en 640x480.

**APP_DXVK_DEBUG**
:   Avec une valeur quelconque, affiche le HUD de d7vk (DXVK_HUD=full).

# FICHIERS
*/usr/share/win32/apps/tavor-by-kolor-win32/*
:   Les fichiers de la démo : tavor.exe, tavor.wad, TAVOR.mo3, la
    bibliothèque OpenPTC (ptc.dll, hermes.dll), le lien bass.dll vers la
    bibliothèque BASS 0.8a du paquet bassdll08a-win32 et le lien vers le
    ddraw.dll de d7vk.

*/etc/tavor-by-kolor-win32.conf*
:   Nom, description et exécutable de la démo, lus par le lanceur.

# BOGUES
Sans gamescope, l'écran passe en 640x480, et si la démo est tuée,
l'écran peut rester dans ce mode : rétablissez-le avec **xrandr**(1).

# VOIR AUSSI
**wine**(1), **gamescope**(1), https://www.pouet.net/prod.php?which=1085

# AUTEURS
Tavor a été réalisée par Kolor : code et graphismes par Noize, musique
par Kritix.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
