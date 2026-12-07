% 9fingers-by-spaceballs-whdload(6) Version 1.0+6 | Games Manual
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Spaceballs
% 2026-12-07

# NAME
9fingers-by-spaceballs-whdload - launcher for the Amiga demo 9 Fingers by Spaceballs

# SYNOPSIS
**9fingers-by-spaceballs-whdload** [**\--fullscreen** | **\--window** | **\--help** | **\--version**]

# DESCRIPTION
**9 Fingers** is a two-disk trackmo for Amiga OCS/ECS released by
Spaceballs at The Party 1993, where it ranked 4th in the Amiga demo
competition. Code by Lone Starr.

**9fingers-by-spaceballs-whdload** starts the demo with **fs-uae**(1).
The emulated machine is an Amiga 4000/040 with 4 MiB of fast memory,
booted with the free AROS ROM from the **amiga-kickstartaros** package:
no Commodore Kickstart is needed. The boot disk is the WHDLoad hard disk
image of the **amiga-whdloadharddisk** package. The demo is run by
WHDLoad, with the install made by Wepl (version 1.2): its files are
extracted from *DH1.zip* into */tmp/9fingers-by-spaceballs-whdload/*,
mounted as DH1:, and removed when fs-uae exits. When the demo is quit,
fs-uae is closed.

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
:   Quit the demo (WHDLoad quit key), then fs-uae.

**F12**
:   Open the fs-uae menu.

**Alt+Enter**
:   Toggle between fullscreen and window mode.

**F12+G**
:   Release the mouse.

# FILES
*/usr/share/9fingers-by-spaceballs-whdload/9fingers-by-spaceballs-whdload.fs-uae*
:   fs-uae configuration of the demo.

*/usr/share/9fingers-by-spaceballs-whdload/DH1.zip*
:   WHDLoad install of the demo.

*/tmp/9fingers-by-spaceballs-whdload/*
:   Temporary copy of DH1.zip, mounted as DH1: while the demo runs.

*~/.local/share/games/fs-uae/WHDSaves/*
:   Directory mounted as WHDSaves: on the emulated Amiga.

# BUGS
No known bugs.

# SEE ALSO
**fs-uae**(1)

Pouët page: <https://www.pouet.net/prod.php?which=100>

# AUTHORS
9 Fingers was made by Spaceballs.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
