% ephemera-by-approximate(6) Version 1.0 | Manuel d'ephemera
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Approximate
% 2026-11-25

# NOM

ephemera-by-approximate - intro 64k d'Approximate

# SYNOPSIS

**ephemera-by-approximate** [**\--help**]

# DESCRIPTION

**ephemera** est une intro 64k pour Linux d'Approximate, présentée à la
Sundown 2009 en septembre 2009, où elle s'est classée 1re de la
compétition combinée 64k/4k.

Au lancement, une petite fenêtre permet de choisir la résolution et le
mode d'affichage avant le début de l'intro. L'intro utilise SDL 1.2,
fournie par sdl12-compat, et OpenGL. Le lanceur active la
synchronisation verticale.

Ce paquet contient l'exécutable i386 précompilé de l'intro. Comme
l'explique le README.txt amont, la version de la party a été compilée
avec g++, réduite avec sstrip d'ELFkickers et compressée avec UPX à
environ 76,5 ko. Le paquet installe l'exécutable décompressé (environ
210 ko), dont les outils du système peuvent lire les dépendances.

# OPTIONS

**\--help**
:   Affiche l'aide de la commande et quitte.

# FICHIERS

*/usr/lib/i386-linux-gnu/ephemera-by-approximate/ephemerafinal32bit*
:   L'exécutable de l'intro.

*/usr/share/doc/ephemera-by-approximate/README.txt*
:   Les notes amont de l'intro.

# BOGUES

Aucun bogue connu.

# VOIR AUSSI

https://www.pouet.net/prod.php?which=53833

# AUTEURS

Cryptic (Approximate) : code, design.

velo (Approximate) : graphismes.

MeteoriK (Approximate) : musique, synthétiseur.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
