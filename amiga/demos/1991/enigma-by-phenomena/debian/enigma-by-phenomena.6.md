% enigma-by-phenomena(6) Version 1.3+2 | Games Manual
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Phenomena
% 2026-12-06

# NAME
enigma-by-phenomena - launcher for the Amiga demo Enigma by Phenomena

# SYNOPSIS
**enigma-by-phenomena** [**\--fullscreen** | **\--window** | **\--help** | **\--version**]

# DESCRIPTION
**Enigma** is a demo for Amiga OCS/ECS released by Phenomena in March
1991, ranked 1st in the Amiga demo competition of the Anarchy Easter
Party 1991. Code by Azatoth, graphics by Uno, music by Firefox.

**enigma-by-phenomena** starts the demo with **fs-uae**(1). The emulated
machine is an Amiga 4000/040 with 4 MiB of fast memory, booted with the
free AROS ROM from the **amiga-kickstartaros** package: no Commodore
Kickstart is needed. The boot disk is the WHDLoad hard disk image of the
**amiga-whdloadharddisk** package. WHDLoad loads the original disk of the
demo, which is extracted into */tmp/enigma-by-phenomena/* before the
start and removed afterwards. When the demo exits, fs-uae is closed.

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
:   Quit the demo (WHDLoad quit key) and fs-uae.

**F12**
:   Open the fs-uae menu.

**Alt+Enter**
:   Toggle between fullscreen and window mode.

**F12+G**
:   Release the mouse.

# FILES
*/usr/share/enigma-by-phenomena/enigma-by-phenomena.fs-uae*
:   fs-uae configuration of the demo.

*/usr/share/enigma-by-phenomena/DH1.zip*
:   WHDLoad install of the demo, extracted into */tmp/enigma-by-phenomena/*
    and mounted as DH1:.

*~/.local/share/games/fs-uae/WHDSaves/*
:   Directory mounted as WHDSaves: on the emulated Amiga.

# BUGS
No known bugs.

# SEE ALSO
**fs-uae**(1)

Pouët page: <https://www.pouet.net/prod.php?which=394>

# AUTHORS
Enigma was made by Phenomena. The WHDLoad install was done by BlackWine
and updated by StingRay.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
