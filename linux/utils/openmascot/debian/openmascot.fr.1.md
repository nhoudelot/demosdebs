% openmascot(1) Version 1.1 | Commandes utilisateur
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,LoganTann
% 2026-11-23

# NOM

**openmascot** - mascotte à la Shimeji pour le bureau X11

# SYNOPSIS

**openmascot**

# DESCRIPTION

**OpenMascot** est une réécriture en C++ de l'idée de *Shimeji* : un petit
personnage vit sur le bureau, au-dessus des autres fenêtres. Il tombe
jusqu'au bas de la zone de travail (l'écran sans les panneaux), et peut
être attrapé et lancé avec la souris.

Le programme est inachevé : il n'existe qu'une seule mascotte et une seule
image, et les comportements de marche, d'escalade et de reproduction
décrits dans la documentation amont ne sont pas implémentés.

La mascotte est une fenêtre sans bordure de 128x128, découpée avec
l'extension X11 SHAPE et maintenue au-dessus des autres fenêtres grâce aux
indications EWMH du gestionnaire de fenêtres. Elle demande une session X11
(ou XWayland).

# OPTIONS

**openmascot** n'a aucune option en ligne de commande. Les arguments sont
ignorés.

# COMMANDES

**Bouton gauche de la souris**
:   Attrape la mascotte et la déplace. Au relâchement du bouton, la
    mascotte est lancée dans la direction du mouvement, puis retombe.

**Échap**
:   Quitte le programme, quand la fenêtre de la mascotte a le focus du
    clavier.

# FICHIERS

*/usr/share/openmascot/img/shime1.png*
:   Image de la mascotte.

# BOGUES

Il n'y a pas de menu, et la fenêtre de la mascotte a rarement le focus du
clavier : arrêtez le programme avec le gestionnaire de fenêtres ou avec
**pkill openmascot** quand Échap est sans effet.

Le dépôt amont (<https://github.com/LoganTann/OpenMascot>) a été supprimé :
les bogues ne peuvent plus y être signalés.

# AUTEURS

OpenMascot a été écrit par Logan Tann.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.

# COPYRIGHT

Copyright (c) 2019, 2020 Logan Tann. OpenMascot est distribué sous la
licence MIT, voir */usr/share/doc/openmascot/copyright*.
