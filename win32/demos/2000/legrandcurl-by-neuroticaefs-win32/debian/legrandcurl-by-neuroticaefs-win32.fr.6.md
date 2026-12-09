% legrandcurl-by-neuroticaefs-win32(6) Manuel de Le grand curl
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Neurotica e.f.s
% 2026-12-08

# NOM
legrandcurl-by-neuroticaefs-win32 - lanceur de la démo Le grand curl de Neurotica e.f.s

# SYNOPSIS
**legrandcurl-by-neuroticaefs-win32** [**\--help** | **\--version**]

# DESCRIPTION
**legrandcurl-by-neuroticaefs-win32** lance *Le grand curl*, une démo
Windows de Neurotica e.f.s, classée 10e de la compétition « PC 3D
accelerated demo » de la Dreamhack 2000.

L'exécutable Windows stub.exe est lancé avec **wine**(1), dans le préfixe
Wine *~/.wine*, et dessine avec le Direct3D de Wine. Une fenêtre de
configuration, « Neurotica Demo System », s'ouvre d'abord : gardez le
périphérique de rendu, choisissez la résolution et la profondeur de
couleurs, cochez « Fullscreen » (« No Sound » coupe le son), puis cliquez
sur « Run! ».

Quand **gamescope**(1) est installé, la démo tourne dans gamescope avec
un écran de 1024x768, que gamescope affiche en plein écran en gardant le
ratio 4:3 (bandes noires), sans changer le mode de l'écran. Choisissez
alors la plus grande résolution proposée.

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
    Exemple : `APP_RES=1024x768 legrandcurl-by-neuroticaefs-win32`

**APP_NOKEEPRATIO**
:   Avec une valeur quelconque, n'utilise pas gamescope : la démo passe
    l'écran dans la résolution choisie dans la fenêtre de configuration.

# FICHIERS
*/usr/share/win32/apps/legrandcurl-by-neuroticaefs-win32/*
:   Les fichiers de la démo : stub.exe, b2k.dll, les parties de la démo
    (data), gfx, music.mp3 et le lien bass.dll vers la bibliothèque
    BASS 0.8a du paquet bassdll08a-win32.

*/etc/legrandcurl-by-neuroticaefs-win32.conf*
:   Nom, description et exécutable de la démo, lus par le lanceur.

# BOGUES
Sans gamescope, l'écran passe dans la résolution choisie, et si la démo
est tuée, l'écran peut rester dans ce mode : rétablissez-le avec
**xrandr**(1).

# VOIR AUSSI
**wine**(1), **gamescope**(1), https://www.pouet.net/prod.php?which=5150

# AUTEURS
Le grand curl a été réalisée par Neurotica e.f.s : .psp, Freaking Dooz,
Colorblind, S!r Charles, Silverstance et Arvid.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
