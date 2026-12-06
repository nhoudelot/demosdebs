% wierdditheringscreen-by-noand505-atari(6) Weird Dithering Screen | Jeux
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Escape
% 2026-12-06

# NOM
wierdditheringscreen-by-noand505-atari - lance l'écran de démo Atari ST Weird Dithering Screen d'Escape dans Hatari

# SYNOPSIS
**wierdditheringscreen-by-noand505-atari** [**\-\-window** | **\-\-fullscreen** | **\-\-version** | **\-\-help**]

# DESCRIPTION
**Weird Dithering Screen** est un écran de démo pour Atari ST, réalisé
comme contribution à la démo d'été de DHS de 2001. Il a fini 2e de la
compétition de démos Atari de la DHS Summer Compo 2001.

Code et graphismes : NO/Escape. Musique : 505/Checkpoint.

**wierdditheringscreen-by-noand505-atari** lance l'écran dans
l'émulateur Hatari, comme un Atari STe avec 2 Mo de mémoire et la ROM
EmuTOS. Le programme est dans le dossier AUTO d'un disque dur émulé :
EmuTOS le lance au démarrage.

Hatari démarre en plein écran, sans sa barre d'état. **F11** (ou **AltGr+F**) bascule entre plein écran et
fenêtre, **F12** ouvre les options de Hatari et **AltGr+Q** quitte,
sans confirmation.

# OPTIONS
Une seule option peut être donnée.

**\-\-window**
:   Lance l'écran dans une fenêtre.

**\-\-fullscreen**
:   Lance l'écran en plein écran (par défaut).

**\-\-version**
:   Affiche le nom du lanceur et les informations de copyright, puis quitte.

**\-\-help**
:   Affiche l'aide de la commande et quitte.

# FICHIERS
*/usr/share/wierdditheringscreen-by-noand505-atari/harddrive/auto/dither.prg*
:   Le programme Atari ST de l'écran.

*/usr/share/hatari/tos.img*
:   L'image ROM d'EmuTOS, du paquet hatari-emutos.

*~/.config/hatari/hatari.cfg*
:   La configuration de Hatari (son, affichage, clavier...). Les options
    données par le lanceur sont prioritaires.

*/usr/share/doc/wierdditheringscreen-by-noand505-atari/dither.txt*
:   Le texte publié avec l'écran.

# INFOS
https://www.pouet.net/prod.php?which=97817

# BOGUES
Aucun bogue connu. Le nom du paquet garde l'orthographe « wierd » de sa
première version.

# VOIR AUSSI
**hatari**(1)

# AUTEURS
L'écran a été réalisé par NO/Escape, avec une musique de 505/Checkpoint.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
