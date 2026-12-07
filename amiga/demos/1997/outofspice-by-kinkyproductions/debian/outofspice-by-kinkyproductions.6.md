% outofspice-by-kinkyproductions(6) Version 1.0+4 | Games Manual
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Kinky Productions
% 2026-12-07

# NAME
outofspice-by-kinkyproductions - launcher for the Amiga demo Out of Spice by Kinky Productions

# SYNOPSIS
**outofspice-by-kinkyproductions** [**\--fullscreen** | **\--window** | **\--help** | **\--version**]

# DESCRIPTION
**Out of Spice** is a Spice Girls demo for Amiga AGA by the Dutch group
Kinky Productions (Kinky!), ranked 2nd in the Amiga demo competition of
Abduction 1997. Code by Infant, music by Substance (intro and end) and
iSo (main part), design by Kinky!.

**outofspice-by-kinkyproductions** starts the demo with **fs-uae**(1).
The emulated machine is an Amiga 1200/020 with 4 MiB of fast memory,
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
*/usr/share/outofspice-by-kinkyproductions/outofspice-by-kinkyproductions.fs-uae*
:   fs-uae configuration of the demo.

*/usr/share/outofspice-by-kinkyproductions/DH1.zip*
:   Hard disk with the demo, mounted as DH1:.

*~/.local/share/games/fs-uae/WHDSaves/*
:   Directory mounted as WHDSaves: on the emulated Amiga.

*/usr/share/doc/outofspice-by-kinkyproductions/OutOfSpice.README*
:   Original readme of the demo.

# BUGS
No known bugs.

# SEE ALSO
**fs-uae**(1)

Pouët page: <https://www.pouet.net/prod.php?which=14053>

# AUTHORS
Out of Spice was made by Kinky Productions.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
