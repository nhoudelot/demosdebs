% attraction-by-themoosebrothersoutbreak-win32(6) Manuel d'Attraction
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,The Moose Brothers and Outbreak
% 2026-12-08

# NOM
attraction-by-themoosebrothersoutbreak-win32 - lanceur de l'intro Attraction de The Moose Brothers et Outbreak

# SYNOPSIS
**attraction-by-themoosebrothersoutbreak-win32** [**\--help** | **\--version**]

# DESCRIPTION
**attraction-by-themoosebrothersoutbreak-win32** lance *Attraction*, une
intro Windows de 64 Ko de The Moose Brothers et Outbreak, classée 6e de la
compétition « combined 64k intro » de l'Assembly 2000.

L'exécutable Windows est lancé avec **wine**(1), dans le préfixe Wine
*~/.wine*, à l'intérieur d'un bureau virtuel Wine de 800x600. La
bibliothèque d7vk remplace le DirectDraw et le Direct3D 7 de Wine
(Direct3D 7 sur Vulkan).

L'intro ouvre d'abord une fenêtre de configuration : gardez le
périphérique de rendu *D7VK HAL*, choisissez un mode vidéo (800x600
correspond au bureau virtuel), puis cliquez sur **Start**.

Sans option, l'intro est lancée.

# OPTIONS
**\--help**
:   Affiche l'aide et quitte.

**\--version**
:   Affiche le nom du lanceur et le copyright de l'intro, puis quitte.

# ENVIRONNEMENT
**APP_DXVK_DEBUG**
:   Avec une valeur quelconque, affiche le HUD de d7vk (DXVK_HUD=full).

# FICHIERS
*/usr/share/win32/apps/attraction-by-themoosebrothersoutbreak-win32/*
:   L'exécutable de l'intro, attract.exe, et le lien vers le ddraw.dll de d7vk.

*/etc/attraction-by-themoosebrothersoutbreak-win32.conf*
:   Nom, description, exécutable et taille du bureau virtuel
    (APP_RES=800x600) de l'intro, lus par le lanceur.

# BOGUES
Les notes d'origine préviennent que l'intro « n'est pas faite pour être
stable ».

# VOIR AUSSI
**wine**(1), https://www.pouet.net/prod.php?which=4332

# AUTEURS
Attraction a été réalisée par The Moose Brothers et Outbreak : code par
Gosub, Breakin et Bizze, graphismes par Thec, musique par Oxygener
(Aardbei).

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
