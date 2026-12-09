% sunkdemo-by-evilninjamob-win32(6) Manuel de SunkDemo
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Evilninjamob
% 2026-12-08

# NOM
sunkdemo-by-evilninjamob-win32 - lanceur de la démo SunkDemo d'Evilninjamob

# SYNOPSIS
**sunkdemo-by-evilninjamob-win32** [**\--help** | **\--version**]

# DESCRIPTION
**sunkdemo-by-evilninjamob-win32** lance *SunkDemo*, une démo Windows
d'Evilninjamob, classée 8e de la compétition « PC 3D accelerated demo »
de la Dreamhack 2000.

L'exécutable Windows est lancé avec **wine**(1), dans le préfixe Wine
*~/.wine*, et dessine en OpenGL. La démo n'a pas de fenêtre de
configuration : elle démarre directement en plein écran en 640x480.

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
    Exemple : `APP_RES=800x600 sunkdemo-by-evilninjamob-win32`

**APP_NOKEEPRATIO**
:   Avec une valeur quelconque, n'utilise pas gamescope : la démo passe
    elle-même l'écran en 640x480.

# FICHIERS
*/usr/share/win32/apps/sunkdemo-by-evilninjamob-win32/*
:   Les fichiers de la démo : SunkDemo.exe, gaudio1x.dll (sa bibliothèque
    de son) et le dossier data.

*/etc/sunkdemo-by-evilninjamob-win32.conf*
:   Nom, description et exécutable de la démo, lus par le lanceur.

# BOGUES
Sans gamescope, l'écran passe en 640x480, et si la démo est tuée,
l'écran peut rester dans ce mode : rétablissez-le avec **xrandr**(1).

# VOIR AUSSI
**wine**(1), **gamescope**(1), https://www.pouet.net/prod.php?which=6639

# AUTEURS
SunkDemo a été réalisée par Evilninjamob.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
