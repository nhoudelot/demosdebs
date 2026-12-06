% thedrunkdesertdemo-by-paradox(6) Version 1.0+4 | Manuel des jeux
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Paradox
% 2026-12-06

# NOM
thedrunkdesertdemo-by-paradox - lanceur de la démo Amiga The Drunk Desert Demo de Paradox

# SYNOPSIS
**thedrunkdesertdemo-by-paradox** [**\--fullscreen** | **\--window** | **\--help** | **\--version**]

# DESCRIPTION
**The Drunk Desert Demo** est une démo pour Amiga OCS/ECS sortie par
Paradox (Mutant Frog Productions) en mai 1990, codée par JP, avec des
graphismes, une musique (« Leave the Brain ») et des textes de Fab.

**thedrunkdesertdemo-by-paradox** lance la démo avec **fs-uae**(1). La
machine émulée est un Amiga 600 avec 4 Mio de mémoire fast, démarré avec
la ROM libre AROS du paquet **amiga-kickstartaros** : aucun Kickstart de
Commodore n'est nécessaire. Le disque de démarrage est l'image de disque
dur WHDLoad du paquet **amiga-whdloadharddisk**. La démo et son
installation WHDLoad, réalisée par Dr Cinicus en 2012, sont copiées de
*DH1.zip* vers */tmp/thedrunkdesertdemo-by-paradox/*, monté comme second
disque dur, puis supprimées à la fermeture de fs-uae. Quand on quitte la
démo, fs-uae est fermé.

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
**F10**
:   Quitte la démo (touche de sortie de WHDLoad).

**F12**
:   Ouvre le menu de fs-uae.

**Alt+Entrée**
:   Bascule entre le plein écran et la fenêtre.

**F12+G**
:   Libère la souris.

# FICHIERS
*/usr/share/thedrunkdesertdemo-by-paradox/thedrunkdesertdemo-by-paradox.fs-uae*
:   Configuration fs-uae de la démo.

*/usr/share/thedrunkdesertdemo-by-paradox/DH1.zip*
:   Disque dur contenant la démo et son installation WHDLoad.

*/tmp/thedrunkdesertdemo-by-paradox/*
:   Copie du disque dur, montée en DH1: pendant la démo.

*~/.local/share/whdload/*
:   Dossier facultatif monté en L: sur l'Amiga émulé.

*~/.local/share/games/fs-uae/WHDSaves/*
:   Dossier monté en WHDSaves: sur l'Amiga émulé.

*/usr/share/doc/thedrunkdesertdemo-by-paradox/ReadMe*
:   ReadMe de l'installation WHDLoad.

# BOGUES
Aucun bogue connu.

# VOIR AUSSI
**fs-uae**(1)

Page Pouët : <https://www.pouet.net/prod.php?which=4428>

# AUTEURS
The Drunk Desert Demo a été réalisée par Paradox. L'installation
WHDLoad a été réalisée par Dr Cinicus.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
