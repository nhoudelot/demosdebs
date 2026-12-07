% alien-by-scoopex(6) Version 1.0+4 | Games Manual
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Scoopex
% 2026-12-07

# NAME
alien-by-scoopex - launcher for the Amiga demo Alien by Scoopex

# SYNOPSIS
**alien-by-scoopex** [**\--fullscreen** | **\--window** | **\--help** | **\--version**]

# DESCRIPTION
**Alien** is a demo for Amiga AGA released by Scoopex in June 1995,
ranked 2nd in the Amiga demo competition at Abduction 1995, with code by
Antibyte, graphics by Made and Absurd, and music by Laxical.

**alien-by-scoopex** starts the demo with **fs-uae**(1). The emulated
machine is an Amiga 1200 with a 68020 and 64 MiB of Zorro III fast
memory, booted with the free AROS ROM from the **amiga-kickstartaros**
package: no Commodore Kickstart is needed. The boot disk is the WHDLoad
hard disk image of the **amiga-whdloadharddisk** package, and the demo is
read from a second, read-only hard disk (*DH1.zip*). When the demo exits,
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
**F12**
:   Open the fs-uae menu.

**Alt+Enter**
:   Toggle between fullscreen and window mode.

**F12+G**
:   Release the mouse.

# FILES
*/usr/share/alien-by-scoopex/alien-by-scoopex.fs-uae*
:   fs-uae configuration of the demo.

*/usr/share/alien-by-scoopex/DH1.zip*
:   Hard disk with the demo, mounted as DH1:.

*~/.local/share/games/fs-uae/WHDSaves/*
:   Directory mounted as WHDSaves: on the emulated Amiga.

# BUGS
No known bugs.

# SEE ALSO
**fs-uae**(1)

Pouët page: <https://www.pouet.net/prod.php?which=5391>

# AUTHORS
Alien was made by Scoopex.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
