% particlesimthingy-by-mehu(6) Version 1.0+git20200222 | Manuel utilisateur de Particle sim thingy
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Mehu
% 2026-12-02

# NOM
**particlesimthingy-by-mehu** - Particle sim thingy, démo de Mehu

# SYNOPSIS
**particlesimthingy-by-mehu** [**-f**] [**-w** *largeur*] [**-h** *hauteur*] [**-b** *bpm*] [**-r** *lignes*] [**-a** *majeure*] [**-i** *mineure*] [**-e** | **-c** | **-m**] [*titre*]

# DESCRIPTION
**Particle sim thingy** est une démo de Mehu, sortie en février 2020. Elle a
été classée 6e du concours One Scene de l'Assembly Winter 2020. Des
milliers de particules portées par un champ de vent sont simulées, puis
rendues en OpenGL ES 2.0 avec des post-traitements (bloom, flou, bruit,
distorsion CRT). La scène est écrite en Rust, et lancée par le chargeur
mehustin (SDL2, stb_vorbis et GNU Rocket).

Sans option, la démo tourne en plein écran, à la résolution du bureau. La
simulation des particules est calculée avant le début de la démo, ce qui
prend quelques secondes. La démo s'arrête à la fin de la musique.

# OPTIONS
**-f**
:   Tourne dans une fenêtre au lieu du plein écran (1280x720 par défaut).

**-w** *largeur*, **-h** *hauteur*
:   Taille de la fenêtre, avec **-f**.

**-b** *bpm*, **-r** *lignes*
:   Tempo de la musique (par défaut : 70 battements par minute) et nombre
    de lignes par battement des pistes de synchronisation (par défaut : 16).
    D'autres valeurs cassent la synchronisation de la démo.

**-a** *majeure*, **-i** *mineure*
:   Version du contexte OpenGL (par défaut : 2.0).

**-e**, **-c**, **-m**
:   Profil du contexte OpenGL : OpenGL ES (par défaut), core ou
    compatibility.

*titre*
:   Titre de la fenêtre.

# COMMANDES
**Échap**, **q** ou fermeture de la fenêtre
:   quitter.

# FICHIERS
*/usr/share/particlesimthingy-by-mehu/*
:   Musique, shaders et pistes de synchronisation GNU Rocket de la démo.

# BOGUES
Aucun bogue connu.

# VOIR AUSSI
Page Pouët : <https://www.pouet.net/prod.php?which=90148>

Code source : <https://github.com/gustafla/particle-sim-thingy> et
<https://github.com/gustafla/mehustin>

# AUTEURS
Code de Mehu (Lauri Gustafsson).

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
