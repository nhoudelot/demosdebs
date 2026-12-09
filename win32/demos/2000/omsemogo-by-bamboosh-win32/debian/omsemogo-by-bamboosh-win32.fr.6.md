% omsemogo-by-bamboosh-win32(6) Manuel de omse mogo
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Bamboosh
% 2026-12-08

# NOM
omsemogo-by-bamboosh-win32 - lanceur de la démo omse mogo de Bamboosh

# SYNOPSIS
**omsemogo-by-bamboosh-win32** [**\--help** | **\--version**]

# DESCRIPTION
**omsemogo-by-bamboosh-win32** lance *omse mogo*, une démo Windows de
Bamboosh, classée 2e de la compétition « PC 3D accelerated demo » de The
Gathering 2000.

L'exécutable Windows omsemogo-1024x768.exe, la version 1024x768 de la
démo, est lancé avec **wine**(1), dans le préfixe Wine *~/.wine*, et
dessine en OpenGL. La démo n'a pas de fenêtre de configuration : elle
démarre directement en plein écran, avec ses propres bandes noires.

Quand **gamescope**(1) est installé, la démo tourne dans gamescope avec
un écran de 1024x768, que gamescope affiche en plein écran en gardant le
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
    Exemple : `APP_RES=1024x768 omsemogo-by-bamboosh-win32`

**APP_NOKEEPRATIO**
:   Avec une valeur quelconque, n'utilise pas gamescope : la démo passe
    elle-même l'écran en 1024x768.

# FICHIERS
*/usr/share/win32/apps/omsemogo-by-bamboosh-win32/*
:   Les fichiers de la démo : omsemogo-1024x768.exe, omsemogo-640x480.exe
    (la version 640x480, que le lanceur n'utilise pas), dino.obj, heli.obj
    et VR-WO.IT.

*/etc/omsemogo-by-bamboosh-win32.conf*
:   Nom, description et exécutable de la démo, lus par le lanceur.

# BOGUES
Sans gamescope, l'écran passe en 1024x768, et si la démo est tuée,
l'écran peut rester dans ce mode : rétablissez-le avec **xrandr**(1).

# VOIR AUSSI
**wine**(1), **gamescope**(1), https://www.pouet.net/prod.php?which=1091

# AUTEURS
omse mogo a été réalisée par Bamboosh : code par Intellius, musique par
Vermin/Deranged.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
