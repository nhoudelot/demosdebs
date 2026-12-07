% vision-by-oxygene(6) Version 1.0+4 | Games Manual
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Oxygene
% 2026-12-07

# NAME
vision-by-oxygene - launcher for the Amiga demo Vision by Oxygene

# SYNOPSIS
**vision-by-oxygene** [**\--fullscreen** | **\--window** | **\--help** | **\--version**]

# DESCRIPTION
**Vision** is a demo for Amiga AGA released by Oxygene in December 1995,
ranked 2nd in the Amiga demo competition at The Party 1995, with code by
Oxbab, graphics by Niko, Mon and Spiral, and music by Clawz of Bomb.

**vision-by-oxygene** starts the demo with **fs-uae**(1). The emulated
machine is an Amiga 1200 with a 68020 and 4 MiB of fast memory, booted
with the free AROS ROM from the **amiga-kickstartaros** package: no
Commodore Kickstart is needed. The boot disk is the WHDLoad hard disk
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
*/usr/share/vision-by-oxygene/vision-by-oxygene.fs-uae*
:   fs-uae configuration of the demo.

*/usr/share/vision-by-oxygene/DH1.zip*
:   Hard disk with the demo, mounted as DH1:.

*~/.local/share/games/fs-uae/WHDSaves/*
:   Directory mounted as WHDSaves: on the emulated Amiga.

# BUGS
No known bugs.

# SEE ALSO
**fs-uae**(1)

Pouët page: <https://www.pouet.net/prod.php?which=3032>

# AUTHORS
Vision was made by Oxygene.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
