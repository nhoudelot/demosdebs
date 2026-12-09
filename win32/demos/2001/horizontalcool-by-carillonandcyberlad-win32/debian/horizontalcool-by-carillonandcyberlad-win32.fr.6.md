% horizontalcool-by-carillonandcyberlad-win32(6) Manuel de Horizontal Cool
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Carillon & Cyberiad
% 2026-12-09

# NOM
horizontalcool-by-carillonandcyberlad-win32 - lanceur de la démo Horizontal Cool de Carillon & Cyberiad

# SYNOPSIS
**horizontalcool-by-carillonandcyberlad-win32** [**\--help** | **\--version**]

# DESCRIPTION
**horizontalcool-by-carillonandcyberlad-win32** lance *Horizontal Cool*,
une démo Windows de Carillon & Cyberiad (CNCD), classée 8e de la
compétition « combined demo » de l'Assembly 2001. La démo cache un jeu.

L'exécutable Windows est lancé avec **wine**(1), dans le préfixe Wine
*~/.wine*. La bibliothèque dxvk remplace le Direct3D 8 de Wine
(Direct3D 8 sur Vulkan). Une fenêtre de configuration, « come on my
selector », s'ouvre d'abord : choisissez le mode d'affichage (« window »
par défaut, ou une résolution plein écran), gardez les autres réglages,
puis cliquez sur « on ».

Quand **gamescope**(1) est installé, la démo tourne dans gamescope avec
un écran de 1024x768, que gamescope affiche en plein écran en gardant le
ratio 4:3 (bandes noires), sans changer le mode de l'écran. Choisissez
alors un mode plein écran jusqu'à 1024x768 : un mode plus petit est
agrandi par gamescope.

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
    Exemple : `APP_RES=1024x768 horizontalcool-by-carillonandcyberlad-win32`

**APP_NOKEEPRATIO**
:   Avec une valeur quelconque, n'utilise pas gamescope : la démo passe
    l'écran dans le mode choisi dans la fenêtre de configuration.

**APP_DXVK_DEBUG**
:   Avec une valeur quelconque, affiche le HUD de dxvk (DXVK_HUD=full).

# FICHIERS
*/usr/share/win32/apps/horizontalcool-by-carillonandcyberlad-win32/*
:   Les fichiers de la démo : horizontalcool.exe, les DLL du moteur
    (math.dll, polygon.dll, surface.dll, util.dll), les dossiers de
    données, le lien bass.dll vers la bibliothèque BASS 0.8a du paquet
    bassdll08a-win32 et les liens d3d8.dll et d3d9.dll vers les DLL de
    dxvk.

*/etc/horizontalcool-by-carillonandcyberlad-win32.conf*
:   Nom, description et exécutable de la démo, lus par le lanceur.

# BOGUES
Le meilleur score du jeu caché n'est pas enregistré : la démo l'écrit
dans son propre dossier, qui est en lecture seule.

Sans gamescope, l'écran passe dans le mode choisi, et si la démo est
tuée, l'écran peut rester dans ce mode : rétablissez-le avec
**xrandr**(1).

# VOIR AUSSI
**wine**(1), **gamescope**(1), https://www.pouet.net/prod.php?which=3321

# AUTEURS
Horizontal Cool a été réalisée par Carillon & Cyberiad : graphismes et
design par Destop, musique par Yolk.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
