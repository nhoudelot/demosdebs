% retrovibes-by-noxwings(6) Version 1.0 | Manuel de Retro-Vibes
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,NoxWings
% 2026-11-28

# NOM
**retrovibes-by-noxwings** - lancer l'intro Retro-Vibes de NoxWings

# SYNOPSIS
**retrovibes-by-noxwings**

**retrovibes-by-noxwings** *LARGEUR* *HAUTEUR* [*ÉCHELLE* [**fullscreen**]]

**retrovibes-by-noxwings** **-h**|**\--help**

# DESCRIPTION
**Retro-Vibes** est une intro Linux x86-64 de 21 kilo-octets, sortie par
NoxWings en juillet 2020. Elle a terminé 2e de la compétition d'intros
combinée à l'Euskal 2020. C'est la première production de son auteur.

Tout est dessiné de façon procédurale avec des shaders OpenGL 3.3
(champs de distance signés et raymarching), et la musique est jouée par
un petit synthétiseur en temps réel. La fenêtre et le son passent par SDL2.

Sans argument, un lanceur s'ouvre : choisissez la taille de la fenêtre
parmi les résolutions de vos écrans, le mode d'affichage (fenêtre ou
plein écran), puis cliquez sur **Launch Intro**. Les choix sont
enregistrés pour le lancement suivant.

Avec des arguments, l'intro démarre directement, sans le lanceur.

# OPTIONS
*LARGEUR* *HAUTEUR*
:   Taille de la fenêtre en pixels (entiers positifs).

*ÉCHELLE*
:   Échelle de la cible de rendu, nombre à virgule positif (par défaut :
    1.0). Une valeur inférieure à 1.0 calcule moins de pixels, ce qui est
    plus rapide sur une carte graphique lente.

**fullscreen**
:   Tout quatrième argument lance l'intro en plein écran.

**-h**, **\--help**
:   Affiche une aide courte et quitte.

# FICHIERS
*\$XDG_CONFIG_HOME/retrovibes-by-noxwings/settings.json*
:   Réglages enregistrés par le lanceur (par défaut :
    *~/.config/retrovibes-by-noxwings/settings.json*).

*/usr/lib/x86_64-linux-gnu/retrovibes-by-noxwings/retro-vibes.out*
:   L'intro elle-même, extraite de son script shell auto-décompressant.

# EXEMPLES
**retrovibes-by-noxwings 1920 1080 1.0 fullscreen**
:   Lance l'intro en plein écran en 1920x1080.

**retrovibes-by-noxwings 1280 720 0.5**
:   Lance l'intro dans une fenêtre 1280x720, calculée en demi-résolution.

# BOGUES
L'intro demande OpenGL 3.3. La liste des résolutions du lanceur vient de
Qt (6.7 ou plus récent) ou de **xrandr**(1) ; sous Wayland avec un Qt plus
ancien, seule la résolution courante de chaque écran peut apparaître.

# VOIR AUSSI
https://www.pouet.net/prod.php?which=86467,
https://github.com/NoxWings/retro-vibes-executable

# AUTEURS
Retro-Vibes a été réalisée par NoxWings (code, graphismes et musique).

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
