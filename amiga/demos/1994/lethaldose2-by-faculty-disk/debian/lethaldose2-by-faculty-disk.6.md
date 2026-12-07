% lethaldose2-by-faculty-disk(6) Version 1.0+3 | Games Manual
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Faculty
% 2026-12-07

# NAME
lethaldose2-by-faculty-disk - launcher for the Amiga demo Lethal Dose 2 by Faculty

# SYNOPSIS
**lethaldose2-by-faculty-disk** [**\--fullscreen** | **\--window** | **\--help** | **\--version**]

# DESCRIPTION
**Lethal Dose 2** is a two-disk demo for Amiga AGA released by Faculty in
April 1994 at The Hammering 1994, where it won the Amiga demo
competition.

**lethaldose2-by-faculty-disk** starts the demo with **fs-uae**(1). The
emulated machine is an Amiga 1200 with a 68020 and 4 MiB of fast memory,
booted with the free AROS ROM from the **amiga-kickstartaros** package:
no Commodore Kickstart is needed. The demo boots from the image of its
first disk in DF0:.

When the first part is over, the demo shows "Insert Disk and Press
Mouse": open the fs-uae menu (**F12**), put the second disk
(*lethaldose2-by-faculty-disk2.adz*) in DF0:, close the menu, then press
the right mouse button.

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
:   Open the fs-uae menu, to change the disk in DF0: or quit fs-uae.

**Alt+Enter**
:   Toggle between fullscreen and window mode.

**F12+G**
:   Release the mouse.

# FILES
*/usr/share/lethaldose2-by-faculty-disk/lethaldose2-by-faculty-disk.fs-uae*
:   fs-uae configuration of the demo.

*/usr/share/lethaldose2-by-faculty-disk/lethaldose2-by-faculty-disk1.adz*, *lethaldose2-by-faculty-disk2.adz*
:   Images of the two disks of the demo.

# BUGS
The second disk must be inserted by hand from the fs-uae menu. fs-uae is
not closed at the end of the demo: use the fs-uae menu or close the
window.

# SEE ALSO
**fs-uae**(1)

Pouët page: <https://www.pouet.net/prod.php?which=12348>

# AUTHORS
Lethal Dose 2 was made by Faculty.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
