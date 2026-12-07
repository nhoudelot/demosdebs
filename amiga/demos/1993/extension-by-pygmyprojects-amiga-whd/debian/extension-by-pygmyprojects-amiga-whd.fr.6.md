% extension-by-pygmyprojects-amiga-whd(6) Version 1.0+1 | Manuel des jeux
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Pygmy Projects
% 2026-12-07

# NOM
extension-by-pygmyprojects-amiga-whd - lanceur de la démo Amiga Extension de Pygmy Projects

# SYNOPSIS
**extension-by-pygmyprojects-amiga-whd** [**\--fullscreen** | **\--window** | **\--help** | **\--version**]

# DESCRIPTION
**Extension** est une démo pour Amiga OCS/ECS sortie par Pygmy Projects
en août 1993, qui a gagné la compétition de démos Amiga de l'Assembly
1993.

**extension-by-pygmyprojects-amiga-whd** lance la démo avec
**fs-uae**(1). La machine émulée est un Amiga 1200 avec 4 Mio de mémoire
fast, démarré avec la ROM libre AROS du paquet **amiga-kickstartaros** :
aucun Kickstart de Commodore n'est nécessaire. Le disque de démarrage
est l'image de disque dur WHDLoad du paquet **amiga-whdloadharddisk**.
La démo est lancée par WHDLoad, avec l'installation de Kyzer, Wepl et
StingRay (version 1.4) : ses fichiers sont extraits de *DH1.zip* dans
*/tmp/extension-by-pygmyprojects-amiga-whd/*, monté en DH1:, puis
supprimés à la fermeture de fs-uae. Quand on quitte la démo, fs-uae est
fermé.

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
*/usr/share/extension-by-pygmyprojects-amiga-whd/extension-by-pygmyprojects-amiga-whd.fs-uae*
:   Configuration fs-uae de la démo.

*/usr/share/extension-by-pygmyprojects-amiga-whd/DH1.zip*
:   Installation WHDLoad de la démo.

*/tmp/extension-by-pygmyprojects-amiga-whd/*
:   Copie temporaire de DH1.zip, montée en DH1: pendant la démo.

*~/.local/share/games/fs-uae/WHDSaves/*
:   Dossier monté en WHDSaves: sur l'Amiga émulé.

# BOGUES
Aucun bogue connu.

# VOIR AUSSI
**fs-uae**(1)

Page Pouët : <https://www.pouet.net/prod.php?which=3038>

# AUTEURS
Extension a été réalisée par Pygmy Projects.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
