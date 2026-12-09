% bluemchen-by-kekse-win32(6) Manuel de Bluemchen
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Kekse
% 2026-12-09

# NOM
bluemchen-by-kekse-win32 - lanceur de la démo Bluemchen de Kekse

# SYNOPSIS
**bluemchen-by-kekse-win32** [**\--help** | **\--version**]

# DESCRIPTION
**bluemchen-by-kekse-win32** lance *Bluemchen*, une démo Windows de
Kekse, classée 5e de la compétition « PC demo » de l'Ambience 2001.

L'exécutable Windows, le lecteur du système de démo Demopaja, est lancé
avec **wine**(1), dans le préfixe Wine *~/.wine*, et dessine en OpenGL.
Une petite fenêtre s'ouvre d'abord : laissez « Fullscreen » coché et
cliquez sur « Play ». La démo tourne en 640x480.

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
    Exemple : `APP_RES=1024x768 bluemchen-by-kekse-win32`

**APP_NOKEEPRATIO**
:   Avec une valeur quelconque, n'utilise pas gamescope : la démo passe
    l'écran en 640x480.

# FICHIERS
*/usr/share/win32/apps/bluemchen-by-kekse-win32/*
:   Les fichiers de la démo : DemopajaPlayer.exe, demo.dmo,
    NurGetraeumt.mp3, le dossier plugins, le lien bass.dll vers la
    bibliothèque BASS 0.8a du paquet bassdll08a-win32 et le lien ijl11.dll
    vers l'Intel JPEG Library 1.1.2 du paquet ijldll112-win32.

*/etc/bluemchen-by-kekse-win32.conf*
:   Nom, description et exécutable de la démo, lus par le lanceur.

# BOGUES
Sans gamescope, l'écran passe en 640x480, et si la démo est tuée,
l'écran peut rester dans ce mode : rétablissez-le avec **xrandr**(1).

# VOIR AUSSI
**wine**(1), **gamescope**(1), https://www.pouet.net/prod.php?which=1496

# AUTEURS
Bluemchen a été réalisée par Schoko de Kekse, sur place pendant
l'Ambience 2001, avec Demopaja de Moppi Productions.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
