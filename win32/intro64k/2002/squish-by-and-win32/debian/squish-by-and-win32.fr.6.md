% squish-by-and-win32(6) Manuel de Squish
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,AND
% 2026-12-08

# NOM
squish-by-and-win32 - lanceur de l'intro Squish d'AND

# SYNOPSIS
**squish-by-and-win32** [**\--help** | **\--version**]

# DESCRIPTION
**squish-by-and-win32** lance *Squish* (version party), une intro Windows
de 64 Ko d'AND (Dmitry Andreev), classée 1re de la compétition « combined
64k intro » de l'Assembly 2002.

L'exécutable Windows est lancé avec **wine**(1), dans le préfixe Wine
*~/.wine*. La bibliothèque dxvk remplace le Direct3D 8 de Wine
(Direct3D 8 sur Vulkan).

Au démarrage, l'intro demande « 640x480 Fullscreen ? » : *Oui* passe
l'écran en 640x480, *Non* lance l'intro dans une fenêtre de 640x480.

Quand **gamescope**(1) est installé, l'intro tourne dans gamescope, qui
l'affiche en plein écran en gardant son ratio 4:3 (bandes noires), sans
changer le mode de l'écran.

Sans option, l'intro est lancée.

# OPTIONS
**\--help**
:   Affiche l'aide et quitte.

**\--version**
:   Affiche le nom du lanceur et le copyright de l'intro, puis quitte.

# ENVIRONNEMENT
**APP_RES**=*largeur*x*hauteur*
:   Lance l'intro dans un bureau virtuel Wine de cette taille, sans
    gamescope. Exemple : `APP_RES=640x480 squish-by-and-win32`

**APP_NOKEEPRATIO**
:   Avec une valeur quelconque, n'utilise pas gamescope : en plein écran,
    l'intro passe elle-même l'écran en 640x480.

**APP_DXVK_DEBUG**
:   Avec une valeur quelconque, affiche le HUD de dxvk (DXVK_HUD=full).

# FICHIERS
*/usr/share/win32/apps/squish-by-and-win32/*
:   L'exécutable de l'intro, squish.exe, et les liens vers les d3d8.dll
    et d3d9.dll de dxvk.

*/etc/squish-by-and-win32.conf*
:   Nom, description et exécutable de l'intro, lus par le lanceur.

*/usr/share/doc/squish-by-and-win32/readme.txt*
:   Le readme de l'auteur, avec la configuration requise.

# BOGUES
Sans gamescope, le mode 640x480 est étiré sur toute la largeur d'un écran
large, et si l'intro est tuée, l'écran peut rester en 640x480 :
rétablissez-le avec **xrandr**(1).

# VOIR AUSSI
**wine**(1), **gamescope**(1), https://www.pouet.net/prod.php?which=7135

# AUTEURS
Squish a été réalisée par AND (Dmitry Andreev) : code, graphismes et
musique. Le premier monstre de l'intro reprend une version originale
d'Aleksey Vlasov.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
