% stigma-by-emotive-win32(6) Manuel de Stigma
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Emotive
% 2026-12-09

# NOM
stigma-by-emotive-win32 - lanceur de la démo Stigma d'Emotive

# SYNOPSIS
**stigma-by-emotive-win32** [**\--help** | **\--version**]

# DESCRIPTION
**stigma-by-emotive-win32** lance *Stigma*, une démo Windows d'Emotive,
gagnante de la compétition « PC demo » de l'Ambience 2001.

L'exécutable Windows est lancé avec **wine**(1), dans le préfixe Wine
*~/.wine*. La bibliothèque dxvk remplace le Direct3D 8 de Wine
(Direct3D 8 sur Vulkan). La démo démarre directement, en plein écran en
800x600, sans fenêtre de configuration.

Quand **gamescope**(1) est installé, la démo tourne dans gamescope avec
un écran de 800x600, que gamescope affiche en plein écran en gardant le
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
    Exemple : `APP_RES=1024x768 stigma-by-emotive-win32`

**APP_NOKEEPRATIO**
:   Avec une valeur quelconque, n'utilise pas gamescope : la démo passe
    l'écran en 800x600.

**APP_DXVK_DEBUG**
:   Avec une valeur quelconque, affiche le HUD de dxvk (DXVK_HUD=full).

# FICHIERS
*/usr/share/win32/apps/stigma-by-emotive-win32/*
:   Les fichiers de la démo : Stigma.exe, le dossier Data, le lien
    Bass.dll vers la bibliothèque BASS 0.8a du paquet bassdll08a-win32 et
    les liens d3d8.dll et d3d9.dll vers les DLL de dxvk.

*/tmp/stigma-by-emotive-win32/*
:   Les maillages et cartes que la démo écrit pendant qu'elle tourne,
    copiés là par le lanceur et supprimés à la fin de la démo.

*/etc/stigma-by-emotive-win32.conf*
:   Nom, description et exécutable de la démo, lus par le lanceur.

# BOGUES
L'auteur indique dans l'Infofile que la démo n'est pas terminée.

Sans gamescope, l'écran passe en 800x600, et si la démo est tuée,
l'écran peut rester dans ce mode : rétablissez-le avec **xrandr**(1).

# VOIR AUSSI
**wine**(1), **gamescope**(1), https://www.pouet.net/prod.php?which=1474

# AUTEURS
Stigma a été réalisée par Emotive.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
