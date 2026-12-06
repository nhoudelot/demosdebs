% pixeledpleasure-by-them-disk(6) Version 1.0+5 | Manuel des jeux
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Them
% 2026-12-06

# NOM
pixeledpleasure-by-them-disk - lanceur de la démo Amiga Pixeled Pleasures de Them

# SYNOPSIS
**pixeledpleasure-by-them-disk** [**\--fullscreen** | **\--window** | **\--help** | **\--version**]

# DESCRIPTION
**Pixeled Pleasures** est un trackmo pour Amiga OCS/ECS sorti par Them en
mai 1991.

**pixeledpleasure-by-them-disk** lance la démo avec **fs-uae**(1). La
machine émulée est un Amiga 500 (512 Kio de mémoire chip et 512 Kio de
mémoire slow), démarré avec la ROM libre AROS du paquet
**amiga-kickstartaros** : aucun Kickstart de Commodore n'est nécessaire.
La démo démarre depuis l'image de sa disquette d'origine, dans le lecteur
DF0:. Elle ne ferme pas fs-uae à la fin : quittez fs-uae par son menu
(**F12**) ou en fermant sa fenêtre.

Par défaut, la démo tourne en plein écran.

# OPTIONS
**\--fullscreen**
:   Lance la démo en plein écran. C'est le mode par défaut.

**\--window**
:   Lance la démo dans une fenêtre de 720x576.

**\--help**
:   Affiche une courte aide et quitte.

**\--version**
:   Affiche la version et les auteurs, puis quitte.

Une seule option peut être donnée.

# TOUCHES
**F12**
:   Ouvre le menu de fs-uae.

**Alt+Entrée**
:   Bascule entre le plein écran et la fenêtre.

**F12+G**
:   Libère la souris.

# FICHIERS
*/usr/share/pixeledpleasure-by-them-disk/pixeledpleasure-by-them-disk.fs-uae*
:   Configuration fs-uae de la démo.

*/usr/share/pixeledpleasure-by-them-disk/pixeledpleasure-by-them-disk.adz*
:   Image de la disquette de la démo (ADF compressé avec gzip).

# BOGUES
La démo reste sur un écran noir sur un Amiga 500+ émulé avec la ROM AROS :
c'est pourquoi un Amiga 500 est émulé.

# VOIR AUSSI
**fs-uae**(1)

Page Pouët : <https://www.pouet.net/prod.php?which=83365>

# AUTEURS
Pixeled Pleasures a été réalisée par Them.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
