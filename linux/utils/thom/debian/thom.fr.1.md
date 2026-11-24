% thom(1) Version 1.6 | Commandes utilisateur
% Nicolas HOUDELOT <nicolas@demosdebs.org>; Claude Opus 5.5; Eric Botcazou; Sylvain Huet
% 2026-11-24

# NOM

thom - émulateur du micro-ordinateur Thomson TO7-70

# SYNOPSIS

**thom** [**-m** *fichier.m7*] [**-nodisk**] [**-fast**] [**-nosound**]
[**-geometry** *LxH+X+Y*] [**-noshm**] [**-display** *affichage*]
[**-xrm** *ressource*] [**\-\-enable-direct-write**]

**thom** **-help**

# DESCRIPTION

**thom** émule le Thomson TO7-70, un micro-ordinateur français 8 bits fondé
sur le processeur Motorola MC6809E. Il reproduit le matériel du TO7-70 :
processeur MC6809E, carte mémoire, carte vidéo et les périphériques
suivants : crayon optique, manettes de jeu, lecteur de cassettes, lecteur
de cartouches Mémo7 et contrôleur de disquettes CD 90-640.

L'émulateur fonctionne dans une fenêtre X11 et utilise GTK+ 1.2 pour son
panneau de contrôle. Le son est restitué via PulseAudio. L'interface et les
messages sont en français.

Les fichiers ROM du TO7-70 ne sont pas fournis pour des raisons de
copyright et doivent être obtenus séparément (voir **FICHIERS**). Sans la
ROM du contrôleur de disquettes (*cd90-640.rom*), l'émulateur démarre sans
gestion des disquettes.

## Panneau de contrôle

L'appui sur **Échap** suspend l'émulation et ouvre le panneau de contrôle.
Ce panneau permet de :

- réinitialiser le TO7-70 (équivalent à l'appui sur le bouton Reset) ;
- redémarrer à froid (équivalent à éteindre puis rallumer) ;
- régler la vitesse d'émulation : exacte (MC6809E à 1 MHz) ou maximale
  (vitesse libre, son désactivé) ;
- gérer le lecteur de cartouches (format Mémo7, *.m7*) ;
- gérer le lecteur de cassettes (format *.k7*), son compteur et sa
  protection en écriture ;
- gérer jusqu'à quatre lecteurs de disquettes (format *.sap*, disquettes
  Thomson 5"25) et leur protection en écriture ;
- quitter l'émulateur.

## Clavier

Le clavier du TO7-70 est émulé sur un clavier AZERTY. Correspondances des
touches :

- **STOP** → Tabulation
- **CNT** → Ctrl gauche
- **RAZ** → Fin
- **ACC** → Alt
- **HOME** → Début
- **INS** → Inser
- **EFF** → Suppr
- Touches fléchées → touches fléchées
- **#** est associé à **ù** (Maj+2)

## Manettes

Le pavé numérique émule la manette 0 (8 directions) ; le bouton de tir est
associé à Ctrl droit.
Le bloc gauche du clavier (A–E, Q–D, W–C) émule la manette 1 tout en
continuant d'envoyer les lettres correspondantes au TO7-70 ; le bouton de
tir est associé à Ctrl gauche.

## Crayon optique

La souris émule le crayon optique du TO7-70. Le bouton gauche représente la
pointe du crayon. Le bouton droit affiche ou masque le curseur de la souris.

## Son

Le générateur sonore interne 1 bit et le générateur externe 6 bits
(interface Musique et Jeux) sont tous deux émulés. Le son est restitué via
PulseAudio.

## Modes graphiques

L'émulateur prend en charge les profondeurs de couleur X11 8, 16, 24 et
32 bits. La taille de fenêtre par défaut est 640x400 ; **-geometry 320x200**
sélectionne une fenêtre plus petite, plus rapide à dessiner.

# OPTIONS

**-help**
:   Afficher une aide courte et quitter.

**-m** *fichier.m7*
:   Insérer l'image de cartouche Mémo7 *fichier.m7* au démarrage. Sans
    cette option, la cartouche par défaut est chargée (voir **FICHIERS**).

**-nodisk**
:   Désactiver le contrôleur de disquettes.

**-fast**
:   Démarrer l'émulateur à vitesse maximale (le son est désactivé dans ce
    mode).

**-nosound**
:   Désactiver l'émulation sonore.

**-geometry** *LxH+X+Y*
:   Définir la taille et la position de la fenêtre, au format X11 standard.
    Seules deux tailles sont acceptées : **640x400** (par défaut) et
    **320x200**. La taille peut être omise pour ne fixer que la position
    (par exemple **+0+0**).

**-noshm**
:   Désactiver l'extension X11 MIT-SHM (mémoire partagée).

