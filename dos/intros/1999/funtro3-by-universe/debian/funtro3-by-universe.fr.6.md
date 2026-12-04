% funtro3-by-universe(6) Funtro-3 | Jeux
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,UniVerse
% 2026-12-04

# NOM
funtro3-by-universe - lance l'intro MS-DOS Funtro-3 de UniVerse dans DOSBox-X

# SYNOPSIS
**funtro3-by-universe** [**\-\-window** | **\-\-fullscreen** | **\-\-debug** | **\-\-version** | **\-\-help**]

# DESCRIPTION
**Funtro-3** est une intro 64k pour MS-DOS réalisée par le groupe
UniVerse, sortie en mars 1999. Elle a fini 3e de la compétition
d'intros 64k PC de la ByteFall 1999. Comme le dit son texte, elle
montre de la musique, un effet 3D et une image. Musique : Manwe.

**funtro3-by-universe** lance l'intro dans DOSBox-X, avec une Gravis
UltraSound émulée sur le port 240h, l'IRQ 5 et le DMA 3, et la vitesse
du processeur au maximum. L'intro affiche d'abord un menu de choix de
la carte son, puis demande ses réglages : le lanceur répond **1**
(Gravis UltraSound), **n** (pas de réglages par défaut), **4** (240h),
**5** (IRQ 5) et **3** (DMA 3) avec la commande **AUTOTYPE** de
DOSBox-X. DOSBox-X se ferme à la fin de l'intro.

DOSBox-X démarre en plein écran, sans sa barre de menu. **F12+F**
bascule entre plein écran et fenêtre, et **Ctrl+F9** quitte.

# OPTIONS
Une seule option peut être donnée.

**\-\-window**
:   Lance l'intro dans une fenêtre.

**\-\-fullscreen**
:   Lance l'intro en plein écran (par défaut).

**\-\-debug**
:   Lance DOSBox-X sur le lecteur de l'intro, sans la lancer. Tapez
    **FUNTRO3!** pour la lancer, puis **1**, **n**, **4**, **5** et
    **3** aux questions sur la carte son.

**\-\-version**
:   Affiche le nom du lanceur et les informations de copyright, puis quitte.

**\-\-help**
:   Affiche l'aide de la commande et quitte.

# FICHIERS
*/usr/share/funtro3-by-universe/FUNTRO3!.EXE*
:   L'exécutable MS-DOS de l'intro.

*/usr/share/funtro3-by-universe/funtro3-by-universe.conf*
:   La configuration de DOSBox-X utilisée par le lanceur.

*$XDG_RUNTIME_DIR/funtro3-by-universe/*
:   Le dossier de travail de l'utilisateur, monté comme lecteur X:, avec
    des liens vers les fichiers de l'intro, supprimé à la fermeture de
    DOSBox-X.

*$XDG_RUNTIME_DIR/funtro3-by-universe/MUSIC2.S3M*
:   La musique écrite par l'intro à son démarrage.

*/usr/share/doc/funtro3-by-universe/FILE_ID.DIZ*
:   La description publiée avec l'intro.

# INFOS
https://www.pouet.net/prod.php?which=6618

# BOGUES
Aucun bogue connu.

# VOIR AUSSI
**dosbox-x**(1)

# AUTEURS
L'intro a été réalisée par UniVerse.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
