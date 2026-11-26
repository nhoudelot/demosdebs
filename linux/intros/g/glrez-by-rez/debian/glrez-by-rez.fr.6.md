% glrez-by-rez(6) Manuel utilisateur de glRez
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Rez
% 2026-11-26

# NOM
**glrez-by-rez** - la commande qui lance glRez, une intro 20k de Rez

# SYNOPSIS
**glrez-by-rez** [*OPTION*]

# DESCRIPTION
glRez est une petite intro OpenGL de 20 Ko écrite par Rez, sortie en
mars 2005 à la Breakpoint, où elle a fini 7e de la compétition PC 64k.

Code, graphismes et musique (*kenzalol.xm*) par Rez.

Cette version est compilée depuis les sources Windows d'origine, portées
vers SDL2, avec libxmp pour la musique. L'intro tourne en boucle jusqu'à
sa fermeture.

Le ratio 4:3 de l'original est conservé en plein écran et quand la
fenêtre est redimensionnée, avec des bandes noires autour de l'image.

# TOUCHES
**Échap**, **q**
:   Quitte. Fermer la fenêtre quitte aussi.

**f**
:   Bascule entre le plein écran et la fenêtre.

# OPTIONS
**-f**, **\-\-fullscreen**
:   Lance l'intro en plein écran, à la résolution du bureau. C'est le
    mode par défaut.

**-w**, **\-\-window**
:   Lance l'intro dans une fenêtre de 800x600, redimensionnable.

**-h**, **\-\-help**
:   Affiche une courte aide et quitte.

# FICHIERS
*/usr/share/glrez-by-rez/*
:   Textures (*.bmp*) et musique (*kenzalol.xm*) de l'intro.

# BOGUES
Aucun bogue connu.

# VOIR AUSSI
https://www.pouet.net/prod.php?which=16327

https://github.com/chiptune/glrez

# AUTEURS
glRez a été écrite par Rez.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
