% narcoticflower-by-madvirgin-win32(6) Manuel de Narcotic Flower
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Mad Virgin
% 2026-12-08

# NOM
narcoticflower-by-madvirgin-win32 - lanceur de la démo Narcotic Flower de Mad Virgin

# SYNOPSIS
**narcoticflower-by-madvirgin-win32** [**\--help** | **\--version**]

# DESCRIPTION
**narcoticflower-by-madvirgin-win32** lance *Narcotic Flower*, une démo
Windows de Mad Virgin, classée 1re de la compétition « PC 3D accelerated
demo » de la VEP 2000.

L'exécutable Windows est lancé avec **wine**(1), dans le préfixe Wine
*~/.wine*, et dessine en OpenGL. Une fenêtre de configuration, « MV DeMO
Configuration », s'ouvre d'abord : gardez les réglages du son, cochez
« Full screen », choisissez le mode d'affichage, puis cliquez sur « Run
DEMO ».

Quand **gamescope**(1) est installé, la démo tourne dans gamescope avec
un écran de 1024x768, que gamescope affiche en plein écran en gardant le
ratio 4:3 (bandes noires), sans changer le mode de l'écran. Choisissez
alors le plus grand mode d'affichage proposé.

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
    Exemple : `APP_RES=1024x768 narcoticflower-by-madvirgin-win32`

**APP_NOKEEPRATIO**
:   Avec une valeur quelconque, n'utilise pas gamescope : la démo passe
    l'écran dans le mode d'affichage choisi dans la fenêtre de
    configuration.

# FICHIERS
*/usr/share/win32/apps/narcoticflower-by-madvirgin-win32/*
:   Les fichiers de la démo : NarcoticFlower.exe, DEMO.MVD et fmod.dll
    (FMOD 3.6).

*/etc/narcoticflower-by-madvirgin-win32.conf*
:   Nom, description et exécutable de la démo, lus par le lanceur.

# BOGUES
Sans gamescope, l'écran passe dans le mode d'affichage choisi, et si la
démo est tuée, l'écran peut rester dans ce mode : rétablissez-le avec
**xrandr**(1).

# VOIR AUSSI
**wine**(1), **gamescope**(1), https://www.pouet.net/prod.php?which=876

# AUTEURS
Narcotic Flower a été réalisée par Mad Virgin : code par NoaH, graphismes
par Ramona et Freak, musique par Ilke/PasMas, modélisation 3D par
Moneych.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
