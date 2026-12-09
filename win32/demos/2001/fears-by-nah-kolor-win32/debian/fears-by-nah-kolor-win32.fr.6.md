% fears-by-nah-kolor-win32(6) Manuel de Fears
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Nah-Kolor
% 2026-12-09

# NOM
fears-by-nah-kolor-win32 - lanceur de la démo Fears de Nah-Kolor

# SYNOPSIS
**fears-by-nah-kolor-win32** [**\--help** | **\--version**]

# DESCRIPTION
**fears-by-nah-kolor-win32** lance *Fears*, une démo Windows de
Nah-Kolor, classée 1re de la compétition « PC demo » de l'Abstract 2001.
Le paquet contient la version finale, publiée après la party.

L'exécutable Windows est lancé avec **wine**(1), dans le préfixe Wine
*~/.wine*, et dessine en OpenGL. La démo démarre directement, en plein
écran en 640x480, sans fenêtre de configuration.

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
    Exemple : `APP_RES=1024x768 fears-by-nah-kolor-win32`

**APP_NOKEEPRATIO**
:   Avec une valeur quelconque, n'utilise pas gamescope : la démo passe
    l'écran en 640x480.

# FICHIERS
*/usr/share/win32/apps/fears-by-nah-kolor-win32/*
:   Les fichiers de la démo : FEARS.exe, DEFAULT.DMO, Fears.mp3, Pw.tga,
    le dossier datas et FMOD.DLL, la bibliothèque sonore FMOD 3.33.

*/etc/fears-by-nah-kolor-win32.conf*
:   Nom, description et exécutable de la démo, lus par le lanceur.

# BOGUES
Sans gamescope, l'écran passe en 640x480, et si la démo est tuée,
l'écran peut rester dans ce mode : rétablissez-le avec **xrandr**(1).

# VOIR AUSSI
**wine**(1), **gamescope**(1), https://www.pouet.net/prod.php?which=3340

# AUTEURS
Fears a été réalisée par Nah-Kolor : code par Performer, graphismes par
Spark (quelques objets par Performer), musique par Siatek de Distort
Waves.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
