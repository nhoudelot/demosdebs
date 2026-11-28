% ssri-by-traction(6) Version 1.0 | SSRI User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Traction
% 2026-11-28

# NAME
**ssri-by-traction** - run the SSRI 64k intro by Traction

# SYNOPSIS
**ssri-by-traction** [*options*]

# DESCRIPTION
**SSRI** is a 64k intro released by Traction in October 2005 at
Function 2005, where it won the combined 64k competition.

This version is built from the sources of the Linux/OS X port by
Waffle/ExHouse, moved to SDL2 and libopenmpt. The window can be
resized; the original 4:3 aspect ratio is always kept, with black
borders when needed. V-Sync is enabled.

# OPTIONS
**-f**, **-\-fullscreen**
:   Start in fullscreen mode, at the desktop resolution (default).

**-w**, **-\-window**
:   Start in a 1024×768 window.

**-h**, **-\-help**
:   Print the list of options and exit.

# KEYS
**F**
:   Switch between fullscreen and window.

**Esc**, **Q**
:   Quit. Closing the window also quits.

# FILES
*/usr/share/ssri-by-traction/music.xm*
:   The music of the intro.

# SEE ALSO
<https://www.pouet.net/prod.php?which=19434>

# BUGS
The glow filter works on a 512×512 area of the screen: in a window
smaller than 512 pixels high, some scenes are drawn incorrectly.

# AUTHORS
**SSRI** was made by Traction; Linux and OS X port by Waffle/ExHouse.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
