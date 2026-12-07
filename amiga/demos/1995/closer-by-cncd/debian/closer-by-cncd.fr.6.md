% closer-by-cncd(6) Version 1.0+4 | Manuel des jeux
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Carillon & Cyberiad
% 2026-12-07

# NOM
closer-by-cncd - lanceur de la démo Amiga Closer de Carillon & Cyberiad

# SYNOPSIS
**closer-by-cncd** [**\--fullscreen** | **\--window** | **\--help** | **\--version**]

# DESCRIPTION
**Closer** est une démo pour Amiga AGA sortie par Carillon & Cyberiad
(CNCD) le 28 décembre 1995, gagnante de la compétition de démos Amiga de
The Party 1995, codée par Juliet et Case, avec des graphismes de Destop
et Kube, et une musique de Groo.

**closer-by-cncd** lance la démo avec **fs-uae**(1). La machine émulée
est un Amiga 4000 avec un 68040 et 8 Mio de mémoire fast, démarré avec
la ROM libre AROS du paquet **amiga-kickstartaros** : aucun Kickstart de
Commodore n'est nécessaire. Le disque de démarrage est l'image de disque
dur WHDLoad du paquet **amiga-whdloadharddisk**, et la démo est lue sur
un second disque dur, en lecture seule (*DH1.zip*). Quand la démo se
termine, fs-uae est fermé.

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
*/usr/share/closer-by-cncd/closer-by-cncd.fs-uae*
:   Configuration fs-uae de la démo.

*/usr/share/closer-by-cncd/DH1.zip*
:   Disque dur contenant la démo, monté en DH1:.

*~/.local/share/games/fs-uae/WHDSaves/*
:   Dossier monté en WHDSaves: sur l'Amiga émulé.

# BOGUES
Aucun bogue connu.

# VOIR AUSSI
**fs-uae**(1)

Page Pouët : <https://www.pouet.net/prod.php?which=1136>

# AUTEURS
Closer a été réalisée par Carillon & Cyberiad.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
