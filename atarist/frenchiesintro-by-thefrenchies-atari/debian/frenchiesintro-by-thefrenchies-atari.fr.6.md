% frenchiesintro-by-thefrenchies-atari(6) Frenchies Intro | Jeux
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,The Frenchies
% 2026-12-06

# NOM
frenchiesintro-by-thefrenchies-atari - lance l'intro 96k Atari ST Frenchies Intro dans Hatari

# SYNOPSIS
**frenchiesintro-by-thefrenchies-atari** [**\-\-window** | **\-\-fullscreen** | **\-\-version** | **\-\-help**]

# DESCRIPTION
**Frenchies Intro** est une intro 96k pour Atari ST réalisée par The
Frenchies, une coopération française des groupes Alive, Checkpoint,
Dune, MJJ Prod, Paradize et Sector One, pour l'Outline 2004. Elle a fini
4e de la compétition Atari 96k.

**frenchiesintro-by-thefrenchies-atari** lance l'intro dans l'émulateur
Hatari, comme un Atari STe avec 2 Mo de mémoire et la ROM EmuTOS. Le
programme est dans le dossier AUTO d'un disque dur émulé : EmuTOS le
lance au démarrage.

L'intro demande d'abord d'appuyer sur ESPACE pour entrer (toute autre
touche la quitte). Au bout de 10 secondes, le lanceur appuie sur ESPACE
par le fifo de commandes de Hatari. Si une touche est pressée avant,
l'intro ne démarre pas : quittez et relancez le lanceur.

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
*/usr/share/frenchiesintro-by-thefrenchies-atari/harddrive/auto/96ko.prg*
:   Le programme Atari ST de l'intro.

*/usr/share/hatari/tos.img*
:   L'image ROM d'EmuTOS, du paquet hatari-emutos.

*~/.config/hatari/hatari.cfg*
:   La configuration de Hatari (son, affichage, clavier...). Les options
    données par le lanceur sont prioritaires.

*$XDG_RUNTIME_DIR/frenchiesintro-by-thefrenchies-atari-<pid>.fifo*
:   Le fifo de commandes de Hatari, créé et supprimé par Hatari (dans
    */tmp* si **XDG_RUNTIME_DIR** n'est pas défini).

# INFOS
https://www.pouet.net/prod.php?which=12054

# BOGUES
Aucun bogue connu.

# VOIR AUSSI
**hatari**(1)

# AUTEURS
L'intro a été réalisée par The Frenchies.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
