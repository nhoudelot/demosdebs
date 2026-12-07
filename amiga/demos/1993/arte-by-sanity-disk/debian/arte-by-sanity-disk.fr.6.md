% arte-by-sanity-disk(6) Version 1.5 | Manuel des jeux
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Sanity
% 2026-12-07

# NOM
arte-by-sanity-disk - lanceur de la démo Amiga Arte de Sanity

# SYNOPSIS
**arte-by-sanity-disk** [**\--fullscreen** | **\--window** | **\--help** | **\--version**]

# DESCRIPTION
**Arte** est une démo pour Amiga OCS/ECS sortie par Sanity à The Party
1993, où elle s'est classée 3e de la compétition de démos Amiga. Code de
Chaos et Mr. Pet, musique de Moby.

**arte-by-sanity-disk** lance la démo avec **fs-uae**(1). La machine
émulée est un Amiga 1200 avec 4 Mio de mémoire fast, démarré avec la ROM
libre AROS du paquet **amiga-kickstartaros** : aucun Kickstart de
Commodore n'est nécessaire. Le disque de démarrage est l'image de disque
dur WHDLoad du paquet **amiga-whdloadharddisk**. La démo est lancée par
WHDLoad depuis l'image de sa disquette d'origine, avec l'installation de
Mr.Larmer et Wepl (version 1.5) : ses fichiers sont extraits de
*DH1.zip* dans */tmp/arte-by-sanity-disk/*, monté en DH1:, puis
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
*/usr/share/arte-by-sanity-disk/arte-by-sanity-disk.fs-uae*
:   Configuration fs-uae de la démo.

*/usr/share/arte-by-sanity-disk/DH1.zip*
:   Installation WHDLoad de la démo, avec l'image de sa disquette
    d'origine.

*/tmp/arte-by-sanity-disk/*
:   Copie temporaire de DH1.zip, montée en DH1: pendant la démo.

*~/.local/share/games/fs-uae/WHDSaves/*
:   Dossier monté en WHDSaves: sur l'Amiga émulé.

# BOGUES
Aucun bogue connu.

# VOIR AUSSI
**fs-uae**(1)

Page Pouët : <https://www.pouet.net/prod.php?which=1477>

# AUTEURS
Arte a été réalisée par Sanity.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
