% 4getful-by-gwem-atari(6) 4getful | Jeux
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,gwEm
% 2026-12-06

# NOM
4getful-by-gwem-atari - lance l'intro 4k Atari STe 4getful de gwEm dans Hatari

# SYNOPSIS
**4getful-by-gwem-atari** [**\-\-window** | **\-\-fullscreen** | **\-\-version** | **\-\-help**]

# DESCRIPTION
**4getful** est une intro 4k pour Atari STe réalisée par gwEm. Elle a
gagné la compétition d'intros 4k combinée de l'Outline 2006.

**4getful-by-gwem-atari** lance la version STe de l'intro dans
l'émulateur Hatari, comme un Atari STe avec 2 Mo de mémoire et la ROM
EmuTOS. Le programme est dans le dossier AUTO d'un disque dur émulé :
EmuTOS le lance au démarrage.

Hatari démarre en plein écran, sans sa barre d'état. **F11** (ou **AltGr+F**) bascule entre plein écran et
fenêtre, **F12** ouvre les options de Hatari et **AltGr+Q** quitte,
sans confirmation.

# OPTIONS
Une seule option peut être donnée.

**\-\-window**
:   Lance l'intro dans une fenêtre.

**\-\-fullscreen**
:   Lance l'intro en plein écran (par défaut).

**\-\-version**
:   Affiche le nom du lanceur et les informations de copyright, puis quitte.

**\-\-help**
:   Affiche l'aide de la commande et quitte.

# FICHIERS
*/usr/share/4getful-by-gwem-atari/harddrive/auto/out_ste.prg*
:   Le programme Atari STe de l'intro.

*/usr/share/hatari/tos.img*
:   L'image ROM d'EmuTOS, du paquet hatari-emutos.

*~/.config/hatari/hatari.cfg*
:   La configuration de Hatari (son, affichage, clavier...). Les options
    données par le lanceur sont prioritaires.

# INFOS
https://www.pouet.net/prod.php?which=24961

# BOGUES
Aucun bogue connu.

# VOIR AUSSI
**hatari**(1)

# AUTEURS
L'intro a été réalisée par gwEm.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
