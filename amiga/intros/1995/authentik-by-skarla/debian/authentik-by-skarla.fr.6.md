% authentik-by-skarla(6) Version 1.0+5 | Manuel des jeux
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Skarla
% 2026-12-06

# NOM
authentik-by-skarla - lanceur de la démo Amiga Authentik de Skarla

# SYNOPSIS
**authentik-by-skarla** [**\--fullscreen** | **\--window** | **\--help** | **\--version**]

# DESCRIPTION
**Authentik** est une démo pour Amiga AGA sortie par Skarla à The Party
1995, où elle a été disqualifiée de la compétition de démos Amiga. Code
de Jamie et MajorX, graphismes de Norm, musique de Marvin et objets de
Horus.

**authentik-by-skarla** lance la démo avec **fs-uae**(1). La machine
émulée est un Amiga 4000/040 avec 8 Mio de mémoire fast, démarré avec la
ROM libre AROS du paquet **amiga-kickstartaros** : aucun Kickstart de
Commodore n'est nécessaire. Le disque de démarrage est l'image de disque
dur WHDLoad du paquet **amiga-whdloadharddisk**. La démo et son
installeur WHDLoad, écrit par Psygore en 2002, sont lus sur un second
disque dur, en lecture seule (*DH1.zip*). Quand la démo se termine,
fs-uae est fermé.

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
:   Quitte la démo (touche de sortie de WHDLoad) et ferme fs-uae.

**F12**
:   Ouvre le menu de fs-uae.

**Alt+Entrée**
:   Bascule entre le plein écran et la fenêtre.

**F12+G**
:   Libère la souris.

# FICHIERS
*/usr/share/authentik-by-skarla/authentik-by-skarla.fs-uae*
:   Configuration fs-uae de la démo.

*/usr/share/authentik-by-skarla/DH1.zip*
:   Disque dur contenant la démo et son installeur WHDLoad, monté en DH1:.

*~/.local/share/games/fs-uae/WHDSaves/*
:   Dossier monté en WHDSaves: sur l'Amiga émulé.

# BOGUES
Aucun bogue connu.

# VOIR AUSSI
**fs-uae**(1)

Page Pouët : <https://www.pouet.net/prod.php?which=3716>

# AUTEURS
Authentik a été réalisée par Skarla. L'installeur WHDLoad a été écrit
par Psygore.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
