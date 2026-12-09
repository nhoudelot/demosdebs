% mikrostrange-by-haujobb-win32(6) Manuel de Mikrostrange
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Haujobb
% 2026-12-08

# NOM
mikrostrange-by-haujobb-win32 - lanceur de la démo Mikrostrange de Haujobb

# SYNOPSIS
**mikrostrange-by-haujobb-win32** [**\--help** | **\--version**]

# DESCRIPTION
**mikrostrange-by-haujobb-win32** lance *Mikrostrange*, une démo Windows
de Haujobb, classée 2e de la compétition « PC demo » de la Mekka &
Symposium 2000.

L'exécutable Windows fscreen.exe, la version plein écran de la démo, est
lancé avec **wine**(1), dans le préfixe Wine *~/.wine*, et dessine en
OpenGL. La démo n'a pas de fenêtre de configuration : elle démarre
directement en plein écran.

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
    Exemple : `APP_RES=800x600 mikrostrange-by-haujobb-win32`

**APP_NOKEEPRATIO**
:   Avec une valeur quelconque, n'utilise pas gamescope : la démo change
    elle-même le mode de l'écran.

# FICHIERS
*/usr/share/win32/apps/mikrostrange-by-haujobb-win32/*
:   Les fichiers de la démo : fscreen.exe (plein écran), windowed.exe
    (dans une fenêtre, que le lanceur n'utilise pas), le dossier data, le
    lien bass.dll vers la bibliothèque BASS 0.8a du paquet
    bassdll08a-win32 et le lien ijl11.dll vers l'Intel JPEG Library 1.1.2
    du paquet ijldll112-win32.

*/etc/mikrostrange-by-haujobb-win32.conf*
:   Nom, description et exécutable de la démo, lus par le lanceur.

# BOGUES
Sans gamescope, la démo change le mode de l'écran, et si elle est tuée,
l'écran peut rester dans ce mode : rétablissez-le avec **xrandr**(1).

# VOIR AUSSI
**wine**(1), **gamescope**(1), https://www.pouet.net/prod.php?which=1092

# AUTEURS
Mikrostrange a été réalisée par Haujobb : code par Hfr et Cynic,
graphismes par Acryl, musique par Rtz.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
