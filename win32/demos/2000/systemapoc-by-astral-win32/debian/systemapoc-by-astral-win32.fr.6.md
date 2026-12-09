% systemapoc-by-astral-win32(6) Manuel de System Apoc
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Astral
% 2026-12-08

# NOM
systemapoc-by-astral-win32 - lanceur de la démo System Apoc d'Astral

# SYNOPSIS
**systemapoc-by-astral-win32** [**\--help** | **\--version**]

# DESCRIPTION
**systemapoc-by-astral-win32** lance *System Apoc*, une démo Windows
d'Astral, classée 12e de la compétition « PC demo » de la Mekka &
Symposium 2000.

L'exécutable Windows est lancé avec **wine**(1), dans le préfixe Wine
*~/.wine*, et dessine en OpenGL. La démo n'a pas de fenêtre de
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
    Exemple : `APP_RES=800x600 systemapoc-by-astral-win32`

**APP_NOKEEPRATIO**
:   Avec une valeur quelconque, n'utilise pas gamescope : la démo change
    elle-même le mode de l'écran.

# FICHIERS
*/usr/share/win32/apps/systemapoc-by-astral-win32/*
:   Les fichiers de la démo : demo-win.exe, astral.scr, astral.pak,
    astral2.pak et alpha2.mp3.

*/etc/systemapoc-by-astral-win32.conf*
:   Nom, description et exécutable de la démo, lus par le lanceur.

# BOGUES
Avec Wine, l'image fait de rapides allers-retours pendant la démo, avec
ou sans gamescope. HAUgyJOBB, réalisée par Astral avec le même moteur,
fait de même.

Sans gamescope, la démo change le mode de l'écran, et si elle est tuée,
l'écran peut rester dans ce mode : rétablissez-le avec **xrandr**(1).

# VOIR AUSSI
**wine**(1), **gamescope**(1), **haugyjobb-by-astral-win32**(6),
https://www.pouet.net/prod.php?which=2582

# AUTEURS
System Apoc a été réalisée par Astral : code et design par A'rpi, code et
modélisation par Strepto, graphismes et scènes 3D par Immortal Rat,
modélisation par Wad, musique par TowerX, graphismes supplémentaires par
Magicboy.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
