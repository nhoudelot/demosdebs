% babelfish-by-thesiriuscyberneticscorporation-atari(6) Babelfish | Jeux
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,The Sirius Cybernetics Corporation
% 2026-12-06

# NOM
babelfish-by-thesiriuscyberneticscorporation-atari - lance l'intro 4k Atari ST Babelfish de TSCC dans Hatari

# SYNOPSIS
**babelfish-by-thesiriuscyberneticscorporation-atari** [**\-\-window** | **\-\-fullscreen** | **\-\-version** | **\-\-help**]

# DESCRIPTION
**Babelfish** est une intro 4k pour Atari ST réalisée par The Sirius
Cybernetics Corporation (TSCC) pour l'Inter Jam 1998, où elle a fini 3e
de la compétition d'intros 4k Atari.

Code : Llama. Remix de la musique : Dynacore, 42 Bastian.

**babelfish-by-thesiriuscyberneticscorporation-atari** lance l'intro
dans l'émulateur Hatari, comme un Atari STe avec 2 Mo de mémoire et la
ROM EmuTOS. Le programme est dans le dossier AUTO d'un disque dur
émulé : EmuTOS le lance au démarrage.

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
*/usr/share/babelfish-by-thesiriuscyberneticscorporation-atari/harddrive/auto/FISH.PRG*
:   Le programme Atari ST de l'intro.

*/usr/share/hatari/tos.img*
:   L'image ROM d'EmuTOS, du paquet hatari-emutos.

*~/.config/hatari/hatari.cfg*
:   La configuration de Hatari (son, affichage, clavier...). Les options
    données par le lanceur sont prioritaires.

*/usr/share/doc/babelfish-by-thesiriuscyberneticscorporation-atari/BABEL.TXT*
:   Le texte publié avec l'intro (page de code 437).

# INFOS
https://www.pouet.net/prod.php?which=979

# BOGUES
Aucun bogue connu.

# VOIR AUSSI
**hatari**(1)

# AUTEURS
L'intro a été réalisée par The Sirius Cybernetics Corporation.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
