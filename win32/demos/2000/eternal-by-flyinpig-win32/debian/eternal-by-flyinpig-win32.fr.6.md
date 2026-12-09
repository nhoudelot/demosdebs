% eternal-by-flyinpig-win32(6) Manuel de Eternal
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Flyin'Pig
% 2026-12-08

# NOM
eternal-by-flyinpig-win32 - lanceur de la démo Eternal de Flyin'Pig

# SYNOPSIS
**eternal-by-flyinpig-win32** [**\--help** | **\--version**]

# DESCRIPTION
**eternal-by-flyinpig-win32** lance *Eternal*, « a very short Flyin'Pig
production », une démo Windows classée 3e de la compétition « PC demo »
de l'Abort 2000.

L'exécutable Windows est lancé avec **wine**(1), dans le préfixe Wine
*~/.wine*, et dessine avec le DirectDraw et le Direct3D 7 de Wine. La
démo n'a pas de fenêtre de configuration : elle démarre directement en
plein écran en 1024x768, le mode enregistré dans son fichier S3D.CFG.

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
    plein écran, sans gamescope. Le bureau doit faire au moins 1024x768.
    Exemple : `APP_RES=1024x768 eternal-by-flyinpig-win32`

**APP_NOKEEPRATIO**
:   Avec une valeur quelconque, n'utilise pas gamescope : la démo passe
    elle-même l'écran en 1024x768.

# FICHIERS
*/usr/share/win32/apps/eternal-by-flyinpig-win32/*
:   Les fichiers de la démo : Eternal.exe, FMOD.DLL (FMOD 3.21), les
    scènes (\*.SCE), les musiques (\*.XM), FACE.PPM, S3D.CFG (les réglages
    d'affichage) et s3dconfig.exe (l'outil qui écrit S3D.CFG, que le
    lanceur n'utilise pas).

*/etc/eternal-by-flyinpig-win32.conf*
:   Nom, description et exécutable de la démo, lus par le lanceur.

# BOGUES
La démo plante quand l'écran est plus petit que le mode 1024x768 de
S3D.CFG (par exemple un écran de 640x480 dans gamescope).

Sans gamescope, l'écran passe en 1024x768, et si la démo est tuée,
l'écran peut rester dans ce mode : rétablissez-le avec **xrandr**(1).

# VOIR AUSSI
**wine**(1), **gamescope**(1), https://www.pouet.net/prod.php?which=6467

# AUTEURS
Eternal a été réalisée par Flyin'Pig.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
