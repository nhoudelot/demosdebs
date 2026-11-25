% abouttime-by-approximate(6) About Time | Manuel de l'utilisateur
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Approximate
% 2026-11-25

# NOM
abouttime-by-approximate - lance About Time, une intro 64k d'Approximate

# SYNOPSIS
**abouttime-by-approximate** [**\-\-help**]

# DESCRIPTION
About Time est une intro 64k pour Linux sortie par Approximate en
septembre 2008. Elle a terminé 2e de la compétition combined demo à la
Sundown 2008.

Crédits : Cryptic (code, graphismes), velo (graphismes supplémentaires),
MeteoriK (synthétiseur).

# OPTIONS
**\-\-help**
:   Affiche une aide courte et quitte.

# FICHIERS
*/usr/lib/i386-linux-gnu/abouttime-by-approximate/approximate_about_time.elf*
:   L'exécutable précompilé de l'intro, décompressé à partir de sa
    version de party compressée avec UPX.

*/usr/lib/i386-linux-gnu/abouttime-by-approximate/libinitshim.so*
:   Une petite bibliothèque préchargée par le lanceur. Elle fournit la
    fonction _init dont l'exécutable a besoin et que la glibc n'exporte
    plus.

# BOGUES
Aucun bogue connu.

# VOIR AUSSI
https://www.pouet.net/prod.php?which=51667

# AUTEURS
About Time a été réalisée par Approximate : Cryptic (code, graphismes),
velo (graphismes supplémentaires) et MeteoriK (synthétiseur).

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
