% cuboidholiday-by-mikkosoftproductionsquadtrip(6) Version 1.0 | Manuel utilisateur de Cuboid Holiday
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Mikkosoft Productions & Quadtrip
% 2026-11-30

# NOM
**cuboidholiday-by-mikkosoftproductionsquadtrip** - Cuboid Holiday, démo de Mikkosoft Productions & Quadtrip

# SYNOPSIS
**cuboidholiday-by-mikkosoftproductionsquadtrip** [*options*]

# DESCRIPTION
**Cuboid Holiday** est une démo de Mikkosoft Productions & Quadtrip, sortie en
juin 2019. Elle a été classée 4e du concours de démos de Graffathon 2019.

Sans option, elle démarre dans une fenêtre et passe en plein écran après un
court délai. Appuyez sur Entrée pendant ce délai pour rester dans la fenêtre.
Appuyez sur Échap pour quitter.

# OPTIONS
**-f**, **\--fullscreen**[=*TAILLE*]
:   Démarre en plein écran. Incompatible avec **\--windowed**.

**-w**, **\--windowed**[=*TAILLE*]
:   Démarre dans une fenêtre, sans délai.

**\--no-music**
:   Désactive la musique.

**\--fps**=*NOMBRE*
:   Tourne à *NOMBRE* images par seconde.

**\--no-vsync**
:   Désactive la synchronisation verticale.

**\--help**
:   Affiche l'aide du lanceur et quitte.

# BOGUES
L'exécutable est celui fourni par l'amont, pour amd64. Il utilise Xlib et GLX :
XWayland est donc nécessaire sur un bureau Wayland.

# VOIR AUSSI
Page Pouët : <https://www.pouet.net/prod.php?which=81478>

# AUTEURS
Code de tdb et visy, musique de pumpuli, modèles en voxels de visy et lilo.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
