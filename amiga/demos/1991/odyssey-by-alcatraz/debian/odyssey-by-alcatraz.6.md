% odyssey-by-alcatraz(6) Version 1.1+5 | Games Manual
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Alcatraz
% 2026-12-06

# NAME
odyssey-by-alcatraz - launcher for the Amiga demo Odyssey by Alcatraz

# SYNOPSIS
**odyssey-by-alcatraz** [**\--fullscreen** | **\--window** | **\--help** | **\--version**]

# DESCRIPTION
**Odyssey** is a five-disk demo for Amiga OCS/ECS released by Alcatraz in
December 1991, ranked 1st in the Amiga demo competition of The Party
1991. Code by Hornet, graphics by PGCS, music by Greg, sound effects by
Zoltar.

**odyssey-by-alcatraz** starts the demo with **fs-uae**(1). The emulated
machine is an Amiga 4000/040 with 4 MiB of fast memory, booted with the
free AROS ROM from the **amiga-kickstartaros** package: no Commodore
Kickstart is needed. The boot disk is the WHDLoad hard disk image of the
**amiga-whdloadharddisk** package. WHDLoad loads the five original disks
of the demo, which are extracted into */tmp/odyssey-by-alcatraz/* before
the start and removed afterwards: no disk swapping is needed. When the
demo exits, fs-uae is closed.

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
*/usr/share/odyssey-by-alcatraz/odyssey-by-alcatraz.fs-uae*
:   fs-uae configuration of the demo.

*/usr/share/odyssey-by-alcatraz/DH1.zip*
:   WHDLoad install of the demo, extracted into */tmp/odyssey-by-alcatraz/*
    and mounted as DH1:.

*~/.local/share/games/fs-uae/WHDSaves/*
:   Directory mounted as WHDSaves: on the emulated Amiga.

# BUGS
No known bugs.

# SEE ALSO
**fs-uae**(1)

Pouët page: <https://www.pouet.net/prod.php?which=398>

# AUTHORS
Odyssey was made by Alcatraz. The WHDLoad install was done by Wepl.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
