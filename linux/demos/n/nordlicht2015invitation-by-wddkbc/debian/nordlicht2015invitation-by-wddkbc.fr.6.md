% nordlicht2015invitation-by-wddkbc(6) Version 1.0+git20150405 | Manuel de Nordlicht 2015 invitation
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,WDDKBC
% 2026-12-02

# NOM
nordlicht2015invitation-by-wddkbc - lance la démo Imvitation, invitation à la Nordlicht 2015

# SYNOPSIS
**nordlicht2015invitation-by-wddkbc**

# DESCRIPTION
**Imvitation** est l'invitation à la demoparty Nordlicht 2015, publiée par
Wursthupe, Digital Demolition Krew et Brain Control (WDDKBC) en avril 2015.
Elle a terminé 13e de la compétition PC demo de la Revision 2015.

La démo s'ouvre dans une fenêtre redimensionnable de 1280x720. Le format 16:9
est conservé quand la fenêtre est redimensionnée ou en plein écran : des bandes
noires occupent l'espace restant. La démo se termine seule à la fin de la
musique.

Cette version Debian utilise SDL2, SDL2_mixer et libepoxy à la place de GLFW,
GLEW et BASS : elle fonctionne nativement sous X11 et sous Wayland.

# OPTIONS
Le programme n'a aucune option en ligne de commande.

# TOUCHES
**Échap**, **q**
:   Quitte la démo. Fermer la fenêtre la quitte aussi.

**f**
:   Bascule entre le plein écran (à la résolution du bureau) et la fenêtre.

**Espace**
:   Met en pause ou relance la démo.

**Gauche**, **Droite**
:   Recule ou avance d'une seconde.

**Haut**, **Bas**
:   Recule ou avance de dix secondes.

**1** ... **9**, **0**
:   Va au début de la scène 1 à 9, ou 10.

# FICHIERS
*/usr/share/nordlicht2015invitation-by-wddkbc/data/*
:   Musique, textures, modèles et shaders de la démo.

# CRÉDITS
dojoe (code), T$ (code, graphismes), OhLi (graphismes, modélisation),
dstar (logo), Widdy (modélisation), Skyrunner (musique).

# VOIR AUSSI
https://www.pouet.net/prod.php?which=65385

https://github.com/dop3j0e/imvitation

# BOGUES
Aucun bogue connu.

# AUTEURS
Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
