% rawgl(6) Version 0.2.1 | Manuel utilisateur de rawgl
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Gregory Montoir
% 2026-11-28

# NOM
**rawgl** - réimplémentation du moteur d'Another World

# SYNOPSIS
**rawgl** [*options*]

# DESCRIPTION
**rawgl** est une réimplémentation du moteur du jeu *Another World* (*Out of
This World*), d'Éric Chahi et Delphine Software. Il a besoin des fichiers de
données originaux de l'une de ces versions :

- Amiga et Atari ST (*Bank\**) ;
- démo Atari (*AW.TOS*) ;
- DOS (*Bank\**, *memlist.bin*) et démo DOS (*Demo\**, *memlist.bin*) ;
- édition du 15e anniversaire (*Data/Pak01.pak*, *Menu/*, *Music/*) ;
- édition du 20e anniversaire (*game/*) ;
- Windows 3.1 (*Bank*, *\*.mid*) ;
- 3DO (*GameData/* ou une image ISO).

Par défaut, les fichiers de données sont lus dans le dossier courant.

# OPTIONS
**\--datapath=***chemin*
:   Lit les fichiers de données dans *chemin* (par défaut : le dossier
    courant).

**\--language=***langue*
:   Langue des textes : **fr**, **us**, **de**, **es** ou **it**.

**\--part=***num*
:   Commence à la partie *num* du jeu (0 à 35, ou 16001 à 16009).

**\--render=***nom*
:   Moteur de rendu : **original**, **software** ou **gl**. Par défaut, les
    graphismes logiciels d'origine sont utilisés pour les versions des années
    1990 et 3DO, et OpenGL pour les éditions anniversaires.

**\--window=***L***x***H*
:   Taille de la fenêtre (par défaut **640x400**). La fenêtre est
    redimensionnable.

**\--fullscreen**
:   Plein écran, étiré sur tout l'écran.

**\--fullscreen-ar**
:   Plein écran en gardant le format 16:10.

**\--scaler=***nom***@***facteur*
:   Multiplie la résolution interne (320x200) par *facteur*. Aucun filtre
    d'agrandissement n'est compilé dans cette version : *nom* est ignoré, mais
    doit être présent.

**\--ega-palette**
:   Utilise la palette EGA avec la version DOS.

**\--demo3-joy**
:   Rejoue les commandes de *demo3.joy* (démo DOS).

**\--difficulty=***niveau*
:   Difficulté : **easy**, **normal** ou **hard**.

**\--audio=***audio*
:   Musique et sons : **original** ou **remastered** (édition du 20e
    anniversaire).

**\--mt32**
:   Utilise la correspondance des sons MT-32 avec la version DOS.

**\--help**
:   Affiche l'aide et quitte.

# TOUCHES
**Flèches**
:   déplacent Lester.

**Entrée**, **Espace**
:   courir, tirer.

**Maj**
:   sauter.

**C**
:   saisir un code pour commencer à un endroit précis.

**P**
:   met le jeu en pause.

**Échap**
:   retour (menu des éditions anniversaires).

**S**
:   enregistre une capture d'écran (rendus logiciels).

**Ctrl+F**
:   active ou désactive le mode rapide.

**Alt+X**
:   quitte le jeu.

# FICHIERS
*screenshot-N.tga*
:   captures d'écran, écrites dans le dossier courant.

*gamecontrollerdb.txt*
:   correspondances facultatives des manettes SDL, lues dans le dossier
    courant.

# BOGUES
Aucun bogue connu. Les fichiers de données du jeu ne sont pas fournis et
doivent être achetés.

# VOIR AUSSI
Page du projet : <https://github.com/cyxx/rawgl>

# AUTEURS
rawgl a été écrit par Gregory Montoir (cyx).

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
