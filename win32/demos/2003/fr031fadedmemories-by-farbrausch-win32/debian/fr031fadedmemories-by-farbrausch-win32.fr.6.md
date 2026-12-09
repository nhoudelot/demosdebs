% fr031fadedmemories-by-farbrausch-win32(6) Manuel de fr-031: faded memories
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Farbrausch
% 2026-12-09

# NOM
fr031fadedmemories-by-farbrausch-win32 - lanceur de la démo fr-031: faded memories de Farbrausch

# SYNOPSIS
**fr031fadedmemories-by-farbrausch-win32** [**\--help** | **\--version**]

# DESCRIPTION
**fr031fadedmemories-by-farbrausch-win32** lance *fr-031: faded
memories*, une démo Windows de Farbrausch, classée 12e de la compétition
« combined demo » de l'Assembly 2003.

L'exécutable Windows est lancé avec **wine**(1), dans le préfixe Wine
*~/.wine*. La bibliothèque dxvk remplace le Direct3D 9 de Wine
(Direct3D 9 sur Vulkan).

Une fenêtre de configuration, « Werkkzeug », s'ouvre d'abord :

- *Screen Resolution* : le mode d'écran de la démo ; 1024x768 est
  recommandé.
- *Multisampling / Anti-Aliasing* : désactivé par défaut.
- *Monitor Aspect Ratio* : 4:3, 16:10 ou 16:9. Choisissez le ratio de
  votre écran : l'image garde alors ses proportions, même quand un mode
  4:3 est étiré sur toute la largeur d'un écran large.
- *Loop Demo*, *Wait for VBlank* et *Windowed*.

Cliquez sur « Start » pour lancer la démo, ou sur « Cancel » pour
quitter.

Sans option, la démo est lancée.

# OPTIONS
**\--help**
:   Affiche l'aide et quitte.

**\--version**
:   Affiche le nom du lanceur et le copyright de la démo, puis quitte.

# ENVIRONNEMENT
**APP_RES**=*largeur*x*hauteur*
:   Lance la démo dans un bureau virtuel Wine de cette taille, au lieu du
    plein écran. Cochez « Windowed » dans la fenêtre de configuration, ou
    choisissez la taille du bureau virtuel.
    Exemple : `APP_RES=1024x768 fr031fadedmemories-by-farbrausch-win32`

**APP_DXVK_DEBUG**
:   Avec une valeur quelconque, affiche le HUD de dxvk (DXVK_HUD=full).

# FICHIERS
*/usr/share/win32/apps/fr031fadedmemories-by-farbrausch-win32/*
:   L'exécutable de la démo, fr-031.exe, et le lien d3d9.dll vers la DLL
    de dxvk.

*/etc/fr031fadedmemories-by-farbrausch-win32.conf*
:   Nom, description et exécutable de la démo, lus par le lanceur.

*/usr/share/doc/fr031fadedmemories-by-farbrausch-win32/*
:   Les notes de Farbrausch, fr-031.txt et file_id.diz.

# BOGUES
L'écran passe dans la résolution choisie, et si la démo est tuée,
l'écran peut rester dans ce mode : rétablissez-le avec **xrandr**(1).

# VOIR AUSSI
**wine**(1), https://www.pouet.net/prod.php?which=10542

# AUTEURS
fr-031: faded memories a été réalisée par Farbrausch : graphismes par
Visualice, code par Chaos, musique par Vic.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
