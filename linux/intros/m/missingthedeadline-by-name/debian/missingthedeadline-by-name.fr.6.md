% missingthedeadline-by-name(6) missing the deadline | Jeux et démos
% Nicolas HOUDELOT (nicolas@demosdebs.org),Claude Opus 5.5,name
% 2026-11-26

# NOM
missingthedeadline-by-name - lance missing the deadline, une intro de name

# SYNOPSIS
**missingthedeadline-by-name** [**\-\-help**]

# DESCRIPTION
missing the deadline est une intro sortie par name en août 2018.
Elle a fini 19e de la compétition « fast demo » (un seul effet) à
l'Assembly 2018.

L'intro tourne en plein écran et passe l'écran principal en 1920x1080
pendant son exécution. La musique est un module OpenMPT joué par libopenmpt.

# OPTIONS
**\-\-help**
:   Affiche une courte aide et quitte.

# TOUCHES
**Échap**
:   Quitte, et restaure la résolution de l'écran.

# FICHIERS
*/usr/share/missingthedeadline-by-name/song.mptm*
:   Musique de l'intro.

# INFOS
https://www.pouet.net/prod.php?which=77431

# BOGUES
L'intro est un exécutable précompilé, sans code source : son comportement
ne peut pas être modifié.

Si l'intro est tuée au lieu d'être fermée avec Échap, l'écran reste en
1920x1080. Restaurez la résolution avec **xrandr**(1) ou avec les
paramètres d'affichage du bureau.

Le module demande un greffon VST (« 4Front Piano ») que libopenmpt ne peut
pas charger, et affiche un avertissement : cet instrument reste muet.

# VOIR AUSSI
**xrandr**(1)

# AUTEURS
Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
