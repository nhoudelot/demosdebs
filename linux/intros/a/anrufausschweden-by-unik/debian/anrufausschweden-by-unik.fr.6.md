% anrufausschweden-by-unik(6) anruf aus schweden | Manuel de l'utilisateur
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,unik
% 2026-11-25

# NOM
anrufausschweden-by-unik - lance anruf aus schweden, une intro 64k de unik

# SYNOPSIS
**anrufausschweden-by-unik** [**\-\-help**]

# DESCRIPTION
anruf aus schweden est une intro 64k sortie par unik en septembre 2004. Elle
a terminé 1re de la compétition pc 64k à l'Evoke 2004.

Crédits : warp (code), tomic (graphismes 3D), dhg (musique).

L'intro tourne dans une fenêtre. Elle joue sa musique sur le périphérique
OSS */dev/dsp* : sur un système qui utilise PulseAudio ou PipeWire,
installez **osspd** pour l'entendre.

Le nfo d'origine demande au moins un Pentium III 800, une carte son et une
carte graphique compatible pixel shaders 2.0 (Radeon 9500 ou GeForce
FX 5200), et conseille d'activer l'antialiasing dans le pilote graphique.

# OPTIONS
**\-\-help**
:   Affiche une aide courte et quitte.

# FICHIERS
*/usr/lib/i386-linux-gnu/anrufausschweden-by-unik/ikea*
:   L'exécutable précompilé de l'intro.

*/dev/dsp*
:   Le périphérique son OSS utilisé pour la musique.

# BOGUES
Sans */dev/dsp*, l'intro tourne sans le son. Avec osspd, le son peut
hacher sur certains systèmes.

# VOIR AUSSI
**osspd**(8), https://www.pouet.net/prod.php?which=13621

# AUTEURS
anruf aus schweden a été réalisée par unik : warp (code), tomic
(graphismes 3D) et dhg (musique).

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
