% newyear2-by-outbreak(6) Manuel utilisateur de Newyear2
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Outbreak
% 2026-12-09

# NOM
**newyear2-by-outbreak** - la commande qui lance Newyear2, une démo d'Outbreak

# SYNOPSIS
**newyear2-by-outbreak** [**\-\-help**]

# DESCRIPTION
Newyear2 (Happy New Year 2005) est une démo sortie par le groupe suédois
Outbreak en décembre 2004 : un feu d'artifice au-dessus d'une ville en
3D, la nuit.

La commande lance l'exécutable Linux d'origine (i386, OpenGL, SDL 1.2
via sdl12-compat, FMOD 3 pour la musique). La démo s'affiche en plein
écran, sans changer la résolution de l'écran, et s'arrête d'elle-même
au bout de deux minutes environ. Appuyez sur Échap pour quitter avant
la fin.

# OPTIONS
**\-\-help**
:   Affiche une courte aide et quitte.

# FICHIERS
*/usr/lib/i386-linux-gnu/newyear2-by-outbreak/newyear2-elf*
:   L'exécutable d'origine.

*/usr/share/newyear2-by-outbreak/*
:   Ville en 3D (*bigcity.o3d*), images, police, script (*script.xml*)
    et musique (*music.mp3*) de la démo.

# BOGUES
La démo écrit un journal de débogage dans son propre dossier. Comme ce
dossier est en lecture seule, *debug.log* est un lien vers */dev/null*.

# VOIR AUSSI
https://www.pouet.net/prod.php?which=15123

# AUTEURS
Newyear2 a été réalisée par Outbreak.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
