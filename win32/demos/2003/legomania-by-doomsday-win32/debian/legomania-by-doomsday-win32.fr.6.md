% legomania-by-doomsday-win32(6) Manuel de Legomania
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Doomsday
% 2026-12-09

# NOM
legomania-by-doomsday-win32 - lanceur de la démo Legomania de Doomsday

# SYNOPSIS
**legomania-by-doomsday-win32** [**\--help** | **\--version**]

# DESCRIPTION
**legomania-by-doomsday-win32** lance *Legomania* (version party), une
démo Windows de Doomsday, classée 1re de la compétition « combined
demo » de l'Assembly 2003.

L'exécutable Windows est lancé avec **wine**(1), dans le préfixe Wine
*~/.wine*. La démo utilise OpenGL et la bibliothèque sonore FMOD 3.40.

Une fenêtre de démarrage s'ouvre d'abord, avec le logo de Legomania :
laissez « OpenGL display lists » coché, « OpenGL texture compression »
décoché, « Fullscreen » coché, et choisissez un mode d'écran 4:3, de
400x300 à 1600x1200 (640x480 par défaut), puis cliquez sur « Play > ».
« Exit » quitte.

Quand **gamescope**(1) est installé, la démo tourne dans gamescope avec
un écran de 1600x1200, que gamescope affiche en plein écran en gardant
le ratio 4:3 (bandes noires), sans changer le mode de l'écran.
Choisissez alors 1600x1200 : un mode plus petit est agrandi par
gamescope.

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
    Exemple : `APP_RES=1024x768 legomania-by-doomsday-win32`

**APP_NOKEEPRATIO**
:   Avec une valeur quelconque, n'utilise pas gamescope : la démo passe
    l'écran dans le mode choisi dans la fenêtre de démarrage.

# FICHIERS
*/usr/share/win32/apps/legomania-by-doomsday-win32/*
:   Les fichiers de la démo : dsd_lm.exe, lmania.ogg (la bande son),
    fmod.dll (FMOD 3.40) et le lien ijl11.dll vers l'Intel JPEG Library
    1.1.2 du paquet ijldll112-win32.

*/etc/legomania-by-doomsday-win32.conf*
:   Nom, description et exécutable de la démo, lus par le lanceur.

*~/.wine/drive_c/users/*utilisateur*/AppData/Local/Temp/john316/*
:   Les plugins Demopaja, extraits par la démo à chaque lancement.

# BOGUES
Sans gamescope, l'écran passe dans le mode choisi, étiré sur toute la
largeur d'un écran large, et si la démo est tuée, l'écran peut rester
dans ce mode : rétablissez-le avec **xrandr**(1).

# VOIR AUSSI
**wine**(1), **gamescope**(1), https://www.pouet.net/prod.php?which=10540

# AUTEURS
Legomania a été réalisée par Doomsday avec Moppi Demopaja : programmation
du moteur 3D Vivian par MRI, modélisation 3D, graphismes, textures et
animation par Dice, synchronisation, animation, graphismes et textures
par Wode, bande son et synchronisation par FireStorm, Demopaja et
corrections par Memon de Moppi.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
