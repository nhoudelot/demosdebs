% legobasic-by-hybrisnemesis-win32(6) Manuel de LEGO Basics
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Hybris/NEMESIS
% 2026-12-08

# NOM
legobasic-by-hybrisnemesis-win32 - lanceur de la démo LEGO Basics de Hybris/NEMESIS

# SYNOPSIS
**legobasic-by-hybrisnemesis-win32** [**\--help** | **\--version**]

# DESCRIPTION
**legobasic-by-hybrisnemesis-win32** lance *LEGO Basics* (version finale
1.2), une démo Windows de Hybris/NEMESIS, classée 2e de la compétition
« PC demo » de The Party 2000.

L'exécutable Windows est lancé avec **wine**(1), dans le préfixe Wine
*~/.wine*, et dessine en OpenGL par SDL. La démo n'a pas de fenêtre de
configuration : elle démarre directement en plein écran en 800x600.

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
    Exemple : `APP_RES=800x600 legobasic-by-hybrisnemesis-win32`

**APP_NOKEEPRATIO**
:   Avec une valeur quelconque, n'utilise pas gamescope : la démo passe
    elle-même l'écran en 800x600.

# FICHIERS
*/usr/share/win32/apps/legobasic-by-hybrisnemesis-win32/*
:   Les fichiers de la démo : LEGOBasics.exe, SDL.dll, fmod.dll
    (FMOD 3.21), la bibliothèque expat (xmlparse.dll, xmltok.dll), les
    modèles (\*.x3d), les images (\*.jpg, heigh.bmp), LegoBasics.xmo et
    mixdown.mp3.

*/etc/legobasic-by-hybrisnemesis-win32.conf*
:   Nom, description et exécutable de la démo, lus par le lanceur.

# BOGUES
Sans gamescope, l'écran passe en 800x600, et si la démo est tuée,
l'écran peut rester dans ce mode : rétablissez-le avec **xrandr**(1).

# VOIR AUSSI
**wine**(1), **gamescope**(1), https://www.pouet.net/prod.php?which=1323

# AUTEURS
LEGO Basics a été réalisée par Hybris/NEMESIS.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
