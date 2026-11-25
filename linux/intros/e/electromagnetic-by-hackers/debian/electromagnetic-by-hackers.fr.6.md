% electromagnetic-by-hackers(6) Version 1.0 | Manuel d'Electro-Magnetic
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Hackers
% 2026-11-25

# NOM

electromagnetic-by-hackers - intro 16k de Hackers

# SYNOPSIS

**electromagnetic-by-hackers** [**\--help**]

# DESCRIPTION

**Electro-Magnetic** est une intro 16k pour Linux de Hackers, présentée
à la Simulaatio 2016 en mai 2016, où elle s'est classée 3e de la
compétition « pc intro ». Sa musique est générée par 4klang.

L'intro ouvre une fenêtre de 640x480. Elle utilise SDL 1.2, fournie par
sdl12-compat, et des shaders OpenGL. Le lanceur active la
synchronisation verticale.

Ce paquet contient l'exécutable i386 précompilé de l'intro. La version
de la party, compressée avec xz, se décompressait dans /tmp avant de se
lancer : elle n'est pas installée.

# OPTIONS

**\--help**
:   Affiche l'aide de la commande et quitte.

# FICHIERS

*/usr/lib/i386-linux-gnu/electromagnetic-by-hackers/player*
:   L'exécutable de l'intro.

# BOGUES

Aucun bogue connu.

# VOIR AUSSI

https://www.pouet.net/prod.php?which=67450

# AUTEURS

van damme (Hackers) : musique.

ash checksum (Hackers) : graphismes.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
