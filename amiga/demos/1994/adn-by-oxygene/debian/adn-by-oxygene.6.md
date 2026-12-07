% adn-by-oxygene(6) Version 1.0+4 | Games Manual
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Oxygene
% 2026-12-07

# NAME
adn-by-oxygene - launcher for the Amiga demo ADN by Oxygene

# SYNOPSIS
**adn-by-oxygene** [**\--fullscreen** | **\--window** | **\--help** | **\--version**]

# DESCRIPTION
**ADN** (Another Dream Now) is a demo for Amiga AGA released by Oxygene
in September 1994 at the 3S Party, where it won the Amiga demo
competition. Code by Oxbab, graphics by Mon.

**adn-by-oxygene** starts the demo with **fs-uae**(1). The emulated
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
*/usr/share/adn-by-oxygene/adn-by-oxygene.fs-uae*
:   fs-uae configuration of the demo.

*/usr/share/adn-by-oxygene/DH1.zip*
:   Hard disk with the demo, mounted as DH1:.

*~/.local/share/games/fs-uae/WHDSaves/*
:   Directory mounted as WHDSaves: on the emulated Amiga.

# BUGS
No known bugs.

# SEE ALSO
**fs-uae**(1)

Pouët page: <https://www.pouet.net/prod.php?which=7621>

# AUTHORS
ADN was made by Oxygene.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
