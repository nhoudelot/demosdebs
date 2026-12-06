% 4kker-by-checkpoint-atari(6) 4KKER | Jeux
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Checkpoint
% 2026-12-06

# NOM
4kker-by-checkpoint-atari - lance l'intro 4k Atari ST 4KKER de Checkpoint dans Hatari

# SYNOPSIS
**4kker-by-checkpoint-atari** [**\-\-window** | **\-\-fullscreen** | **\-\-version** | **\-\-help**]

# DESCRIPTION
**4KKER** est une intro 4k pour Atari ST réalisée par Checkpoint pendant
l'Outline 2006, à partir du source d'une intro de crack. Elle a fini 2e
de la compétition d'intros 4k combinée.

**4kker-by-checkpoint-atari** lance l'intro dans l'émulateur Hatari,
comme un Atari STe avec 2 Mo de mémoire et la ROM EmuTOS. Le programme
est dans le dossier AUTO d'un disque dur émulé : EmuTOS le lance au
démarrage.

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
*/usr/share/4kker-by-checkpoint-atari/harddrive/auto/4KKER.PRG*
:   Le programme Atari ST de l'intro.

*/usr/share/hatari/tos.img*
:   L'image ROM d'EmuTOS, du paquet hatari-emutos.

*~/.config/hatari/hatari.cfg*
:   La configuration de Hatari (son, affichage, clavier...). Les options
    données par le lanceur sont prioritaires.

*/usr/share/doc/4kker-by-checkpoint-atari/4KKER.NFO*
:   Le texte publié avec l'intro.

# INFOS
https://www.pouet.net/prod.php?which=25104

# BOGUES
Aucun bogue connu.

# VOIR AUSSI
**hatari**(1)

# AUTEURS
L'intro a été réalisée par Checkpoint.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
