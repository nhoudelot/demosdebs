% falling-by-realitybytes-amiga-whd(6) Version 1.0+1 | Manuel des jeux
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Reality Bytes
% 2026-12-06

# NOM
falling-by-realitybytes-amiga-whd - lanceur de l'intro Amiga Falling de Reality Bytes

# SYNOPSIS
**falling-by-realitybytes-amiga-whd** [**\--fullscreen** | **\--window** | **\--help** | **\--version**]

# DESCRIPTION
**Falling** est une intro 64k pour Amiga AGA sortie par Reality Bytes à
l'Icing 1999, où elle a gagné la compétition combined 64k. Code de
Nemonic, graphismes de Stealth, musique de Phlow et logo Falling de
Sharque.

**falling-by-realitybytes-amiga-whd** lance l'intro avec **fs-uae**(1).
La machine émulée est un Amiga 4000/040 avec 4 Mio de mémoire fast
(l'intro demande un 68030 avec FPU, le chipset AGA et 4 Mo de mémoire),
démarré avec la ROM libre AROS du paquet **amiga-kickstartaros** : aucun
Kickstart de Commodore n'est nécessaire. Le disque de démarrage est
l'image de disque dur WHDLoad du paquet **amiga-whdloadharddisk**, et
l'intro est lue sur un second disque dur, en lecture seule (*DH1.zip*).
Quand l'intro se termine, fs-uae est fermé.

Par défaut, l'intro tourne en plein écran.

# OPTIONS
**\--fullscreen**
:   Lance l'intro en plein écran. C'est le mode par défaut.

**\--window**
:   Lance l'intro dans une fenêtre de 720x576.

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
*/usr/share/falling-by-realitybytes-amiga-whd/falling-by-realitybytes-amiga-whd.fs-uae*
:   Configuration fs-uae de l'intro.

*/usr/share/falling-by-realitybytes-amiga-whd/DH1.zip*
:   Disque dur contenant l'intro, monté en DH1:.

*~/.local/share/games/fs-uae/WHDSaves/*
:   Dossier monté en WHDSaves: sur l'Amiga émulé.

# BOGUES
Aucun bogue connu.

# VOIR AUSSI
**fs-uae**(1)

Page Pouët : <https://www.pouet.net/prod.php?which=3932>

# AUTEURS
Falling a été réalisée par Reality Bytes.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
