% whenwerideinourenemies-by-skarla(6) Version 1.0+3 | Games Manual
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Skarla
% 2026-12-07

# NAME
whenwerideinourenemies-by-skarla - launcher for the Amiga demo When We Ride On Our Enemies by Skarla

# SYNOPSIS
**whenwerideinourenemies-by-skarla** [**\--fullscreen** | **\--window** | **\--help** | **\--version**]

# DESCRIPTION
**When We Ride On Our Enemies** is a 3D demo for Amiga AGA with a 68060
(or a 68030/68040 with FPU) released by Skarla at Mekka & Symposium 1999,
where it ranked 2nd in the Amiga demo competition. Code by Jamie,
graphics by Norm, music by Marvin, with Horus and Nash.

**whenwerideinourenemies-by-skarla** starts the demo with **fs-uae**(1).
The emulated machine is an Amiga 4000/040 with 8 MiB of fast memory,
booted with the free AROS ROM from the **amiga-kickstartaros** package:
no Commodore Kickstart is needed. The boot disk is the WHDLoad hard disk
image of the **amiga-whdloadharddisk** package, and the demo is read from
a second, read-only hard disk (*DH1.zip*). When the demo exits, fs-uae is
closed.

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
*/usr/share/whenwerideinourenemies-by-skarla/whenwerideinourenemies-by-skarla.fs-uae*
:   fs-uae configuration of the demo.

*/usr/share/whenwerideinourenemies-by-skarla/DH1.zip*
:   Hard disk with the demo, mounted as DH1:.

*~/.local/share/games/fs-uae/WHDSaves/*
:   Directory mounted as WHDSaves: on the emulated Amiga.

# BUGS
No known bugs.

# SEE ALSO
**fs-uae**(1)

Pouët page: <https://www.pouet.net/prod.php?which=2857>

# AUTHORS
When We Ride On Our Enemies was made by Skarla.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
