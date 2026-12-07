% interference-by-sanity(6) Version 1.0+4 | Manuel des jeux
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Sanity
% 2026-12-07

# NOM
interference-by-sanity - lanceur de la démo Amiga Interference de Sanity

# SYNOPSIS
**interference-by-sanity** [**\--fullscreen** | **\--window** | **\--help** | **\--version**]

# DESCRIPTION
**Interference** est un trackmo en un seul fichier pour Amiga OCS/ECS
sorti par Sanity le 1er mai 1993. Code de Microforce et Cosmos,
graphismes de Cougar et Havok, musique de Virgill.

**interference-by-sanity** lance la démo avec **fs-uae**(1). La machine
émulée est un Amiga 4000/040 avec 64 Mio de mémoire Zorro III, démarré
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
*/usr/share/interference-by-sanity/interference-by-sanity.fs-uae*
:   Configuration fs-uae de la démo.

*/usr/share/interference-by-sanity/DH1.zip*
:   Disque dur contenant la démo, monté en DH1:.

*~/.local/share/games/fs-uae/WHDSaves/*
:   Dossier monté en WHDSaves: sur l'Amiga émulé.

# BOGUES
Aucun bogue connu.

# VOIR AUSSI
**fs-uae**(1)

Page Pouët : <https://www.pouet.net/prod.php?which=401>

# AUTEURS
La démo Interference a été réalisée par Sanity.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
