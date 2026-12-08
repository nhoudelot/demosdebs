% fr019poemtoahorse-by-farbrausch-win32(6) Manuel de fr-019: poemtoahorse
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,farbrausch
% 2026-12-08

# NOM
fr019poemtoahorse-by-farbrausch-win32 - lanceur de l'intro fr-019: poemtoahorse de Farbrausch

# SYNOPSIS
**fr019poemtoahorse-by-farbrausch-win32** [**\--help** | **\--version**]

# DESCRIPTION
**fr019poemtoahorse-by-farbrausch-win32** lance *fr-019: poemtoahorse*
(version « newandimproved » 1.10), une intro Windows de 64 Ko de
Farbrausch, classée 1re de la compétition « PC 64k intro » de la
Mekka & Symposium 2002.

L'exécutable Windows est lancé avec **wine**(1), dans le préfixe Wine
*~/.wine*. La bibliothèque dxvk remplace le Direct3D 8 de Wine
(Direct3D 8 sur Vulkan). L'intro passe l'écran en 800x600.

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
:   Lance l'intro dans un bureau virtuel Wine de cette taille, au lieu du
    plein écran et sans gamescope. Exemple :
    `APP_RES=800x600 fr019poemtoahorse-by-farbrausch-win32`

**APP_NOKEEPRATIO**
:   Avec une valeur quelconque, n'utilise pas gamescope : l'intro passe
    elle-même l'écran en 800x600.

**APP_DXVK_DEBUG**
:   Avec une valeur quelconque, affiche le HUD de dxvk (DXVK_HUD=full).

# FICHIERS
*/usr/share/win32/apps/fr019poemtoahorse-by-farbrausch-win32/*
:   L'exécutable de l'intro, fr-019-v110.exe, et les liens vers les
    d3d8.dll et d3d9.dll de dxvk.

*/etc/fr019poemtoahorse-by-farbrausch-win32.conf*
:   Nom, description et exécutable de l'intro, lus par le lanceur.

# BOGUES
Sans gamescope, le mode 800x600 est étiré sur toute la largeur d'un écran
large, et si l'intro est tuée, l'écran peut rester en 800x600 :
rétablissez-le avec **xrandr**(1).

# VOIR AUSSI
**wine**(1), **gamescope**(1), https://www.pouet.net/prod.php?which=5569

# AUTEURS
fr-019: poemtoahorse a été réalisée par Farbrausch : code par Chaos, KB,
Doj et ryg, graphismes par Fiver2, son par Ronny.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
