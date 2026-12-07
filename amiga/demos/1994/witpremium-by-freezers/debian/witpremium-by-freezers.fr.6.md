% witpremium-by-freezers(6) Version 1.0+3 | Manuel des jeux
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Freezers
% 2026-12-07

# NOM
witpremium-by-freezers - lanceur de la démo Amiga Wit Premium de Freezers

# SYNOPSIS
**witpremium-by-freezers** [**\--fullscreen** | **\--window** | **\--help** | **\--version**]

# DESCRIPTION
**Wit Premium** est une démo pour Amiga AGA sortie par Freezers en
novembre 1994 à Gelloween 1994, où elle s'est classée 2e de la
compétition de démos Amiga. Code et design de Sputnik1969, musique de
Bethoven.

**witpremium-by-freezers** lance la démo avec **fs-uae**(1). La machine
émulée est un Amiga 1200 avec un 68020 et 4 Mio de mémoire fast, démarré
avec la ROM libre AROS du paquet **amiga-kickstartaros** : aucun
Kickstart de Commodore n'est nécessaire. Le disque de démarrage est
l'image de disque dur WHDLoad du paquet **amiga-whdloadharddisk**, et la
démo est lue sur un second disque dur, en lecture seule (*DH1.zip*).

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
**L**
:   Pendant l'affichage des immeubles bleus au début de la démo, lance
    une partie cachée.

**F12**
:   Ouvre le menu de fs-uae, qui permet aussi de le quitter.

**Alt+Entrée**
:   Bascule entre le plein écran et la fenêtre.

**F12+G**
:   Libère la souris.

# FICHIERS
*/usr/share/witpremium-by-freezers/witpremium-by-freezers.fs-uae*
:   Configuration fs-uae de la démo.

*/usr/share/witpremium-by-freezers/DH1.zip*
:   Disque dur contenant la démo, monté en DH1:.

*~/.local/share/games/fs-uae/WHDSaves/*
:   Dossier monté en WHDSaves: sur l'Amiga émulé.

# BOGUES
La démo prend le contrôle de toute la machine. Si fs-uae reste ouvert à
la fin, utilisez le menu de fs-uae (**F12**) ou fermez la fenêtre.

# VOIR AUSSI
**fs-uae**(1)

Page Pouët : <https://www.pouet.net/prod.php?which=4725>

# AUTEURS
Wit Premium a été réalisée par Freezers.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
