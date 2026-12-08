% frektaali-by-taat-win32(6) Manuel de FREKTAALI
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,tAAt
% 2026-12-08

# NOM
frektaali-by-taat-win32 - lanceur de l'intro FREKTAALI de tAAt

# SYNOPSIS
**frektaali-by-taat-win32** [**\--help** | **\--version**]

# DESCRIPTION
**frektaali-by-taat-win32** lance *FREKTAALI*, une intro Windows de 64 Ko
de tAAt, classée 5e de la compétition « combined 64k intro » de
l'Assembly 2000.

La version fenêtrée de l'intro (FREKTA_W.EXE, dans une fenêtre de
320x200) est lancée avec **wine**(1), dans le préfixe Wine *~/.wine*. La
bibliothèque d7vk remplace le DirectDraw de Wine (DirectDraw sur Vulkan).

Sans option, l'intro est lancée.

# OPTIONS
**\--help**
:   Affiche l'aide et quitte.

**\--version**
:   Affiche le nom du lanceur et le copyright de l'intro, puis quitte.

# ENVIRONNEMENT
**APP_RES**=*largeur*x*hauteur*
:   Lance l'intro dans un bureau virtuel Wine de cette taille.
    Exemple : `APP_RES=800x600 frektaali-by-taat-win32`

**APP_DXVK_DEBUG**
:   Avec une valeur quelconque, affiche le HUD de d7vk (DXVK_HUD=full).

# FICHIERS
*/usr/share/win32/apps/frektaali-by-taat-win32/*
:   L'exécutable de l'intro, frekta_w.exe, et le lien vers le ddraw.dll de d7vk.

*/etc/frektaali-by-taat-win32.conf*
:   Nom, description et exécutable de l'intro, lus par le lanceur.

# BOGUES
La version plein écran (FREKTA.EXE, 320x200) plante avec Wine, avec ou
sans d7vk : elle n'est pas installée.

# VOIR AUSSI
**wine**(1), https://www.pouet.net/prod.php?which=550

# AUTEURS
FREKTAALI a été réalisée par tAAt.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
