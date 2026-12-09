% fr025thepopulardemo-by-farbrausch-win32(6) Manuel de fr-025: the.popular.demo
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Farbrausch
% 2026-12-09

# NOM
fr025thepopulardemo-by-farbrausch-win32 - lanceur de la démo fr-025: the.popular.demo de Farbrausch

# SYNOPSIS
**fr025thepopulardemo-by-farbrausch-win32** [**\--help** | **\--version**]

# DESCRIPTION
**fr025thepopulardemo-by-farbrausch-win32** lance *fr-025:
the.popular.demo* (version finale), une démo Windows de Farbrausch,
classée 1re de la compétition « PC demo » de la Breakpoint 2003.

L'exécutable Windows est lancé avec **wine**(1), dans le préfixe Wine
*~/.wine*. La bibliothèque dxvk remplace le Direct3D 9 de Wine
(Direct3D 9 sur Vulkan).

Une fenêtre de configuration, « fr-025: the.popular.demo », s'ouvre
d'abord :

- *Screen Resolution* : le mode d'écran de la démo ; Farbrausch
  recommande 1024x768.
- *Multisampling / Anti-Aliasing* : désactivé par défaut.
- *Monitor Aspect Ratio* : 4:3, 16:10 ou 16:9, présélectionné d'après le
  bureau. Gardez le ratio de votre écran : l'image garde alors ses
  proportions, même quand un mode 4:3 est étiré sur toute la largeur d'un
  écran large.
- *Loop Demo*, *Benchmark*, *Low Image Quality*, *Wait for VBlank* et
  *Windowed*.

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
    Exemple : `APP_RES=1024x768 fr025thepopulardemo-by-farbrausch-win32`

**APP_DXVK_DEBUG**
:   Avec une valeur quelconque, affiche le HUD de dxvk (DXVK_HUD=full).

# FICHIERS
*/usr/share/win32/apps/fr025thepopulardemo-by-farbrausch-win32/*
:   L'exécutable de la démo, fr-025-final2.exe, et le lien d3d9.dll vers
    la DLL de dxvk.

*/etc/fr025thepopulardemo-by-farbrausch-win32.conf*
:   Nom, description et exécutable de la démo, lus par le lanceur.

*/usr/share/doc/fr025thepopulardemo-by-farbrausch-win32/fr-025-final2.txt*
:   Les notes de Farbrausch : crédits et réglages.

# BOGUES
L'écran passe dans la résolution choisie, et si la démo est tuée,
l'écran peut rester dans ce mode : rétablissez-le avec **xrandr**(1).

# VOIR AUSSI
**wine**(1), https://www.pouet.net/prod.php?which=9450

# AUTEURS
fr-025: the.popular.demo a été réalisée par Farbrausch : réalisation et
visuels par Fiver2, code par Chaos, musique par Wayfinder, squelette,
animation et chorégraphie des personnages par Sarah Hill, conception,
modélisation et pondération des personnages par giZmo, voix par Mike
May, os des personnages par Tiberius, graphismes supplémentaires par
Phaser.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
