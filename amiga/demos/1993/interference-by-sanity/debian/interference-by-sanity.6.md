% interference-by-sanity(6) Version 1.0+4 | Games Manual
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Sanity
% 2026-12-07

# NAME
interference-by-sanity - launcher for the Amiga demo Interference by Sanity

# SYNOPSIS
**interference-by-sanity** [**\--fullscreen** | **\--window** | **\--help** | **\--version**]

# DESCRIPTION
**Interference** is a one-file trackmo for Amiga OCS/ECS released by
Sanity on 1 May 1993. Code by Microforce and Cosmos, graphics by Cougar
and Havok, music by Virgill.

**interference-by-sanity** starts the demo with **fs-uae**(1). The
emulated machine is an Amiga 4000/040 with 64 MiB of Zorro III memory,
booted with the free AROS ROM from the **amiga-kickstartaros** package:
no Commodore Kickstart is needed. The boot disk is the WHDLoad hard disk
image of the **amiga-whdloadharddisk** package, and the demo is read
from a second, read-only hard disk (*DH1.zip*). When the demo exits,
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
*/usr/share/interference-by-sanity/interference-by-sanity.fs-uae*
:   fs-uae configuration of the demo.

*/usr/share/interference-by-sanity/DH1.zip*
:   Hard disk with the demo, mounted as DH1:.

*~/.local/share/games/fs-uae/WHDSaves/*
:   Directory mounted as WHDSaves: on the emulated Amiga.

# BUGS
No known bugs.

# SEE ALSO
**fs-uae**(1)

Pouët page: <https://www.pouet.net/prod.php?which=401>

# AUTHORS
Interference was made by Sanity.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
