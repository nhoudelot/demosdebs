% witpremium-by-freezers(6) Version 1.0+3 | Games Manual
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Freezers
% 2026-12-07

# NAME
witpremium-by-freezers - launcher for the Amiga demo Wit Premium by Freezers

# SYNOPSIS
**witpremium-by-freezers** [**\--fullscreen** | **\--window** | **\--help** | **\--version**]

# DESCRIPTION
**Wit Premium** is a demo for Amiga AGA released by Freezers in November
1994 at Gelloween 1994, where it ranked 2nd in the Amiga demo
competition. Code and design by Sputnik1969, music by Bethoven.

**witpremium-by-freezers** starts the demo with **fs-uae**(1). The
emulated machine is an Amiga 1200 with a 68020 and 4 MiB of fast memory,
booted with the free AROS ROM from the **amiga-kickstartaros** package:
no Commodore Kickstart is needed. The boot disk is the WHDLoad hard disk
image of the **amiga-whdloadharddisk** package, and the demo is read from
a second, read-only hard disk (*DH1.zip*).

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
**L**
:   While the blue buildings are shown at the beginning of the demo,
    starts a hidden part.

**F12**
:   Open the fs-uae menu, which can also quit fs-uae.

**Alt+Enter**
:   Toggle between fullscreen and window mode.

**F12+G**
:   Release the mouse.

# FILES
*/usr/share/witpremium-by-freezers/witpremium-by-freezers.fs-uae*
:   fs-uae configuration of the demo.

*/usr/share/witpremium-by-freezers/DH1.zip*
:   Hard disk with the demo, mounted as DH1:.

*~/.local/share/games/fs-uae/WHDSaves/*
:   Directory mounted as WHDSaves: on the emulated Amiga.

# BUGS
The demo takes over the whole machine. If fs-uae stays open at the end,
use the fs-uae menu (**F12**) or close the window.

# SEE ALSO
**fs-uae**(1)

Pouët page: <https://www.pouet.net/prod.php?which=4725>

# AUTHORS
Wit Premium was made by Freezers.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
