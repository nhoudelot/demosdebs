% quest-by-iris(6) Version 1.0+5 | Games Manual
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Illi Recentes ImperatoreS
% 2026-12-07

# NAME
quest-by-iris - launcher for the Amiga demo Quest by IRIS

# SYNOPSIS
**quest-by-iris** [**\--fullscreen** | **\--window** | **\--help** | **\--version**]

# DESCRIPTION
**Quest** is a 3D demo for Amiga AGA with a 68020 and 16 MB of fast
memory, released by the Danish group Illi Recentes ImperatoreS (IRIS) at
Mekka & Symposium 1999, where it ranked 5th in the Amiga demo
competition. Code by Hastur and Talpa, graphics by Ransom and Bandy,
music by Nutman and Flower, design and story by Darkhawk.

**quest-by-iris** starts the demo with **fs-uae**(1). The emulated
machine is an Amiga 4000/040 with 32 MiB of Zorro III fast memory,
booted with the free AROS ROM from the **amiga-kickstartaros** package:
no Commodore Kickstart is needed. The boot disk is the WHDLoad hard disk
image of the **amiga-whdloadharddisk** package, and the demo is read from
a second, read-only hard disk (*DH1.zip*). The demo files are copied to
RAM: before the demo starts, because the demo writes a temporary file
(*Quest.SWP*) in its directory. When the demo exits, fs-uae is closed.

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
*/usr/share/quest-by-iris/quest-by-iris.fs-uae*
:   fs-uae configuration of the demo.

*/usr/share/quest-by-iris/DH1.zip*
:   Hard disk with the demo, mounted as DH1:.

*~/.local/share/games/fs-uae/WHDSaves/*
:   Directory mounted as WHDSaves: on the emulated Amiga.

# BUGS
No known bugs.

# SEE ALSO
**fs-uae**(1)

Pouët page: <https://www.pouet.net/prod.php?which=2888>

# AUTHORS
Quest was made by Illi Recentes ImperatoreS (IRIS).

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
