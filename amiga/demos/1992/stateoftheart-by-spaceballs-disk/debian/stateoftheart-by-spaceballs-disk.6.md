% stateoftheart-by-spaceballs-disk(6) Version 1.0+5 | Games Manual
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Spaceballs
% 2026-12-06

# NAME
stateoftheart-by-spaceballs-disk - launcher for the Amiga demo State of the Art by Spaceballs

# SYNOPSIS
**stateoftheart-by-spaceballs-disk** [**\--fullscreen** | **\--window** | **\--help** | **\--version**]

# DESCRIPTION
**State of the Art** is a demo for Amiga OCS/ECS released by Spaceballs
at The Party 1992 in Aars (Denmark), where it won the Amiga demo
competition. Its dancers were rotoscoped from video. Code by Lone Starr;
the opening credits also name Major Asshole, Travolta and TAB Designs.

**stateoftheart-by-spaceballs-disk** starts the demo with **fs-uae**(1).
The emulated machine is an Amiga 500+, booted with the free AROS ROM
from the **amiga-kickstartaros** package: no Commodore Kickstart is
needed. The demo boots from its floppy disk image in drive DF0:. It does
not close fs-uae at the end: quit fs-uae from its menu (**F12**) or by
closing its window.

By default the demo runs in full screen.

# OPTIONS
**\--fullscreen**
:   Start the demo in full screen. This is the default.

**\--window**
:   Start the demo in a 720x576 window.

**\--help**
:   Display a short help message and exit.

**\--version**
:   Display version and author information and exit.

Only one option can be given.

# KEYS
**F12**
:   Open the fs-uae menu.

**Alt+Enter**
:   Toggle between fullscreen and window mode.

**F12+G**
:   Release the mouse.

# FILES
*/usr/share/stateoftheart-by-spaceballs-disk/stateoftheart-by-spaceballs-disk.fs-uae*
:   fs-uae configuration of the demo.

*/usr/share/stateoftheart-by-spaceballs-disk/stateoftheart-by-spaceballs-disk.adz*
:   Floppy disk image of the demo (gzip-compressed ADF).

# BUGS
No known bugs.

# SEE ALSO
**fs-uae**(1)

Pouët page: <https://www.pouet.net/prod.php?which=99>

# AUTHORS
State of the Art was made by Spaceballs.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
