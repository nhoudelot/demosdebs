% moralhardcandy-by-blasphemy-win32(6) Manuel de moral hard candy
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Blasphemy
% 2026-12-08

# NOM
moralhardcandy-by-blasphemy-win32 - lanceur de la démo moral hard candy de Blasphemy

# SYNOPSIS
**moralhardcandy-by-blasphemy-win32** [**\--help** | **\--version**]

# DESCRIPTION
**moralhardcandy-by-blasphemy-win32** lance *moral hard candy
[kingsizebullmaster]*, une démo Windows de Blasphemy feat. MD [tpolm],
classée 1re de la compétition « combined demo » de la Summer Encounter 1999.

L'exécutable Windows est lancé avec **wine**(1), dans le préfixe Wine
*~/.wine*. La bibliothèque d7vk remplace le DirectDraw de Wine
(DirectDraw sur Vulkan). La démo n'a pas de fenêtre de configuration :
elle démarre directement en plein écran en 640x480.

Quand **gamescope**(1) est installé, la démo tourne dans gamescope, qui
l'affiche en plein écran en gardant son ratio 4:3 (bandes noires), sans
changer le mode de l'écran.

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
    Exemple : `APP_RES=800x600 moralhardcandy-by-blasphemy-win32`

**APP_NOKEEPRATIO**
:   Avec une valeur quelconque, n'utilise pas gamescope : la démo passe
    elle-même l'écran en 640x480.

**APP_DXVK_DEBUG**
:   Avec une valeur quelconque, affiche le HUD de d7vk (DXVK_HUD=full).

# FICHIERS
*/usr/share/win32/apps/moralhardcandy-by-blasphemy-win32/*
:   Les fichiers de la démo : CANDYW.EXE, CANDY.DAT, 7KINGSI2.XM, BASS.DLL
    (BASS 0.6a) et le lien vers le ddraw.dll de d7vk.

*/etc/moralhardcandy-by-blasphemy-win32.conf*
:   Nom, description et exécutable de la démo, lus par le lanceur.

# BOGUES
Sans gamescope, l'écran passe en 640x480, mode que certains pilotes
étirent sur toute la largeur d'un écran large, et si la démo est tuée,
l'écran peut rester en 640x480 : rétablissez-le avec **xrandr**(1).

La version MS-DOS de la démo (CANDYD.EXE) n'est pas installée.

# VOIR AUSSI
**wine**(1), **gamescope**(1), https://www.pouet.net/prod.php?which=11

# AUTEURS
moral hard candy a été réalisée par Blasphemy : code et graphismes par
Slyde, graphismes par Byter, musique par kschzt.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
