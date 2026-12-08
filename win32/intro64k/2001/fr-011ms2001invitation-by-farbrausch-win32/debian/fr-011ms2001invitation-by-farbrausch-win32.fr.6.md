% fr-011ms2001invitation-by-farbrausch-win32(6) Manuel de fr-011: ms2001 invitation
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Farbrausch
% 2026-12-08

# NOM
fr-011ms2001invitation-by-farbrausch-win32 - lanceur de l'intro fr-011: ms2001 invitation de Farbrausch

# SYNOPSIS
**fr-011ms2001invitation-by-farbrausch-win32** [**\--help** | **\--version**]

# DESCRIPTION
**fr-011ms2001invitation-by-farbrausch-win32** lance *fr-011: ms2001
invitation*, l'intro d'invitation non officielle à la Mekka Symposium
2001 de Farbrausch, classée 1re de la compétition « PC 64k intro » de
l'Ambience 2001. Elle a été réalisée pendant la party avec le système de
démo de fr-08.

L'exécutable Windows est lancé avec **wine**(1), dans le préfixe Wine
*~/.wine*. La bibliothèque dxvk remplace le Direct3D 8 et le Direct3D 9
de Wine (Direct3D sur Vulkan). L'intro tourne en plein écran, en
640x480.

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
**APP_RES**
:   Avec une taille comme *800x600*, lance l'intro dans un bureau
    virtuel Wine de cette taille, sans gamescope.

**APP_NOKEEPRATIO**
:   Avec une valeur quelconque, n'utilise pas gamescope : l'intro passe
    elle-même l'écran en 640x480.

**APP_DXVK_DEBUG**
:   Avec une valeur quelconque, affiche le HUD de dxvk (DXVK_HUD=full).

# FICHIERS
*/usr/share/win32/apps/fr-011ms2001invitation-by-farbrausch-win32/*
:   L'exécutable de l'intro, fr011.exe, et les liens vers les d3d8.dll
    et d3d9.dll de dxvk.

*/etc/fr-011ms2001invitation-by-farbrausch-win32.conf*
:   Nom, description et exécutable de l'intro, lus par le lanceur.

# BOGUES
Sans gamescope, le mode 640x480 est étiré sur toute la largeur d'un écran
large.

# VOIR AUSSI
**wine**(1), **gamescope**(1), https://www.pouet.net/prod.php?which=1473

# AUTEURS
fr-011: ms2001 invitation a été réalisée par Farbrausch : code par
Chaos, son par KB, avec l'aide de Gizmo.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
