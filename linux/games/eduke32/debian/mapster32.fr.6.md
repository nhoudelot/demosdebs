% mapster32(6) Version 20250704 | Manuel utilisateur d'EDuke32
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,EDuke32 team
% 2026-11-28

# NOM
**mapster32** - éditeur de cartes pour Duke Nukem 3D et EDuke32

# SYNOPSIS
**mapster32** [*fichier.map*] [*options*]

# DESCRIPTION
**Mapster32** est l'éditeur de cartes Build d'EDuke32. Il modifie les cartes
de *Duke Nukem 3D* en modes 2D et 3D, avec les textures et les sons des
données du jeu (*DUKE3D.GRP*), qui ne sont pas fournies.

# OPTIONS
**-g** *fichier.grp*, **-grp** *fichier.grp*
:   Charge un fichier grp supplémentaire.

**-h** *fichier.def*
:   Charge un autre fichier de définitions.

**-x** *game.con*
:   Charge un script CON personnalisé, pour les définitions des sons.

**-mh** *fichier.def*, **-mx** *fichier.con*
:   Ajoute un module de définitions, ou un module CON.

**-cachesize** *N*
:   Taille du cache en Ko.

**-check**, **-nocheck**
:   Active ou désactive (par défaut) la vérification des pointeurs de la
    carte à l'enregistrement.

**-clipmap** *fichier.map*
:   Charge une carte de collision supplémentaire pour clipshape.

**-namesfile** *fichier.h*
:   Charge un NAMES.H personnalisé pour les noms des tuiles.

**-setup**
:   Affiche la fenêtre de configuration.

**-usecwd**
:   Lit les données et la configuration dans le dossier courant.

# FICHIERS
*~/.config/eduke32/*
:   la configuration (*mapster32.cfg*), les données et les cartes de
    l'utilisateur, partagées avec **eduke32**(6).

*/usr/share/games/eduke32/*
:   les données du jeu pour tout le système.

# BOGUES
Aucun bogue connu.

# VOIR AUSSI
**eduke32**(6)

Documentation de Mapster32 : <https://wiki.eduke32.com/wiki/Mapster32>

# AUTEURS
Mapster32 est développé par l'équipe EDuke32, à partir de l'éditeur Build de
Ken Silverman.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
