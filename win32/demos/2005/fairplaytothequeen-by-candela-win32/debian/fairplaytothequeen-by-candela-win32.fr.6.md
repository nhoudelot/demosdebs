% fairplaytothequeen-by-candela-win32(6) Manuel de Fair play to the queen
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Candela
% 2026-12-09

# NOM
fairplaytothequeen-by-candela-win32 - lanceur de la démo Fair play to the queen de Candela

# SYNOPSIS
**fairplaytothequeen-by-candela-win32** [**\--help** | **\--version**]

# DESCRIPTION
**fairplaytothequeen-by-candela-win32** lance *Fair play to the queen*,
une démo Windows de Candela, classée 1re dans la compétition de démos
(toutes plateformes) de la Birdie 15 en 2005. Elle célèbre les 10 ans de
Candela, et c'est leur première démo.

L'exécutable Windows est lancé avec **wine**(1), dans le préfixe Wine
*~/.wine*, et dessine en OpenGL. La démo n'a pas de fenêtre de
configuration : elle démarre aussitôt et passe l'écran en 640x480 en
plein écran.

Quand **gamescope**(1) est installé, la démo tourne dans gamescope avec
un écran de 640x480. Gamescope l'affiche en plein écran en gardant son
ratio 4:3 (bandes noires), sans changer le mode de l'écran.

Sans option, la démo est lancée.

# OPTIONS
**\--help**
:   Affiche l'aide et quitte.

**\--version**
:   Affiche le nom du lanceur et le copyright de la démo, puis quitte.

# ENVIRONNEMENT
**APP_RES**=*largeur*x*hauteur*
:   Lance la démo dans un bureau virtuel Wine de cette taille, sans
    gamescope. La démo redimensionne le bureau virtuel en 640x480.
    Exemple : `APP_RES=640x480 fairplaytothequeen-by-candela-win32`

**APP_NOKEEPRATIO**
:   Avec une valeur quelconque, n'utilise pas gamescope : la démo passe
    elle-même l'écran en 640x480.

# FICHIERS
*/usr/share/win32/apps/fairplaytothequeen-by-candela-win32/*
:   Les fichiers de la démo : queen.exe et le dossier data. fmod.dll est
    un lien vers la DLL FMOD 3.75 du paquet fmoddll375-win32.

*/etc/fairplaytothequeen-by-candela-win32.conf*
:   Nom, description et exécutable de la démo, lus par le lanceur.

# BOGUES
Sans gamescope, l'écran passe en 640x480, et si la démo est tuée,
l'écran peut rester dans ce mode : rétablissez-le avec **xrandr**(1).

La démo a été écrite pour une carte graphique GeForce 6800 (version de
la party).

# VOIR AUSSI
**wine**(1), **gamescope**(1), https://www.pouet.net/prod.php?which=17088

# AUTEURS
Fair play to the queen a été réalisée par Candela : musique de teetow,
code de matricks et phobos, niveaux de red com, robot de mad.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
