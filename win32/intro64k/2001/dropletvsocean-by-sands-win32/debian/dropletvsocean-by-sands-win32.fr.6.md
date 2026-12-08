% dropletvsocean-by-sands-win32(6) Manuel de droplet vs. ocean
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,SandS
% 2026-12-08

# NOM
dropletvsocean-by-sands-win32 - lanceur de l'intro droplet vs. ocean de SandS

# SYNOPSIS
**dropletvsocean-by-sands-win32** [**\--help** | **\--version**]

# DESCRIPTION
**dropletvsocean-by-sands-win32** lance *droplet vs. ocean*, une intro
Windows de 64 Ko de SandS (Digimind et Manwe), classée 15e de la
compétition « combined 64k intro » de l'Assembly 2001.

L'exécutable Windows est lancé avec **wine**(1), dans le préfixe Wine
*~/.wine*. La bibliothèque d7vk remplace le DirectDraw de Wine
(DirectDraw sur Vulkan). L'intro tourne en plein écran, en 640x480.

Sans option, l'intro est lancée.

# OPTIONS
**\--help**
:   Affiche l'aide et quitte.

**\--version**
:   Affiche le nom du lanceur et le copyright de l'intro, puis quitte.

# ENVIRONNEMENT
**APP_RES**
:   Avec une taille comme *800x600*, lance l'intro dans un bureau
    virtuel Wine de cette taille.

**APP_DXVK_DEBUG**
:   Avec une valeur quelconque, affiche le HUD de d7vk (DXVK_HUD=full).

# FICHIERS
*/usr/share/win32/apps/dropletvsocean-by-sands-win32/*
:   L'exécutable de l'intro, droplet.exe, et le lien vers le ddraw.dll de d7vk.

*/etc/dropletvsocean-by-sands-win32.conf*
:   Nom, description et exécutable de l'intro, lus par le lanceur.

# BOGUES
Le mode 640x480 est étiré sur toute la largeur d'un écran large.

# VOIR AUSSI
**wine**(1), https://www.pouet.net/prod.php?which=3367

# AUTEURS
droplet vs. ocean a été réalisée par SandS : code par Digimind, musique
par Manwe.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
