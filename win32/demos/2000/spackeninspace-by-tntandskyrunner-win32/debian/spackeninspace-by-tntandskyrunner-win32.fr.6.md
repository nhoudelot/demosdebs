% spackeninspace-by-tntandskyrunner-win32(6) Manuel de Spacken in Space
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,TnT and Skyrunner
% 2026-12-08

# NOM
spackeninspace-by-tntandskyrunner-win32 - lanceur de la démo Spacken in Space de TnT et Skyrunner

# SYNOPSIS
**spackeninspace-by-tntandskyrunner-win32** [**\--help** | **\--version**]

# DESCRIPTION
**spackeninspace-by-tntandskyrunner-win32** lance *Spacken in Space*, une
démo Windows de TnT et Skyrunner, classée 9e de la compétition « PC
demo » de la Dialogos 2000.

L'exécutable Windows est lancé avec **wine**(1), dans le préfixe Wine
*~/.wine*, et dessine en OpenGL. La démo demande d'abord « Would You Like
To Run In FullScreen Mode? » : répondez « Oui » pour le plein écran,
« Non » pour une fenêtre.

Quand **gamescope**(1) est installé, la démo tourne dans gamescope avec
un écran de 640x480, que gamescope affiche en plein écran en gardant le
ratio 4:3 (bandes noires), sans changer le mode de l'écran. Répondez
alors « Oui ».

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
    Exemple : `APP_RES=800x600 spackeninspace-by-tntandskyrunner-win32`

**APP_NOKEEPRATIO**
:   Avec une valeur quelconque, n'utilise pas gamescope : en plein écran,
    la démo change elle-même le mode de l'écran.

# FICHIERS
*/usr/share/win32/apps/spackeninspace-by-tntandskyrunner-win32/*
:   Les fichiers de la démo : Spacken_in_Space.exe, glaux.dll, le dossier
    data et le lien fmod.dll vers la bibliothèque FMOD 3.20a du paquet
    fmoddll320a-win32.

*/etc/spackeninspace-by-tntandskyrunner-win32.conf*
:   Nom, description et exécutable de la démo, lus par le lanceur.

# BOGUES
Sans gamescope, le plein écran change le mode de l'écran, et si la démo
est tuée, l'écran peut rester dans ce mode : rétablissez-le avec
**xrandr**(1).

# VOIR AUSSI
**wine**(1), **gamescope**(1), https://www.pouet.net/prod.php?which=14826

# AUTEURS
Spacken in Space a été réalisée par TnT (code) et Skyrunner (musique).

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
