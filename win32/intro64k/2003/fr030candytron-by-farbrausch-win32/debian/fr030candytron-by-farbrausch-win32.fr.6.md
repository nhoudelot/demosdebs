% fr030candytron-by-farbrausch-win32(6) Manuel de fr-030: candytron
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,farbrausch
% 2026-12-08

# NOM
fr030candytron-by-farbrausch-win32 - lanceur de l'intro fr-030: candytron de Farbrausch

# SYNOPSIS
**fr030candytron-by-farbrausch-win32** [**\--help** | **\--version**]

# DESCRIPTION
**fr030candytron-by-farbrausch-win32** lance *fr-030: candytron* (version
finale 1.01), une intro Windows de 64 Ko de Farbrausch, classée 2e de la
compétition « PC 64k intro » de la Breakpoint 2003.

L'exécutable Windows est lancé avec **wine**(1), dans le préfixe Wine
*~/.wine*. La bibliothèque dxvk remplace le Direct3D 9 de Wine
(Direct3D 9 sur Vulkan). L'intro n'a pas de fenêtre de configuration :
elle affiche un écran noir pendant quelques secondes, le temps de
calculer ses données, puis passe l'écran en 800x600.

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
    `APP_RES=800x600 fr030candytron-by-farbrausch-win32`

**APP_NOKEEPRATIO**
:   Avec une valeur quelconque, n'utilise pas gamescope : l'intro passe
    elle-même l'écran en 800x600.

**APP_DXVK_DEBUG**
:   Avec une valeur quelconque, affiche le HUD de dxvk (DXVK_HUD=full).

# FICHIERS
*/usr/share/win32/apps/fr030candytron-by-farbrausch-win32/*
:   L'exécutable de l'intro, fr030-candytron-final-101.exe, et le lien
    vers le d3d9.dll de dxvk.

*/etc/fr030candytron-by-farbrausch-win32.conf*
:   Nom, description et exécutable de l'intro, lus par le lanceur.

# BOGUES
Sans gamescope, le mode 800x600 est étiré sur toute la largeur d'un écran
large, et si l'intro est tuée, l'écran peut rester en 800x600 :
rétablissez-le avec **xrandr**(1).

# VOIR AUSSI
**wine**(1), **gamescope**(1), https://www.pouet.net/prod.php?which=9424

# AUTEURS
fr-030: candytron a été réalisée par Farbrausch : code (système de base,
moteur 3D, générateur de textures, code principal de l'outil) par Chaos,
code (moteur de maillages, effets de post-traitement, compresseur
d'exécutable) par ryg, textures, modèles, animations et synchronisation
par Gizmo, musique, code sonore et synthèse vocale par KB.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
