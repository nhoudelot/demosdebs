% wetookthegreenpill-by-haujobb-win32(6) Manuel de (we took the) greenpill
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Haujobb
% 2026-12-09

# NOM
wetookthegreenpill-by-haujobb-win32 - lanceur de la démo (we took the) greenpill de Haujobb

# SYNOPSIS
**wetookthegreenpill-by-haujobb-win32** [**\--help** | **\--version**]

# DESCRIPTION
**wetookthegreenpill-by-haujobb-win32** lance *(we took the)
greenpill*, une démo Windows de Haujobb, classée 14e de la compétition
« combined demo » de l'Assembly 2001.

L'exécutable Windows est lancé avec **wine**(1), dans le préfixe Wine
*~/.wine*, et dessine en OpenGL. Une fenêtre de configuration s'ouvre
d'abord : choisissez une résolution plein écran (640x480, 800x600 ou
1024x768) ou le mode fenêtré, éventuellement le mode en boucle, puis
cliquez sur « Run Demo ».

Quand **gamescope**(1) est installé, la démo tourne dans gamescope avec
un écran de 1024x768, que gamescope affiche en plein écran en gardant le
ratio 4:3 (bandes noires), sans changer le mode de l'écran. Une
résolution plus petite est agrandie par gamescope.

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
    Exemple : `APP_RES=1024x768 wetookthegreenpill-by-haujobb-win32`

**APP_NOKEEPRATIO**
:   Avec une valeur quelconque, n'utilise pas gamescope : la démo passe
    l'écran dans la résolution choisie dans la fenêtre de configuration.

# FICHIERS
*/usr/share/win32/apps/wetookthegreenpill-by-haujobb-win32/*
:   Les fichiers de la démo : we.exe, le dossier data, le lien BASS.DLL
    vers la bibliothèque BASS 0.8a du paquet bassdll08a-win32 et le lien
    ijl11.dll vers l'Intel JPEG Library 1.1.2 du paquet ijldll112-win32.

*/etc/wetookthegreenpill-by-haujobb-win32.conf*
:   Nom, description et exécutable de la démo, lus par le lanceur.

# BOGUES
Sans gamescope, l'écran passe dans la résolution choisie, et si la démo
est tuée, l'écran peut rester dans ce mode : rétablissez-le avec
**xrandr**(1).

# VOIR AUSSI
**wine**(1), **gamescope**(1), https://www.pouet.net/prod.php?which=3292

# AUTEURS
(we took the) greenpill a été réalisée par Haujobb : code par Droid,
graphismes par Visualice, musique par Xhale.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
