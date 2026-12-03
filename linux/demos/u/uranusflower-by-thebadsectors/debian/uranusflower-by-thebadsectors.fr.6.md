% uranusflower-by-thebadsectors(6) Version 1.6 | Manuel d'Uranus Flowers
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,The Bad Sectors
% 2026-12-03

# NOM

uranusflower-by-thebadsectors - Uranus Flowers, démo de The Bad Sectors

# SYNOPSIS

**uranusflower-by-thebadsectors** [**\--help**]

# DESCRIPTION

**Uranus Flowers** est une démo de The Bad Sectors, présentée à la Tokyo
Demo Fest 2014 en mars 2014, où elle s'est classée 4e de la compétition
démo. Elle a d'abord été écrite pour le Raspberry Pi 1.

Ce paquet contient la version finale 1.6 de la démo, sortie en juillet
2020. Au lancement, une fenêtre de configuration permet de choisir la
résolution, le profil de rendu (shaders GLSL ou texture combiners) et
l'antialiasing avant le début de la démo. Les deux profils donnent le
même rendu.

La démo utilise SDL2 et OpenGL. Le lanceur choisit le pilote vidéo X11 de
SDL2, car la démo appelle GLX directement : sous Wayland, elle passe par
XWayland.

Sur un Raspberry Pi 2, 3 ou 4 (armhf), la démo demande le pilote OpenGL
« Fake KMS » ou « Full KMS » et au moins 128 Mio de mémoire graphique
(256 Mio en full HD). L'auteur conseille de désactiver le compositeur et
de laisser l'antialiasing désactivé sur ce matériel.

# OPTIONS

**\--help**
:   Affiche l'aide de la commande et quitte.

# FICHIERS

*/usr/lib/uranusflower-by-thebadsectors/tbs-uranus*
:   L'exécutable de la démo, décompressé de sa version UPX amont.

*/usr/share/uranusflower-by-thebadsectors/tbs-uranus.dpk*
:   L'archive de données de la démo.

*/usr/share/uranusflower-by-thebadsectors/uranus_flowers.ogg*
:   La musique de la démo.

*/usr/share/doc/uranusflower-by-thebadsectors/file_id.diz*
:   Les notes amont de la démo.

# BOGUES

Aucun bogue connu.

# VOIR AUSSI

https://www.pouet.net/prod.php?which=62831

# AUTEURS

Blueghost (The Bad Sectors) : code, musique, graphismes.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
