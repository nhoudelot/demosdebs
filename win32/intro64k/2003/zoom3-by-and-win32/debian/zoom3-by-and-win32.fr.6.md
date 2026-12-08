% zoom3-by-and-win32(6) Manuel de Zoom 3
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,AND
% 2026-12-08

# NOM
zoom3-by-and-win32 - lanceur de l'intro Zoom 3 de AND

# SYNOPSIS
**zoom3-by-and-win32** [**\--help** | **\--version**]

# DESCRIPTION
**zoom3-by-and-win32** lance *Zoom 3 (trance generation)* (version
finale 1.02), une intro Windows de 64 Ko de AND et Cybermag, classée 1re
de la compétition « combined 64k intro » de l'Assembly 2003.

L'exécutable Windows est lancé avec **wine**(1), dans le préfixe Wine
*~/.wine*. La bibliothèque dxvk remplace le Direct3D 9 de Wine
(Direct3D 9 sur Vulkan).

Au démarrage, la fenêtre « ZOOM III v1.02 » propose :

- **Fullscreen** (coché par défaut) et le mode vidéo, jusqu'à 1024x768
  (640x480 par défaut) ;
- **Show FPS**, pour afficher le nombre d'images par seconde ;
- **Disable blur**, pour désactiver le flou de mouvement sur les cartes
  graphiques lentes ;
- **Loop demo**, pour relancer l'intro en boucle.

**Start** lance l'intro, **Exit** quitte.

Quand **gamescope**(1) est installé, l'intro tourne dans gamescope, qui
l'affiche en plein écran en gardant son ratio 4:3 (bandes noires), sans
changer le mode de l'écran. Un mode plus petit que 1024x768 est agrandi
par gamescope.

Sans option, l'intro est lancée.

# OPTIONS
**\--help**
:   Affiche l'aide et quitte.

**\--version**
:   Affiche le nom du lanceur et le copyright de l'intro, puis quitte.

# ENVIRONNEMENT
**APP_RES**=*largeur*x*hauteur*
:   Lance l'intro dans un bureau virtuel Wine de cette taille, au lieu du
    plein écran et sans gamescope. Exemple :
    `APP_RES=800x600 zoom3-by-and-win32`

**APP_NOKEEPRATIO**
:   Avec une valeur quelconque, n'utilise pas gamescope : l'intro passe
    elle-même l'écran dans le mode choisi.

**APP_DXVK_DEBUG**
:   Avec une valeur quelconque, affiche le HUD de dxvk (DXVK_HUD=full).

# FICHIERS
*/usr/share/win32/apps/zoom3-by-and-win32/*
:   L'exécutable de l'intro, zoom3_v1_02.exe, et le lien vers le d3d9.dll
    de dxvk.

*/etc/zoom3-by-and-win32.conf*
:   Nom, description et exécutable de l'intro, lus par le lanceur.

# BOGUES
Sans gamescope, un mode d'écran 4:3 est étiré sur toute la largeur d'un
écran large, et si l'intro est tuée, l'écran peut rester dans ce mode :
rétablissez-le avec **xrandr**(1).

La voix de l'intro utilise l'API Microsoft Speech avec la voix
« Microsoft Sam », que Wine n'a pas : Wine utilise sa propre voix par
défaut, ou aucune.

# VOIR AUSSI
**wine**(1), **gamescope**(1), https://www.pouet.net/prod.php?which=10545

# AUTEURS
Zoom 3 a été réalisée par AND (Dmitry Andreev) : code, idée, design,
modélisation 3D, synthétiseur logiciel, astuce de la voix et musique
additionnelle, et Cybermag (Kyril Neznamov) : musique principale.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
