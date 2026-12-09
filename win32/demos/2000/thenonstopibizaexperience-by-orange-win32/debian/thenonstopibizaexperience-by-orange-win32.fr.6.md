% thenonstopibizaexperience-by-orange-win32(6) Manuel de The nonstop Ibiza experience
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Orange
% 2026-12-08

# NOM
thenonstopibizaexperience-by-orange-win32 - lanceur de la démo The nonstop Ibiza experience d'Orange

# SYNOPSIS
**thenonstopibizaexperience-by-orange-win32** [**\--help** | **\--version**]

# DESCRIPTION
**thenonstopibizaexperience-by-orange-win32** lance *The nonstop Ibiza
experience* (version corrigée), une démo Windows d'Orange, classée 5e de
la compétition « combined demo » de l'Assembly 2000.

L'exécutable Windows est lancé avec **wine**(1), dans le préfixe Wine
*~/.wine*. Il dessine avec la bibliothèque OpenPTC, et la bibliothèque
d7vk remplace le DirectDraw de Wine (DirectDraw sur Vulkan). La démo n'a
pas de fenêtre de configuration : elle démarre directement en plein
écran.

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
    Exemple : `APP_RES=800x600 thenonstopibizaexperience-by-orange-win32`

**APP_NOKEEPRATIO**
:   Avec une valeur quelconque, n'utilise pas gamescope : la démo change
    elle-même le mode de l'écran.

**APP_DXVK_DEBUG**
:   Avec une valeur quelconque, affiche le HUD de d7vk (DXVK_HUD=full).

# FICHIERS
*/usr/share/win32/apps/thenonstopibizaexperience-by-orange-win32/*
:   Les fichiers de la démo : demo.exe, la bibliothèque OpenPTC (ptc.dll,
    hermes.dll), le dossier Data, fixed_info.txt, le lien bass.dll vers la
    bibliothèque BASS 0.8a du paquet bassdll08a-win32 et le lien vers le
    ddraw.dll de d7vk.

*/etc/thenonstopibizaexperience-by-orange-win32.conf*
:   Nom, description et exécutable de la démo, lus par le lanceur.

# BOGUES
Sans gamescope, la démo change le mode de l'écran, et si elle est tuée,
l'écran peut rester dans ce mode : rétablissez-le avec **xrandr**(1).

# VOIR AUSSI
**wine**(1), **gamescope**(1), https://www.pouet.net/prod.php?which=129

# AUTEURS
The nonstop Ibiza experience a été réalisée par Orange : code par
Hoplite, graphismes par Derpiipo, musique et code supplémentaire par
Dune.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
