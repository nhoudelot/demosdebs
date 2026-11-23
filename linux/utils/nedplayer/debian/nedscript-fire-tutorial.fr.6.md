% nedscript-fire-tutorial(6) Version 3.14.98 | Jeux et démos
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,bartoshe
% 2026-11-23

# NOM

nedscript-fire-tutorial - tutoriel d'effet de feu pour NED Player

# SYNOPSIS

**nedscript-fire-tutorial** [**--help**]

# DESCRIPTION

**nedscript-fire-tutorial** lance le tutoriel d'effet de feu livré avec
NED Player, le moteur d'exécution du framework Dead Deer de bartoshe. Le
tutoriel montre les techniques d'animation de particules et de palette du
langage de script NED.

La commande se place dans */usr/share/nedscript-fire-tutorial*, puis lance
**nedplayer**(1), qui y lit *data/player.conf*. Le tutoriel s'affiche en
plein écran.

# OPTIONS

**--help**
: Affiche un court message d'aide et quitte.

# FICHIERS

*/usr/share/nedscript-fire-tutorial/data/script_fire_tutorial.ned*
: Script NED du tutoriel ; un bon point de départ pour en écrire un autre.

*/usr/share/nedscript-fire-tutorial/data/player.conf*
: Configuration lue par **nedplayer**(1).

# VOIR AUSSI

**nedplayer**(1)

# AUTEURS

Le tutoriel est écrit par Laurent Cancé Francis (bartoshe).

Empaqueté pour Debian/Ubuntu par Nicolas HOUDELOT <nicolas@demosdebs.org>.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
