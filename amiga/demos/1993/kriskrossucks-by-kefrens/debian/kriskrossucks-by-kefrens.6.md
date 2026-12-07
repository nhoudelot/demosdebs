% kriskrossucks-by-kefrens(6) Version 1.0+5 | Games Manual
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Kefrens
% 2026-12-07

# NAME
kriskrossucks-by-kefrens - launcher for the Amiga intro Kris Kros Sucks by Kefrens

# SYNOPSIS
**kriskrossucks-by-kefrens** [**\--fullscreen** | **\--window** | **\--help** | **\--version**]

# DESCRIPTION
**Kris Kros Sucks** is a party intro for Amiga OCS/ECS released by
Kefrens in 1993. Code, graphics and text by Zinko, music by HMC of
Alcatraz.

**kriskrossucks-by-kefrens** starts the intro with **fs-uae**(1). The
emulated machine is an Amiga 1200 with 4 MiB of fast memory, booted with
the free AROS ROM from the **amiga-kickstartaros** package: no Commodore
Kickstart is needed. The boot disk is the WHDLoad hard disk image of the
**amiga-whdloadharddisk** package, and the intro is read from a second,
read-only hard disk (*DH1.zip*). When the intro exits, fs-uae is closed.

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
*/usr/share/kriskrossucks-by-kefrens/kriskrossucks-by-kefrens.fs-uae*
:   fs-uae configuration of the intro.

*/usr/share/kriskrossucks-by-kefrens/DH1.zip*
:   Hard disk with the intro, mounted as DH1:.

*~/.local/share/games/fs-uae/WHDSaves/*
:   Directory mounted as WHDSaves: on the emulated Amiga.

# BUGS
No known bugs.

# SEE ALSO
**fs-uae**(1)

Pouët page: <https://www.pouet.net/prod.php?which=10251>

# AUTHORS
Kris Kros Sucks was made by Kefrens.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
