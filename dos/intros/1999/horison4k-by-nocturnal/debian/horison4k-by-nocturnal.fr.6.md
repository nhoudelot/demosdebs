% horison4k-by-nocturnal(6) Horison 4k | Jeux
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Nocturnal
% 2026-12-04

# NOM
horison4k-by-nocturnal - lance l'intro MS-DOS Horison 4k de Nocturnal dans DOSBox-X

# SYNOPSIS
**horison4k-by-nocturnal** [**\-\-window** | **\-\-fullscreen** | **\-\-debug** | **\-\-version** | **\-\-help**]

# DESCRIPTION
**Horison 4k** est une intro 4k muette pour MS-DOS réalisée par Zien,
du groupe norvégien Nocturnal. Arrivée trop tard pour la compétition
d'intros 4k de The Gathering 1999, elle a fini 11e de la compétition de
démos PC (sans accélération 3D). Elle avance au-dessus d'un sol texturé,
dans un mode VESA 2.0 en 320x200 et 32 bits. Le code des textures vient
de « Spark of Hope » de Khamoon/Tube27.

**horison4k-by-nocturnal** lance l'intro dans DOSBox-X, avec le cœur
processeur normal à la vitesse maximale (le cœur dynamique ne la fait
pas tourner). DOSBox-X se ferme à la fin de l'intro.

DOSBox-X démarre en plein écran, sans sa barre de menu. **F12+F**
bascule entre plein écran et fenêtre, et **Ctrl+F9** quitte.

# OPTIONS
Une seule option peut être donnée.

**\-\-window**
:   Lance l'intro dans une fenêtre.

**\-\-fullscreen**
:   Lance l'intro en plein écran (par défaut).

**\-\-debug**
:   Lance DOSBox-X sur le lecteur de l'intro, sans la lancer. Tapez
    **HORISON** pour la lancer, ou **HORIFAKE** pour la version plus
    lente dans un faux mode en 640x480 et 256 couleurs.

**\-\-version**
:   Affiche le nom du lanceur et les informations de copyright, puis quitte.

**\-\-help**
:   Affiche l'aide de la commande et quitte.

# FICHIERS
*/usr/share/horison4k-by-nocturnal/HORISON.COM*
:   L'exécutable MS-DOS de l'intro.

*/usr/share/horison4k-by-nocturnal/HORIFAKE.COM*
:   La version de l'intro en faux mode, pour les cartes vidéo sans le
    mode 320x200 en 32 bits.

*/usr/share/horison4k-by-nocturnal/horison4k-by-nocturnal.conf*
:   La configuration de DOSBox-X utilisée par le lanceur.

*/usr/share/doc/horison4k-by-nocturnal/README.TXT*, */usr/share/doc/horison4k-by-nocturnal/CREW.TXT*
:   Les textes publiés avec l'intro.

*/usr/share/doc/horison4k-by-nocturnal/HORISRC.ZIP*
:   Le code source assembleur de l'intro, pour Borland TASM 4.0.

# INFOS
https://www.pouet.net/prod.php?which=17400

# BOGUES
Aucun bogue connu.

# VOIR AUSSI
**dosbox-x**(1)

# AUTEURS
L'intro a été réalisée par Zien/Nocturnal (Tom Robert Bryntesen).

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
