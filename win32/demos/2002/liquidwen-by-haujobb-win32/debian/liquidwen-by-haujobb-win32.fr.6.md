% liquidwen-by-haujobb-win32(6) Manuel de Liquid... Wen?
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Haujobb
% 2026-12-09

# NOM
liquidwen-by-haujobb-win32 - lanceur de la démo Liquid... Wen? de Haujobb

# SYNOPSIS
**liquidwen-by-haujobb-win32** [**\--help** | **\--version**]

# DESCRIPTION
**liquidwen-by-haujobb-win32** lance *Liquid... Wen?*, une démo Windows
de Haujobb, gagnante de la compétition « combined demo » de l'Assembly
2002.

L'exécutable Windows est lancé avec **wine**(1), dans le préfixe Wine
*~/.wine*, et dessine en OpenGL. Il n'y a pas de fenêtre de
configuration : la démo démarre directement en plein écran en 640x480,
après un écran de chargement.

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
    Exemple : `APP_RES=640x480 liquidwen-by-haujobb-win32`

**APP_NOKEEPRATIO**
:   Avec une valeur quelconque, n'utilise pas gamescope : la démo passe
    l'écran en 640x480.

# FICHIERS
*/usr/share/win32/apps/liquidwen-by-haujobb-win32/*
:   Les fichiers de la démo : liquid.exe, liquid.wen, le dossier data, le
    lien BASS.DLL vers la bibliothèque BASS 1.6a du paquet
    bassdll16a-win32 et le lien ijl11.dll vers l'Intel JPEG Library 1.1.2
    du paquet ijldll112-win32.

*/etc/liquidwen-by-haujobb-win32.conf*
:   Nom, description et exécutable de la démo, lus par le lanceur.

# BOGUES
L'archive est la version de la party, décrite par ses auteurs comme une
« prebugfixed version released in hurry after the party » ; aucune
version finale n'est sortie.

Sans gamescope, l'écran passe en 640x480, étiré sur toute la largeur
d'un écran 16:9 par certains pilotes, et si la démo est tuée, l'écran
peut rester dans ce mode : rétablissez-le avec **xrandr**(1).

# VOIR AUSSI
**wine**(1), **gamescope**(1), https://www.pouet.net/prod.php?which=7130

# AUTEURS
Liquid... Wen? a été réalisée par Haujobb : Visualice, Cynic, Droid, Vic
et Kimmo S.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
