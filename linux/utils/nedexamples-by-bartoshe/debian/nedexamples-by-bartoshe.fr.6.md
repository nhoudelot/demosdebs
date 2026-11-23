% nedexamples-by-bartoshe(6) Version 1.0 | Jeux et démos
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,bartoshe
% 2026-11-23

# NOM

ned-dragonhell, ned-flowers, ned-fractalbulb, ned-madonna,
ned-orgasmsofthedeath, ned-residentevil-fronthall,
ned-residentevil-village - productions d'exemple de bartoshe pour NED Player

# SYNOPSIS

**ned-dragonhell** [**\-\-help**]

**ned-flowers** [**\-\-help**]

**ned-fractalbulb** [**\-\-help**]

**ned-madonna** [**\-\-help**]

**ned-orgasmsofthedeath** [**\-\-help**]

**ned-residentevil-fronthall** [**\-\-help**]

**ned-residentevil-village** [**\-\-help**]

# DESCRIPTION

Ces commandes lancent les productions d'exemple écrites par bartoshe dans
le langage de script NED de son framework Dead Deer :

**ned-dragonhell**
: Dragon Hell (2016).

**ned-flowers**
: Bouquet de fleurs (2014).

**ned-fractalbulb**
: Fractal Bulb (2013), une fractale 3D calculée par un shader.

**ned-madonna**
: Madonna (2017).

**ned-orgasmsofthedeath**
: Orgasms of the Death (2016).

**ned-residentevil-fronthall**
: Resident Evil, le hall d'entrée (2016).

**ned-residentevil-village**
: Resident Evil, le village (2016).

Chaque commande se place dans le dossier de la production, sous
*/usr/share/nedexamples-by-bartoshe/*, puis lance **nedplayer**(1), qui y
lit *data/player.conf*. Les productions s'affichent en plein écran.

# OPTIONS

**\-\-help**
: Affiche un court message d'aide et quitte.

# FICHIERS

*/usr/share/nedexamples-by-bartoshe/*NOM*/*NOM*.ned*
: Script NED de la production (*bouquetdefleurs.ned*, *bulb.ned*,
  *fronthall.ned* et *village.ned* pour flowers, fractalbulb et les deux
  scènes de Resident Evil).

*/usr/share/nedexamples-by-bartoshe/*NOM*/data/player.conf*
: Configuration lue par **nedplayer**(1) : script, dossier de base et
  mode d'affichage. Remplacez **fullscreen** par **windowed** dans une
  copie du dossier pour lancer une production dans une fenêtre.

*/usr/share/nedexamples-by-bartoshe/*NOM*/fonts*
: Lien vers */usr/share/nedplayer/fonts*.

# VOIR AUSSI

**nedplayer**(1), **nedscript-fire-tutorial**(6)

# AUTEURS

Les productions sont écrites par Laurent Cancé Francis (bartoshe).

Empaqueté pour Debian/Ubuntu par Nicolas HOUDELOT <nicolas@demosdebs.org>.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.

# COPYRIGHT

The productions are distributed under the GNU General Public License,
version 3 or later.
