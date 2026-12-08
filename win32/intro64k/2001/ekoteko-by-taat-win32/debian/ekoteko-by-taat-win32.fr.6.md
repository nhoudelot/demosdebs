% ekoteko-by-taat-win32(6) Manuel d'Ekoteko
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,tAAt
% 2026-12-08

# NOM
ekoteko-by-taat-win32 - lanceur de l'intro EKOTEKO de tAAt

# SYNOPSIS
**ekoteko-by-taat-win32** [**\--help** | **\--version**]

# DESCRIPTION
**ekoteko-by-taat-win32** lance *EKOTEKO*, une intro Windows de 64 Ko de
tAAt, classée 6e de la compétition « combined 64k intro » de
l'Assembly 2001.

La version fenêtrée de l'intro, ekoteko-windowed.exe, est lancée avec
**wine**(1), dans le préfixe Wine *~/.wine*, dans une fenêtre de
320x200. La bibliothèque d7vk remplace le DirectDraw de Wine
(DirectDraw sur Vulkan).

La version plein écran, ekoteko.exe, est aussi installée. Elle passe
l'écran en 640x480 et affiche l'image de 320x200 en son centre. Pour la
lancer :

    cd /usr/share/win32/apps/ekoteko-by-taat-win32
    WINEDLLOVERRIDES=ddraw=n,b wine ekoteko.exe

Sans option, l'intro fenêtrée est lancée.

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
*/usr/share/win32/apps/ekoteko-by-taat-win32/*
:   Les deux exécutables de l'intro, ekoteko-windowed.exe et
    ekoteko.exe, et le lien vers le ddraw.dll de d7vk.

*/etc/ekoteko-by-taat-win32.conf*
:   Nom, description et exécutable de l'intro, lus par le lanceur.

# VOIR AUSSI
**wine**(1), https://www.pouet.net/prod.php?which=3379

# AUTEURS
EKOTEKO a été réalisée par tAAt : tArzAn, vEiVi, VAviSTUS,
puOLIjOhdediodi, sydänlääke, paparazzi, RallivAIhDE et keLmUharppU.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
