% plays2unlimited-by-scoopex(6) Version 1.1a | Manuel des jeux
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Scoopex
% 2026-12-07

# NOM
plays2unlimited-by-scoopex - lanceur du music disk Amiga Scoopex Plays 2 Unlimited

# SYNOPSIS
**plays2unlimited-by-scoopex** [**\--fullscreen** | **\--window** | **\--help** | **\--version**]

# DESCRIPTION
**Scoopex Plays 2 Unlimited** est un music disk sur deux disquettes pour
Amiga OCS/ECS sorti par Scoopex à The Gathering 1993, réalisé par Jaz
et Decker.

**plays2unlimited-by-scoopex** lance le music disk avec **fs-uae**(1). La
machine émulée est un Amiga 4000/040 avec 4 Mio de mémoire fast, démarré
avec la ROM libre AROS du paquet **amiga-kickstartaros** : aucun
Kickstart de Commodore n'est nécessaire. Le disque de démarrage est
l'image de disque dur WHDLoad du paquet **amiga-whdloadharddisk**. Le
music disk est lancé par WHDLoad, avec l'installation de Mick (version
1.0) et StingRay (version 1.1A) : ses fichiers sont extraits de
*DH1.zip* dans */tmp/plays2unlimited-by-scoopex/*, monté en DH1:, puis
supprimés à la fermeture de fs-uae. Quand on quitte le music disk,
fs-uae est fermé.

Par défaut, le music disk tourne en plein écran.

# OPTIONS
**\--fullscreen**
:   Lance le music disk en plein écran. C'est le mode par défaut.

**\--window**
:   Lance le music disk dans une fenêtre de 720x576.

**\--help**
:   Affiche une courte aide et quitte.

**\--version**
:   Affiche la version et les auteurs, puis quitte.

Une seule option peut être donnée.

# TOUCHES
**F10**
:   Quitte le music disk (touche de sortie de WHDLoad), puis fs-uae.

**F12**
:   Ouvre le menu de fs-uae.

**Alt+Entrée**
:   Bascule entre le plein écran et la fenêtre.

**F12+G**
:   Libère la souris.

# FICHIERS
*/usr/share/plays2unlimited-by-scoopex/plays2unlimited-by-scoopex.fs-uae*
:   Configuration fs-uae du music disk.

*/usr/share/plays2unlimited-by-scoopex/DH1.zip*
:   Installation WHDLoad du music disk.

*/tmp/plays2unlimited-by-scoopex/*
:   Copie temporaire de DH1.zip, montée en DH1: pendant le music disk.

*~/.local/share/games/fs-uae/WHDSaves/*
:   Dossier monté en WHDSaves: sur l'Amiga émulé.

# BOGUES
Aucun bogue connu.

# VOIR AUSSI
**fs-uae**(1)

Page Pouët : <https://www.pouet.net/prod.php?which=21401>

# AUTEURS
Scoopex Plays 2 Unlimited a été réalisé par Scoopex.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
