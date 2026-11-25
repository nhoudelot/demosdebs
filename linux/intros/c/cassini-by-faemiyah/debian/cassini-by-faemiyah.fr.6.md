% cassini-by-faemiyah(6) Version 1.0+git20190703 | Manuel des jeux
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Faemiyah
% 2026-11-25

# NOM

cassini-by-faemiyah - Cassini, intro 40k de Faemiyah (Assembly 2018)

# SYNOPSIS

**cassini-by-faemiyah** [**-w**] [**-r** *résolution*] [**-d**] [**-R**]

**cassini-by-faemiyah** **-h**

# DESCRIPTION

**Cassini** est une intro 40k de Faemiyah, en hommage à la mission
Cassini-Huygens vers Saturne. Elle a été présentée à l'Assembly 2018 et a
terminé 3e de la compétition d'intros 40k.

Il s'agit de la version normale (non optimisée en taille) de l'intro,
compilée depuis les sources. Elle demande OpenGL 4.3. L'intro démarre en
plein écran par défaut.

Touches pendant la lecture :

**F**
:   Bascule le plein écran.

**Échap**
:   Quitte.

# OPTIONS

**-w**, **\-\-window**
:   Démarre dans une fenêtre au lieu du plein écran. La fenêtre est
    redimensionnable : l'image garde ses proportions.

**-r**, **\-\-resolution** *résolution*
:   Résolution de rendu, sous la forme *LARGEUR***x***HAUTEUR* (par exemple
    **1920x1080**) ou *HAUTEUR***p** (par exemple **1080p**, largeur en
    16:9). La valeur par défaut est 720p.

**-d**, **\-\-developer**
:   Mode développeur : affiche le pointeur de la souris et active les
    commandes interactives utilisées pour créer l'intro (caméra, temps,
    rechargement des shaders).

**-R**, **\-\-record**
:   Ne joue pas l'intro : calcule chaque image et l'enregistre sous le nom
    *intro_NNNN.png* dans le dossier courant.

**-h**, **\-\-help**
:   Affiche la liste des options et quitte.

# FICHIERS

*/usr/share/cassini-by-faemiyah/*
:   Shaders GLSL et musique précalculée (*cassini.flac*).

*/usr/share/fonts/truetype/dejavu/DejaVuSerif-Italic.ttf*
:   Police utilisée pour les textes (paquet fonts-dejavu-extra).

# BOGUES

L'intro demande un pilote OpenGL 4.3.

# VOIR AUSSI

https://www.pouet.net/prod.php?which=77364

# AUTEURS

Juippi (synthé, musique, réalisation), Warma (simulation de fluide, SDF de
Cassini, réalisation complémentaire) et Trilkk (tout le reste), de Faemiyah.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.

# COPYRIGHT

Copyright (c) 2018, Faemiyah. Distribué sous la licence BSD à 3 clauses.
