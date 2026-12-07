% away-by-genesis(6) Version 1.0+3 | Games Manual
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Genesis
% 2026-12-07

# NAME
away-by-genesis - launcher for the Amiga demo Away by Genesis

# SYNOPSIS
**away-by-genesis** [**\--fullscreen** | **\--window** | **\--help** | **\--version**]

# DESCRIPTION
**Away** is a "disco-trance experience" for Amiga AGA by the Italian
group Genesis, winner of the Amiga demo competition at Trip 1999. Design
and code by Phoenix, graphics by Stile9 and BlazeOne, music by Photon and
DipA, additional code by Skywalker.

**away-by-genesis** starts the demo with **fs-uae**(1). The emulated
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
*/usr/share/away-by-genesis/away-by-genesis.fs-uae*
:   fs-uae configuration of the demo.

*/usr/share/away-by-genesis/DH1.zip*
:   Hard disk with the demo, mounted as DH1:.

*~/.local/share/games/fs-uae/WHDSaves/*
:   Directory mounted as WHDSaves: on the emulated Amiga.

# BUGS
No known bugs.

# SEE ALSO
**fs-uae**(1)

Pouët page: <https://www.pouet.net/prod.php?which=12276>

# AUTHORS
Away was made by Genesis.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
