% strangefeelings-by-haujobb-win32(6) Manuel de Strange Feelings
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Haujobb
% 2026-12-08

# NOM
strangefeelings-by-haujobb-win32 - lanceur de la démo Strange Feelings de Haujobb

# SYNOPSIS
**strangefeelings-by-haujobb-win32** [**\--help** | **\--version**]

# DESCRIPTION
**strangefeelings-by-haujobb-win32** lance *Strange Feelings*, une démo
Windows de Haujobb, classée 4e de la compétition « PC demo » de la Mekka
& Symposium 2000.

L'exécutable Windows est lancé avec **wine**(1), dans le préfixe Wine
*~/.wine*, et dessine en OpenGL. Une fenêtre de configuration s'ouvre
d'abord : choisissez « Window » ou un mode plein écran (640x480, 800x600
ou 1024x768), cochez « Looping » pour rejouer la démo en boucle, puis
cliquez sur « START » (« EXIT » quitte).

Quand **gamescope**(1) est installé, la démo tourne dans gamescope avec
un écran de 1024x768, que gamescope affiche en plein écran en gardant le
ratio 4:3 (bandes noires), sans changer le mode de l'écran. Choisissez
alors le mode plein écran 1024x768.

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
    Exemple : `APP_RES=1024x768 strangefeelings-by-haujobb-win32`

**APP_NOKEEPRATIO**
:   Avec une valeur quelconque, n'utilise pas gamescope : la démo passe
    l'écran dans le mode choisi dans la fenêtre de configuration.

# FICHIERS
*/usr/share/win32/apps/strangefeelings-by-haujobb-win32/*
:   Les fichiers de la démo : STRANGE.EXE, STRANGE.MO3, le dossier DATA,
    le lien BASS.DLL vers la bibliothèque BASS 0.8a du paquet
    bassdll08a-win32 et le lien IJL11.DLL vers l'Intel JPEG Library 1.1.2
    du paquet ijldll112-win32.

*/etc/strangefeelings-by-haujobb-win32.conf*
:   Nom, description et exécutable de la démo, lus par le lanceur.

# BOGUES
Sans gamescope, l'écran passe dans le mode choisi, et si la démo est
tuée, l'écran peut rester dans ce mode : rétablissez-le avec
**xrandr**(1).

# VOIR AUSSI
**wine**(1), **gamescope**(1), https://www.pouet.net/prod.php?which=682

# AUTEURS
Strange Feelings a été réalisée par Haujobb : code par Droid, graphismes
par Visualice, musique par Illusion et Melw.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
