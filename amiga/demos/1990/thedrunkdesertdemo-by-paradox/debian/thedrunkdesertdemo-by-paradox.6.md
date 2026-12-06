% thedrunkdesertdemo-by-paradox(6) Version 1.0+4 | Games Manual
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Paradox
% 2026-12-06

# NAME
thedrunkdesertdemo-by-paradox - launcher for the Amiga demo The Drunk Desert Demo by Paradox

# SYNOPSIS
**thedrunkdesertdemo-by-paradox** [**\--fullscreen** | **\--window** | **\--help** | **\--version**]

# DESCRIPTION
**The Drunk Desert Demo** is a demo for Amiga OCS/ECS released by
Paradox (Mutant Frog Productions) in May 1990, with code by JP, and
graphics, music ("Leave the Brain") and texts by Fab.

**thedrunkdesertdemo-by-paradox** starts the demo with **fs-uae**(1).
The emulated machine is an Amiga 600 with 4 MiB of fast memory, booted
with the free AROS ROM from the **amiga-kickstartaros** package: no
Commodore Kickstart is needed. The boot disk is the WHDLoad hard disk
image of the **amiga-whdloadharddisk** package. The demo and its WHDLoad
install, made by Dr Cinicus in 2012, are copied from *DH1.zip* to
*/tmp/thedrunkdesertdemo-by-paradox/*, mounted as a second hard disk,
and removed when fs-uae exits. When the demo is quit, fs-uae is closed.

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
**F10**
:   Quit the demo (WHDLoad quit key).

**F12**
:   Open the fs-uae menu.

**Alt+Enter**
:   Toggle between fullscreen and window mode.

**F12+G**
:   Release the mouse.

# FILES
*/usr/share/thedrunkdesertdemo-by-paradox/thedrunkdesertdemo-by-paradox.fs-uae*
:   fs-uae configuration of the demo.

*/usr/share/thedrunkdesertdemo-by-paradox/DH1.zip*
:   Hard disk with the demo and its WHDLoad install.

*/tmp/thedrunkdesertdemo-by-paradox/*
:   Copy of the hard disk, mounted as DH1: while the demo runs.

*~/.local/share/whdload/*
:   Optional directory mounted as L: on the emulated Amiga.

*~/.local/share/games/fs-uae/WHDSaves/*
:   Directory mounted as WHDSaves: on the emulated Amiga.

*/usr/share/doc/thedrunkdesertdemo-by-paradox/ReadMe*
:   ReadMe of the WHDLoad install.

# BUGS
No known bugs.

# SEE ALSO
**fs-uae**(1)

Pouët page: <https://www.pouet.net/prod.php?which=4428>

# AUTHORS
The Drunk Desert Demo was made by Paradox. The WHDLoad install was made
by Dr Cinicus.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
