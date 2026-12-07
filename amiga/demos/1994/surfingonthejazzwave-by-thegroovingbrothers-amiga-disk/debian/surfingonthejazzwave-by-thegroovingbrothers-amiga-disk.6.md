% surfingonthejazzwave-by-thegroovingbrothers-amiga-disk(6) Version 1.0+2 | Games Manual
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,The Grooving Brothers
% 2026-12-07

# NAME
surfingonthejazzwave-by-thegroovingbrothers-amiga-disk - launcher for the Amiga musicdisk Surfing on the Jazz Wave by The Grooving Brothers

# SYNOPSIS
**surfingonthejazzwave-by-thegroovingbrothers-amiga-disk** [**\--fullscreen** | **\--window** | **\--help** | **\--version**]

# DESCRIPTION
**Surfing on the Jazz Wave** is a two-disk jazz musicdisk for Amiga made
by The Grooving Brothers (Tone, Chrylian and Marck).

**surfingonthejazzwave-by-thegroovingbrothers-amiga-disk** starts the
musicdisk with **fs-uae**(1). The emulated machine is an Amiga 1200 with
a 68020 and 2 MiB of fast memory, booted with the free AROS ROM from the
**amiga-kickstartaros** package: no Commodore Kickstart is needed. The
first disk is in DF0: and the second one in DF1:, so no disk change is
needed. After a short text from the authors, the musicdisk decrunches
itself and starts.

By default the musicdisk runs in full screen.

# OPTIONS
**\--fullscreen**
:   Start the musicdisk in full screen. This is the default.

**\--window**
:   Start the musicdisk in a 720x576 window.

**\--help**
:   Display a short help message and exit.

**\--version**
:   Display version and author information and exit.

Only one option can be given.

# KEYS
**F12**
:   Open the fs-uae menu, which can also quit fs-uae.

**Alt+Enter**
:   Toggle between fullscreen and window mode.

**F12+G**
:   Release the mouse.

# FILES
*/usr/share/surfingonthejazzwave-by-thegroovingbrothers-amiga-disk/surfingonthejazzwave-by-thegroovingbrothers-amiga-disk.fs-uae*
:   fs-uae configuration of the musicdisk.

*/usr/share/surfingonthejazzwave-by-thegroovingbrothers-amiga-disk/surfingonthejazzwave-by-thegroovingbrothers-amiga-disk1.adz*, *surfingonthejazzwave-by-thegroovingbrothers-amiga-disk2.adz*
:   Images of the two disks of the musicdisk.

# BUGS
fs-uae is not closed at the end: use the fs-uae menu (**F12**) or close
the window.

# SEE ALSO
**fs-uae**(1)

Pouët page: <https://www.pouet.net/prod.php?which=12752>

# AUTHORS
Surfing on the Jazz Wave was made by The Grooving Brothers.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
