% nedexamples-by-bartoshe(6) Version 1.0 | Games and Demos
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,bartoshe
% 2026-11-23

# NAME

ned-dragonhell, ned-flowers, ned-fractalbulb, ned-madonna,
ned-orgasmsofthedeath, ned-residentevil-fronthall,
ned-residentevil-village - NED Player example productions by bartoshe

# SYNOPSIS

**ned-dragonhell** [**\-\-help**]

**ned-flowers** [**\-\-help**]

**ned-fractalbulb** [**\-\-help**]

**ned-madonna** [**\-\-help**]

**ned-orgasmsofthedeath** [**\-\-help**]

**ned-residentevil-fronthall** [**\-\-help**]

**ned-residentevil-village** [**\-\-help**]

# DESCRIPTION

These commands run the example productions written by bartoshe in the
NED scripting language of his Dead Deer framework:

**ned-dragonhell**
: Dragon Hell (2016).

**ned-flowers**
: Bouquet de fleurs (2014).

**ned-fractalbulb**
: Fractal Bulb (2013), a 3D fractal rendered by a shader.

**ned-madonna**
: Madonna (2017).

**ned-orgasmsofthedeath**
: Orgasms of the Death (2016).

**ned-residentevil-fronthall**
: Resident Evil, front hall (2016).

**ned-residentevil-village**
: Resident Evil, village (2016).

Each command changes to the directory of the production under
*/usr/share/nedexamples-by-bartoshe/*, then runs **nedplayer**(1), which
reads *data/player.conf* there. The productions run in full screen.

# OPTIONS

**\-\-help**
: Show a short help message and exit.

# FILES

*/usr/share/nedexamples-by-bartoshe/*NAME*/*NAME*.ned*
: NED script of the production (*bouquetdefleurs.ned*, *bulb.ned*,
  *fronthall.ned* and *village.ned* for flowers, fractalbulb and the two
  Resident Evil scenes).

*/usr/share/nedexamples-by-bartoshe/*NAME*/data/player.conf*
: Configuration read by **nedplayer**(1): script, base directory and
  display mode. Replace **fullscreen** by **windowed** in a copy of the
  directory to run a production in a window.

*/usr/share/nedexamples-by-bartoshe/*NAME*/fonts*
: Link to */usr/share/nedplayer/fonts*.

# SEE ALSO

**nedplayer**(1), **nedscript-fire-tutorial**(6)

# AUTHORS

The productions are written by Laurent Cancé Francis (bartoshe).

Packaged for Debian/Ubuntu by Nicolas HOUDELOT <nicolas@demosdebs.org>.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.

# COPYRIGHT

The productions are distributed under the GNU General Public License,
version 3 or later.
