% alpenclub52-by-depth(6) Version 1.0+3 | Games Manual
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Depth
% 2026-12-07

# NAME
alpenclub52-by-depth - launcher for the Amiga demo Alpenclüb '52 by Depth

# SYNOPSIS
**alpenclub52-by-depth** [**\--fullscreen** | **\--window** | **\--help** | **\--version**]

# DESCRIPTION
**Alpenclüb '52** is "a rather jocular demonstration" for Amiga AGA
released by Depth at Mekka & Symposium 1999, where it ranked 6th in the
Amiga demo competition. Code and music by Cytron, graphics, idea and
text by IB.

**alpenclub52-by-depth** starts the demo with **fs-uae**(1). The emulated
machine is an Amiga 4000/040 with 4 MiB of fast memory, booted with the
free AROS ROM from the **amiga-kickstartaros** package: no Commodore
Kickstart is needed. The boot disk is the WHDLoad hard disk image of the
**amiga-whdloadharddisk** package, and the demo is read from a second,
read-only hard disk (*DH1.zip*). When the demo exits, fs-uae is closed.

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
*/usr/share/alpenclub52-by-depth/alpenclub52-by-depth.fs-uae*
:   fs-uae configuration of the demo.

*/usr/share/alpenclub52-by-depth/DH1.zip*
:   Hard disk with the demo, mounted as DH1:.

*~/.local/share/games/fs-uae/WHDSaves/*
:   Directory mounted as WHDSaves: on the emulated Amiga.

# BUGS
No known bugs.

# SEE ALSO
**fs-uae**(1)

Pouët page: <https://www.pouet.net/prod.php?which=7722>

# AUTHORS
Alpenclüb '52 was made by Depth.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
