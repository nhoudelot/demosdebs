% flowerpower-by-anarchy-amiga-whd(6) Version 1.1 | Manuel des jeux
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Anarchy
% 2026-12-06

# NOM
flowerpower-by-anarchy-amiga-whd - lanceur de la démo Amiga Flower Power d'Anarchy

# SYNOPSIS
**flowerpower-by-anarchy-amiga-whd** [**\--fullscreen** | **\--window** | **\--help** | **\--version**]

# DESCRIPTION
**Flower Power** est un trackmo pour Amiga OCS/ECS sorti par Anarchy en
octobre 1992, qui a gagné la compétition de démos Amiga de la Digital
Symposium 1992. Code de MCM et Tron, graphismes et design d'E Toball,
musique de Jester, musique de la dernière partie de Format (4mat).

**flowerpower-by-anarchy-amiga-whd** lance la démo avec **fs-uae**(1).
La machine émulée est un Amiga 1200 avec 4 Mio de mémoire fast, démarré
avec la ROM libre AROS du paquet **amiga-kickstartaros** : aucun
Kickstart de Commodore n'est nécessaire. Le disque de démarrage est
l'image de disque dur WHDLoad du paquet **amiga-whdloadharddisk**. La
démo est lancée par WHDLoad, avec l'installation de Mick (version 1.0)
et StingRay (version 1.1) : ses fichiers sont extraits de *DH1.zip* dans
*/tmp/flowerpower-by-anarchy-amiga-whd/*, monté en DH1:, puis supprimés
à la fermeture de fs-uae. Quand on quitte la démo, fs-uae est fermé.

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
*/usr/share/flowerpower-by-anarchy-amiga-whd/flowerpower-by-anarchy-amiga-whd.fs-uae*
:   Configuration fs-uae de la démo.

*/usr/share/flowerpower-by-anarchy-amiga-whd/DH1.zip*
:   Installation WHDLoad de la démo.

*/tmp/flowerpower-by-anarchy-amiga-whd/*
:   Copie temporaire de DH1.zip, montée en DH1: pendant la démo.

*~/.local/share/games/fs-uae/WHDSaves/*
:   Dossier monté en WHDSaves: sur l'Amiga émulé.

# BOGUES
WHDLoad s'arrête parfois au début de la démo sur une exception « Line
1111 Emulator » : quittez et relancez la démo.

# VOIR AUSSI
**fs-uae**(1)

Page Pouët : <https://www.pouet.net/prod.php?which=3037>

# AUTEURS
Flower Power a été réalisée par Anarchy. L'installation WHDLoad a été
faite par Mick et StingRay.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
