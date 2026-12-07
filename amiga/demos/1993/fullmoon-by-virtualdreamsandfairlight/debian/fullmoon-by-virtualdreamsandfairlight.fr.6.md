% fullmoon-by-virtualdreamsandfairlight(6) Version 1.0+5 | Manuel des jeux
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Virtual Dreams and Fairlight
% 2026-12-07

# NOM
fullmoon-by-virtualdreamsandfairlight - lanceur de la démo Amiga Fullmoon de Virtual Dreams et Fairlight

# SYNOPSIS
**fullmoon-by-virtualdreamsandfairlight** [**\--fullscreen** | **\--window** | **\--help** | **\--version**]

# DESCRIPTION
**Fullmoon** est une démo pour Amiga AGA sortie par Virtual Dreams et
Fairlight à The Party 1993, où elle s'est classée 2e de la compétition
de démos Amiga. Code de Skull, graphismes de Sulevi, musique d'AEB et
Jogeir.

**fullmoon-by-virtualdreamsandfairlight** lance la démo avec
**fs-uae**(1). La machine émulée est un Amiga 4000/040 avec 64 Mio de
mémoire Zorro III, démarré avec la ROM libre AROS du paquet
**amiga-kickstartaros** : aucun Kickstart de Commodore n'est nécessaire.
Le disque de démarrage est l'image de disque dur WHDLoad du paquet
**amiga-whdloadharddisk**. La démo est lancée par WHDLoad, avec
l'installation de Mr.Larmer (version 1.0), depuis un second disque dur,
en lecture seule (*DH1.zip*). Quand on quitte la démo, fs-uae est fermé.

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
:   Quitte la démo (touche de sortie de WHDLoad), puis fs-uae.

**F12**
:   Ouvre le menu de fs-uae.

**Alt+Entrée**
:   Bascule entre le plein écran et la fenêtre.

**F12+G**
:   Libère la souris.

# FICHIERS
*/usr/share/fullmoon-by-virtualdreamsandfairlight/fullmoon-by-virtualdreamsandfairlight.fs-uae*
:   Configuration fs-uae de la démo.

*/usr/share/fullmoon-by-virtualdreamsandfairlight/DH1.zip*
:   Installation WHDLoad de la démo, montée en DH1:.

*~/.local/share/games/fs-uae/WHDSaves/*
:   Dossier monté en WHDSaves: sur l'Amiga émulé.

# BOGUES
Aucun bogue connu.

# VOIR AUSSI
**fs-uae**(1)

Page Pouët : <https://www.pouet.net/prod.php?which=410>

# AUTEURS
Fullmoon a été réalisée par Virtual Dreams et Fairlight.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
