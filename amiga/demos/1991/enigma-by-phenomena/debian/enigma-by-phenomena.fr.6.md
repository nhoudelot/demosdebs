% enigma-by-phenomena(6) Version 1.3+2 | Manuel des jeux
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Phenomena
% 2026-12-06

# NOM
enigma-by-phenomena - lanceur de la démo Amiga Enigma de Phenomena

# SYNOPSIS
**enigma-by-phenomena** [**\--fullscreen** | **\--window** | **\--help** | **\--version**]

# DESCRIPTION
**Enigma** est une démo pour Amiga OCS/ECS sortie par Phenomena en mars
1991, classée 1re de la compétition de démos Amiga de l'Anarchy Easter
Party 1991. Code d'Azatoth, graphismes d'Uno, musique de Firefox.

**enigma-by-phenomena** lance la démo avec **fs-uae**(1). La machine
émulée est un Amiga 4000/040 avec 4 Mio de mémoire fast, démarré avec la
ROM libre AROS du paquet **amiga-kickstartaros** : aucun Kickstart de
Commodore n'est nécessaire. Le disque de démarrage est l'image de disque
dur WHDLoad du paquet **amiga-whdloadharddisk**. WHDLoad charge la
disquette originale de la démo, extraite dans */tmp/enigma-by-phenomena/*
avant le lancement et supprimée ensuite. Quand la démo se termine, fs-uae
est fermé.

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
:   Quitte la démo (touche de sortie de WHDLoad) et fs-uae.

**F12**
:   Ouvre le menu de fs-uae.

**Alt+Entrée**
:   Bascule entre le plein écran et la fenêtre.

**F12+G**
:   Libère la souris.

# FICHIERS
*/usr/share/enigma-by-phenomena/enigma-by-phenomena.fs-uae*
:   Configuration fs-uae de la démo.

*/usr/share/enigma-by-phenomena/DH1.zip*
:   Installation WHDLoad de la démo, extraite dans
    */tmp/enigma-by-phenomena/* et montée en DH1:.

*~/.local/share/games/fs-uae/WHDSaves/*
:   Dossier monté en WHDSaves: sur l'Amiga émulé.

# BOGUES
Aucun bogue connu.

# VOIR AUSSI
**fs-uae**(1)

Page Pouët : <https://www.pouet.net/prod.php?which=394>

# AUTEURS
Enigma a été réalisée par Phenomena. L'installation WHDLoad a été faite
par BlackWine et mise à jour par StingRay.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
