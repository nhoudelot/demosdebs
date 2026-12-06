% flowerpower-by-anarchy-amiga-whd(6) Version 1.1 | Games Manual
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Anarchy
% 2026-12-06

# NAME
flowerpower-by-anarchy-amiga-whd - launcher for the Amiga demo Flower Power by Anarchy

# SYNOPSIS
**flowerpower-by-anarchy-amiga-whd** [**\--fullscreen** | **\--window** | **\--help** | **\--version**]

# DESCRIPTION
**Flower Power** is a trackmo for Amiga OCS/ECS released by Anarchy in
October 1992, which won the Amiga demo competition at Digital Symposium
1992. Code by MCM and Tron, graphics and design by E Toball, music by
Jester, end part music by Format (4mat).

**flowerpower-by-anarchy-amiga-whd** starts the demo with **fs-uae**(1).
The emulated machine is an Amiga 1200 with 4 MiB of fast memory, booted
with the free AROS ROM from the **amiga-kickstartaros** package: no
Commodore Kickstart is needed. The boot disk is the WHDLoad hard disk
image of the **amiga-whdloadharddisk** package. The demo is run by
WHDLoad, with the install made by Mick (version 1.0) and StingRay
(version 1.1): its files are extracted from *DH1.zip* into
*/tmp/flowerpower-by-anarchy-amiga-whd/*, mounted as DH1:, and removed
when fs-uae exits. When the demo is quit, fs-uae is closed.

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
**F10**
:   Quit the demo (WHDLoad quit key), then fs-uae.

**F12**
:   Open the fs-uae menu.

**Alt+Enter**
:   Toggle between fullscreen and window mode.

**F12+G**
:   Release the mouse.

# FILES
*/usr/share/flowerpower-by-anarchy-amiga-whd/flowerpower-by-anarchy-amiga-whd.fs-uae*
:   fs-uae configuration of the demo.

*/usr/share/flowerpower-by-anarchy-amiga-whd/DH1.zip*
:   WHDLoad install of the demo.

*/tmp/flowerpower-by-anarchy-amiga-whd/*
:   Temporary copy of DH1.zip, mounted as DH1: while the demo runs.

*~/.local/share/games/fs-uae/WHDSaves/*
:   Directory mounted as WHDSaves: on the emulated Amiga.

# BUGS
WHDLoad sometimes stops at the start of the demo with a "Line 1111
Emulator" exception: quit and start the demo again.

# SEE ALSO
**fs-uae**(1)

Pouët page: <https://www.pouet.net/prod.php?which=3037>

# AUTHORS
Flower Power was made by Anarchy. The WHDLoad install was made by Mick
and StingRay.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
