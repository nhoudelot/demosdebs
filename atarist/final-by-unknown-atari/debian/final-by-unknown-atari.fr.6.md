% final-by-unknown-atari(6) final | Jeux
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Zork of S.O.T.E.
% 2026-12-06

# NOM
final-by-unknown-atari - lance l'écran Atari ST final de Zork de S.O.T.E. dans Hatari

# SYNOPSIS
**final-by-unknown-atari** [**\-\-window** | **\-\-fullscreen** | **\-\-version** | **\-\-help**]

# DESCRIPTION
**final** est un petit écran Atari ST avec un scroller déformé sur trois
plans de bits. Son texte dit que le code a été écrit par Zork de
S.O.T.E. pendant la convention Mega-Leif à Uppsala, en Suède, en 1992,
et que le texte a été tapé en janvier 1997 dans l'émulateur STonX. La
musique a été extraite par Jacky d'ACF.

**final-by-unknown-atari** lance l'écran dans l'émulateur Hatari, comme
un Atari STe avec 2 Mo de mémoire et la ROM EmuTOS. Le programme est
dans le dossier AUTO d'un disque dur émulé : EmuTOS le lance au
démarrage.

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
*/usr/share/final-by-unknown-atari/harddrive/auto/final.prg*
:   Le programme Atari ST de l'écran.

*/usr/share/hatari/tos.img*
:   L'image ROM d'EmuTOS, du paquet hatari-emutos.

*~/.config/hatari/hatari.cfg*
:   La configuration de Hatari (son, affichage, clavier...). Les options
    données par le lanceur sont prioritaires.

# BOGUES
Aucun bogue connu. Le nom du paquet dit « unknown » parce que l'auteur
n'était pas connu quand il a été créé.

# VOIR AUSSI
**hatari**(1)

# AUTEURS
L'écran a été réalisé par Zork de S.O.T.E.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
