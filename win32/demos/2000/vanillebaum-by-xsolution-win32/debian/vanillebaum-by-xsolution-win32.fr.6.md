% vanillebaum-by-xsolution-win32(6) Manuel de Vanillebaum
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,xsolution
% 2026-12-08

# NOM
vanillebaum-by-xsolution-win32 - lanceur de la démo Vanillebaum de xsolution

# SYNOPSIS
**vanillebaum-by-xsolution-win32** [**\--help** | **\--version**]

# DESCRIPTION
**vanillebaum-by-xsolution-win32** lance *Vanillebaum* (version de la
party), une démo Windows de xsolution, classée 18e de la compétition « PC
demo » de la Mekka & Symposium 2000.

L'exécutable Windows est lancé avec **wine**(1), dans le préfixe Wine
*~/.wine*, et dessine en OpenGL. La démo demande d'abord « Switch to
Fullscreen? » : répondez « Oui » pour le plein écran, « Non » pour une
fenêtre.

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
    Exemple : `APP_RES=800x600 vanillebaum-by-xsolution-win32`

**APP_NOKEEPRATIO**
:   Avec une valeur quelconque, n'utilise pas gamescope : en plein écran,
    la démo change elle-même le mode de l'écran.

# FICHIERS
*/usr/share/win32/apps/vanillebaum-by-xsolution-win32/*
:   Les fichiers de la démo : vanillebaum.exe, qui contient toutes les
    données, le lien BASS.DLL vers la bibliothèque BASS 0.8a du paquet
    bassdll08a-win32 et le lien ijl11.dll vers l'Intel JPEG Library 1.1.2
    du paquet ijldll112-win32.

*/etc/vanillebaum-by-xsolution-win32.conf*
:   Nom, description et exécutable de la démo, lus par le lanceur.

# BOGUES
Sans gamescope, le plein écran change le mode de l'écran, et si la démo
est tuée, l'écran peut rester dans ce mode : rétablissez-le avec
**xrandr**(1).

# VOIR AUSSI
**wine**(1), **gamescope**(1), https://www.pouet.net/prod.php?which=5100

# AUTEURS
Vanillebaum a été réalisée par xsolution.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
