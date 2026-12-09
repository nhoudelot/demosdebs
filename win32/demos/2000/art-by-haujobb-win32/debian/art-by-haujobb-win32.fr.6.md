% art-by-haujobb-win32(6) Manuel de aRt
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Haujobb
% 2026-12-08

# NOM
art-by-haujobb-win32 - lanceur de la démo aRt de Haujobb

# SYNOPSIS
**art-by-haujobb-win32** [**\--help** | **\--version**]

# DESCRIPTION
**art-by-haujobb-win32** lance *aRt*, une démo Windows de Haujobb,
classée 2e de la compétition « combined demo » de l'Assembly 2000.

L'exécutable Windows est lancé avec **wine**(1), dans le préfixe Wine
*~/.wine*, et dessine en OpenGL. Une fenêtre de configuration s'ouvre
d'abord : choisissez le mode fenêtré ou un mode plein écran (640x480,
800x600 ou 1024x768), cochez « No Sound » pour couper le son, puis
cliquez sur « Run Demo ».

Quand **gamescope**(1) est installé, la démo tourne dans gamescope avec
un écran de 1024x768, que gamescope affiche en plein écran en gardant le
ratio 4:3 (bandes noires), sans changer le mode de l'écran. Choisissez
alors « 1024x768 Fullscreen ».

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
    Exemple : `APP_RES=1024x768 art-by-haujobb-win32`

**APP_NOKEEPRATIO**
:   Avec une valeur quelconque, n'utilise pas gamescope : la démo passe
    l'écran dans le mode choisi dans la fenêtre de configuration.

# FICHIERS
*/usr/share/win32/apps/art-by-haujobb-win32/*
:   Les fichiers de la démo : Art.exe, le dossier data, le lien BASS.DLL
    vers la bibliothèque BASS 0.8a du paquet bassdll08a-win32 et le lien
    ijl11.dll vers l'Intel JPEG Library 1.1.2 du paquet ijldll112-win32.

*/etc/art-by-haujobb-win32.conf*
:   Nom, description et exécutable de la démo, lus par le lanceur.

# BOGUES
Sans gamescope, l'écran passe dans le mode choisi, et si la démo est
tuée, l'écran peut rester dans ce mode : rétablissez-le avec
**xrandr**(1).

# VOIR AUSSI
**wine**(1), **gamescope**(1), https://www.pouet.net/prod.php?which=125

# AUTEURS
aRt a été réalisée par Haujobb : code par Cynic et Droid, graphismes par
Visualice, musique par Melw.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
