% nedscript-fire-tutorial(6) Version 3.14.98 | Games and Demos
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,bartoshe
% 2026-11-23

# NAME

nedscript-fire-tutorial - fire effect tutorial for NED Player

# SYNOPSIS

**nedscript-fire-tutorial** [**--help**]

# DESCRIPTION

**nedscript-fire-tutorial** runs the fire effect tutorial shipped with
NED Player, the runtime of the Dead Deer framework by bartoshe. The
tutorial shows the particle and palette animation techniques of the NED
scripting language.

The command changes to */usr/share/nedscript-fire-tutorial*, then runs
**nedplayer**(1), which reads *data/player.conf* there. The tutorial runs
in full screen.

# OPTIONS

**--help**
: Show a short help message and exit.

# FILES

*/usr/share/nedscript-fire-tutorial/data/script_fire_tutorial.ned*
: NED script of the tutorial; a good starting point to write a new one.

*/usr/share/nedscript-fire-tutorial/data/player.conf*
: Configuration read by **nedplayer**(1).

# SEE ALSO

**nedplayer**(1)

# AUTHORS

The tutorial is written by Laurent Cancé Francis (bartoshe).

Packaged for Debian/Ubuntu by Nicolas HOUDELOT <nicolas@demosdebs.org>.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
