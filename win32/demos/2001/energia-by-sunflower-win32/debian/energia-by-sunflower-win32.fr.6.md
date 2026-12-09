% energia-by-sunflower-win32(6) Manuel de energia
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Sunflower
% 2026-12-09

# NOM
energia-by-sunflower-win32 - lanceur de la démo energia de Sunflower

# SYNOPSIS
**energia-by-sunflower-win32** [**\--help** | **\--version**]

# DESCRIPTION
**energia-by-sunflower-win32** lance *energia*, une démo Windows de
Sunflower, classée 6e de la compétition « combined demo » de l'Assembly
2001. Le paquet contient la version corrigée publiée après la party.

L'exécutable Windows est lancé avec **wine**(1), dans le préfixe Wine
*~/.wine*, et dessine en OpenGL. La démo démarre directement, en plein
écran en 1024x768, sans fenêtre de configuration.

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
    Exemple : `APP_RES=1024x768 energia-by-sunflower-win32`

**APP_NOKEEPRATIO**
:   Avec une valeur quelconque, n'utilise pas gamescope : la démo passe
    l'écran en 1024x768.

# FICHIERS
*/usr/share/win32/apps/energia-by-sunflower-win32/*
:   Les fichiers de la démo : Energia_FIXED.exe, demo.dat, la musique
    RinneRadio-Helsinki_[Crankshaft.mix].mp3 et le lien bass.dll vers la
    bibliothèque BASS 0.8a du paquet bassdll08a-win32.

*/etc/energia-by-sunflower-win32.conf*
:   Nom, description et exécutable de la démo, lus par le lanceur.

# BOGUES
Sans gamescope, l'écran passe en 1024x768, et si la démo est tuée,
l'écran peut rester dans ce mode : rétablissez-le avec **xrandr**(1).

# VOIR AUSSI
**wine**(1), **gamescope**(1), https://www.pouet.net/prod.php?which=3290

# AUTEURS
energia a été réalisée par Sunflower : code par Unreal et Yoghurt,
graphismes par Louie500 et Saffron, musique par Yolk.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
