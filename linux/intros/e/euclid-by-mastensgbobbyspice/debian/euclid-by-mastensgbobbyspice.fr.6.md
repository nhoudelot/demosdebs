% euclid-by-mastensgbobbyspice(6) Version 1.0+1 | Manuel d'euclid
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,mastensg+Bobby Spice
% 2026-11-25

# NOM

euclid-by-mastensgbobbyspice - démo de mastensg et Bobby Spice

# SYNOPSIS

**euclid-by-mastensgbobbyspice** *LARGEUR* *HAUTEUR*

# DESCRIPTION

**euclid** est une démo pour Linux de mastensg et Bobby Spice, présentée
à The Gathering 2013 en mars 2013, où elle s'est classée 5e de la
compétition combinée de démos. Des fractales (ensemble de Mandelbrot,
courbes de Koch) et des effets de feu sont calculés par le processeur et
affichés avec OpenGL.

La démo est rendue à la résolution donnée sur la ligne de commande, puis
mise à l'échelle de la fenêtre ou de l'écran en gardant les proportions.
Elle démarre dans une fenêtre redimensionnable. L'entrée du menu la lance
en 800x600.

Ce paquet compile la démo depuis ses sources, portées de GLUT et ALSA
vers SDL2 et SDL2_mixer. La synchronisation verticale est activée.

# OPTIONS

*LARGEUR* *HAUTEUR*
:   La résolution de rendu de la démo, en pixels. Les deux arguments sont
    obligatoires.

# TOUCHES

**F**
:   Bascule en plein écran ou en fenêtre.

**Échap**
:   Quitte.

# FICHIERS

*/usr/share/euclid-by-mastensgbobbyspice/euclid.ogg*
:   La musique de la démo.

# BOGUES

Aucun bogue connu.

# VOIR AUSSI

https://www.pouet.net/prod.php?which=61281

# AUTEURS

mastensg et Bobby Spice.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
