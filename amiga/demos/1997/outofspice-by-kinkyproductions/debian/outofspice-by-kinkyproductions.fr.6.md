% outofspice-by-kinkyproductions(6) Version 1.0+4 | Manuel des jeux
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Kinky Productions
% 2026-12-07

# NOM
outofspice-by-kinkyproductions - lanceur de la démo Amiga Out of Spice de Kinky Productions

# SYNOPSIS
**outofspice-by-kinkyproductions** [**\--fullscreen** | **\--window** | **\--help** | **\--version**]

# DESCRIPTION
**Out of Spice** est une démo pour Amiga AGA consacrée aux Spice Girls,
réalisée par le groupe néerlandais Kinky Productions (Kinky!) et classée
2e de la compétition de démos Amiga de l'Abduction 1997. Code d'Infant,
musique de Substance (intro et fin) et d'iSo (partie principale), design
de Kinky!.

**outofspice-by-kinkyproductions** lance la démo avec **fs-uae**(1). La
machine émulée est un Amiga 1200/020 avec 4 Mio de mémoire fast, démarré
avec la ROM libre AROS du paquet **amiga-kickstartaros** : aucun
Kickstart de Commodore n'est nécessaire. Le disque de démarrage est
l'image de disque dur WHDLoad du paquet **amiga-whdloadharddisk**, et la
démo est lue sur un second disque dur, en lecture seule (*DH1.zip*).
Quand la démo se termine, fs-uae est fermé.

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
*/usr/share/outofspice-by-kinkyproductions/outofspice-by-kinkyproductions.fs-uae*
:   Configuration fs-uae de la démo.

*/usr/share/outofspice-by-kinkyproductions/DH1.zip*
:   Disque dur contenant la démo, monté en DH1:.

*~/.local/share/games/fs-uae/WHDSaves/*
:   Dossier monté en WHDSaves: sur l'Amiga émulé.

*/usr/share/doc/outofspice-by-kinkyproductions/OutOfSpice.README*
:   Fichier d'information d'origine de la démo.

# BOGUES
Aucun bogue connu.

# VOIR AUSSI
**fs-uae**(1)

Page Pouët : <https://www.pouet.net/prod.php?which=14053>

# AUTEURS
Out of Spice a été réalisée par Kinky Productions.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
