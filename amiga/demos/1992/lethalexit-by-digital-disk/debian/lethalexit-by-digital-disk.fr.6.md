% lethalexit-by-digital-disk(6) Version 1.0+5 | Manuel des jeux
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Digital
% 2026-12-06

# NOM
lethalexit-by-digital-disk - lanceur de la démo Amiga Lethal Exit de Digital

# SYNOPSIS
**lethalexit-by-digital-disk** [**\--fullscreen** | **\--window** | **\--help** | **\--version**]

# DESCRIPTION
**Lethal Exit** est un trackmo pour Amiga OCS/ECS réalisé par la section
française de Digital pour The Party 1992 à Aars (Danemark), où il a pris
la 9e place de la compétition de démos Amiga. Code de Gengis, musique de
Reverse, graphismes d'Azi, Twinage et SPH.

**lethalexit-by-digital-disk** lance la démo avec **fs-uae**(1). La
machine émulée est un Amiga 500+, démarré avec la ROM libre AROS du
paquet **amiga-kickstartaros** : aucun Kickstart de Commodore n'est
nécessaire. La démo démarre depuis l'image de sa disquette d'origine,
dans le lecteur DF0:. Elle ne ferme pas fs-uae à la fin : quittez fs-uae
par son menu (**F12**) ou en fermant sa fenêtre.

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

D'après le texte défilant, la partie cachée s'affiche en appuyant sur les
deux boutons de la souris et sur le bouton de tir du joystick, en
poussant le joystick vers le haut.

# FICHIERS
*/usr/share/lethalexit-by-digital-disk/lethalexit-by-digital-disk.fs-uae*
:   Configuration fs-uae de la démo.

*/usr/share/lethalexit-by-digital-disk/lethalexit-by-digital-disk.adz*
:   Image de la disquette de la démo (ADF compressé avec gzip).

# BOGUES
Aucun bogue connu.

# VOIR AUSSI
**fs-uae**(1)

Page Pouët : <https://www.pouet.net/prod.php?which=3226>

# AUTEURS
Lethal Exit a été réalisée par Digital.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
