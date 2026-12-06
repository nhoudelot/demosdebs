% firstanniversary-by-melondezign(6) Version 1.0+4 | Games Manual
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Melon Dezign
% 2026-12-06

# NAME
firstanniversary-by-melondezign - launcher for the Amiga intro First Anniversary by Melon Dezign

# SYNOPSIS
**firstanniversary-by-melondezign** [**\--fullscreen** | **\--window** | **\--help** | **\--version**]

# DESCRIPTION
**First Anniversary** is an Amiga intro released by Melon Dezign in
October 1992 to celebrate the first year of the group, with code by
Performer, graphics by Walt Simpson and music by TDK of Anthrox.

**firstanniversary-by-melondezign** starts the intro with **fs-uae**(1).
The emulated machine is an Amiga 600 with 4 MiB of fast memory, booted
with the free AROS ROM from the **amiga-kickstartaros** package: no
Commodore Kickstart is needed. The boot disk is the WHDLoad hard disk
image of the **amiga-whdloadharddisk** package, and the intro is read
from a second, read-only hard disk (*DH1.zip*). When the intro exits,
fs-uae is closed.

By default the intro runs in full screen.

# OPTIONS
**\--fullscreen**
:   Start the intro in full screen. This is the default.

**\--window**
:   Start the intro in a 720x576 window.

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
*/usr/share/firstanniversary-by-melondezign/firstanniversary-by-melondezign.fs-uae*
:   fs-uae configuration of the intro.

*/usr/share/firstanniversary-by-melondezign/DH1.zip*
:   Hard disk with the intro, mounted as DH1:.

*~/.local/share/games/fs-uae/WHDSaves/*
:   Directory mounted as WHDSaves: on the emulated Amiga.

# BUGS
No known bugs.

# SEE ALSO
**fs-uae**(1)

Pouët page: <https://www.pouet.net/prod.php?which=49812>

# AUTHORS
First Anniversary was made by Melon Dezign.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