**-display** *affichage*
:   Se connecter au serveur X *affichage* (par exemple **:1**) au lieu de
    celui de la variable d'environnement **DISPLAY**. La forme GTK+
    **\-\-display** *affichage* est aussi acceptée.

**-xrm** *ressource*
:   Définir une ressource X pour ce lancement, comme si elle était lue dans
    la base de ressources (voir **RESSOURCES X**). Cette option peut être
    répétée.

**\-\-enable-direct-write**
:   Autoriser l'écriture sur de vraies disquettes Thomson en mode d'accès
    direct (*/dev/fd0* et */dev/fd1*, lecteurs 5"25 uniquement). Par
    défaut, l'accès direct se fait en lecture seule.

# RESSOURCES X

Les options peuvent aussi être définies comme ressources X, dans la base
chargée par **xrdb**(1) ou, si aucune base n'est chargée, dans
*~/.Xdefaults*. La ligne de commande est prioritaire.

**thom.memo7:** *fichier.m7*
:   Équivalent de **-m**.

**thom.disk:** **on** | **off**
:   Activer ou désactiver le contrôleur de disquettes.

**thom.speed:** **true** | **fast**
:   Vitesse d'émulation exacte (**true**) ou maximale (**fast**).

**thom.sound:** **on** | **off**
:   Activer ou désactiver l'émulation sonore.

**thom.geometry:** *LxH+X+Y*
:   Équivalent de **-geometry**.

**thom.shm:** **on** | **off**
:   Activer ou désactiver l'extension MIT-SHM.

# FICHIERS

*to770.rom*, *cd90-640.rom*
:   ROM moniteur du TO7-70 et ROM du contrôleur de disquettes CD 90-640.
    Elles sont cherchées, dans cet ordre, dans *$XDG_DATA_HOME/thom/* (par
    défaut *~/.local/share/thom/*), puis dans le sous-dossier *thom/* de
    chaque dossier de **XDG_DATA_DIRS** (par défaut
    */usr/local/share/thom/* et */usr/share/thom/*).

*./memo7/basic128.m7*, *./memo7/basic.m7*
:   Cartouches par défaut (BASIC 128, ou BASIC 1.0 sans contrôleur de
    disquettes), chargées quand **-m** n'est pas donnée. Elles sont
    cherchées dans le sous-dossier *memo7/* du dossier courant, puis dans le
    sous-dossier *memo7/* des dossiers de ROM ci-dessus (par exemple
    *~/.local/share/thom/memo7/*).

*~/.Xdefaults*
:   Ressources X lues quand aucune base de ressources n'est chargée dans le
    serveur X.

# ENVIRONNEMENT

**DISPLAY**
:   Serveur X par défaut.

**HOME**
:   Emplacement de *~/.Xdefaults* et valeur par défaut de
    **XDG_DATA_HOME**.

**XDG_DATA_HOME**, **XDG_DATA_DIRS**
:   Dossiers où sont cherchés les fichiers ROM et les cartouches par défaut
    (voir **FICHIERS**).

# EXEMPLES

Lancer l'émulateur avec les paramètres par défaut :

    thom

Lancer l'émulateur avec une cartouche Mémo7 :

    thom -m ~/thomson/memo7/basic128.m7

Lancer à vitesse maximale :

    thom -fast

Lancer dans une fenêtre 320x200 placée en haut à gauche de l'écran :

    thom -geometry 320x200+0+0

Installer les fichiers ROM pour l'utilisateur courant seulement :

    mkdir -p ~/.local/share/thom
    cp to770.rom cd90-640.rom ~/.local/share/thom/

# BOGUES

L'interface et les messages ne sont disponibles qu'en français.

Signalez les bogues du paquet Debian à son mainteneur, et ceux de
l'émulateur sur <https://sourceforge.net/p/thom/bugs/>.

# VOIR AUSSI

**xrdb**(1), **X**(7)

# AUTEURS

Écrit par Sylvain Huet en 1996 (FunzyTO7-70). Étendu et porté sous MS-DOS,
Windows et Linux par Eric Botcazou (1999-2003). Mis à jour pour les
systèmes Linux modernes en 2016.

Cette page de manuel a été écrite à l'origine par Nicolas HOUDELOT
<nicolas@demosdebs.org> pour le paquet Debian, puis mise à jour par
Claude Opus 5.5 <noreply@anthropic.com> et relue par Nicolas HOUDELOT.

# COPYRIGHT

Copyright © 1996 Sylvain Huet, 1999-2003 Eric Botcazou.

This program is free software; you can redistribute it and/or modify it
under the terms of the GNU General Public License as published by the Free
Software Foundation; either version 2 of the License, or (at your option)
any later version.
