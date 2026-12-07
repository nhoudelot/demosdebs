% darkside-by-theblacklotus-amiga-whd(6) Version 1.0+4 | Manuel des jeux
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,The Black Lotus
% 2026-12-07

# NOM
darkside-by-theblacklotus-amiga-whd - lanceur de la démo Amiga Darkside de The Black Lotus

# SYNOPSIS
**darkside-by-theblacklotus-amiga-whd** [**\--fullscreen** | **\--window** | **\--help** | **\--version**]

# DESCRIPTION
**Darkside** est une démo pour Amiga AGA sortie par The Black Lotus en
juin 1996 à la Remedy, où elle a gagné la compétition de démos Amiga.
Code de Noy, Rubberduck et Offa, graphismes de Facet, Danny et Tudor,
musique de Lizard. Il s'agit de la version corrigée.

**darkside-by-theblacklotus-amiga-whd** lance la démo avec **fs-uae**(1).
La machine émulée est un Amiga 4000/040 avec 4 Mio de mémoire fast,
démarré avec la ROM libre AROS du paquet **amiga-kickstartaros** : aucun
Kickstart de Commodore n'est nécessaire. Le disque de démarrage est
l'image de disque dur WHDLoad du paquet **amiga-whdloadharddisk**. La
démo est lancée par l'installation WHDLoad de Psygore (version 1.0). Le
lanceur l'extrait dans */tmp/darkside-by-theblacklotus-amiga-whd/*, monté
en DH1:, et supprime ce dossier à la fermeture de fs-uae. Quand on quitte
la démo, fs-uae est fermé.

La démo est décompressée avant de démarrer : l'écran reste noir quelques
secondes.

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
:   Quitte la démo (touche QuitKey de WHDLoad), puis fs-uae.

**F12**
:   Ouvre le menu de fs-uae.

**Alt+Entrée**
:   Bascule entre le plein écran et la fenêtre.

**F12+G**
:   Libère la souris.

# FICHIERS
*/usr/share/darkside-by-theblacklotus-amiga-whd/darkside-by-theblacklotus-amiga-whd.fs-uae*
:   Configuration fs-uae de la démo.

*/usr/share/darkside-by-theblacklotus-amiga-whd/DH1.zip*
:   Disque dur contenant la démo et son installation WHDLoad, extrait au
    lancement.

*/tmp/darkside-by-theblacklotus-amiga-whd/*
:   Disque dur extrait, monté en DH1:.

*~/.local/share/games/fs-uae/WHDSaves/*
:   Dossier monté en WHDSaves: sur l'Amiga émulé.

# BOGUES
Aucun bogue connu.

# VOIR AUSSI
**fs-uae**(1)

Page Pouët : <https://www.pouet.net/prod.php?which=3588>

# AUTEURS
Darkside a été réalisée par The Black Lotus. L'installation WHDLoad a été
réalisée par Psygore.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
