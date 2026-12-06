% nitte-by-passion(6) Version 1.0+4 | Games Manual
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Passion
% 2026-12-06

# NAME
nitte-by-passion - launcher for the Amiga intro Nitte by Passion

# SYNOPSIS
**nitte-by-passion** [**\--fullscreen** | **\--window** | **\--help** | **\--version**]

# DESCRIPTION
**Nitte** is a 40k intro for Amiga AGA by Passion, ranked 3rd in the
Amiga 40k intro competition at The Party 1994, with code by Boogeyman
and graphics by Blizzart.

**nitte-by-passion** starts the intro with **fs-uae**(1). The emulated
machine is an Amiga 1200 with 4 MiB of fast memory, booted with the free
AROS ROM from the **amiga-kickstartaros** package: no Commodore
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
*/usr/share/nitte-by-passion/nitte-by-passion.fs-uae*
:   fs-uae configuration of the intro.

*/usr/share/nitte-by-passion/DH1.zip*
:   Hard disk with the intro, mounted as DH1:.

*~/.local/share/games/fs-uae/WHDSaves/*
:   Directory mounted as WHDSaves: on the emulated Amiga.

# BUGS
No known bugs.

# SEE ALSO
**fs-uae**(1)

Pouët page: <https://www.pouet.net/prod.php?which=9269>

# AUTHORS
Nitte was made by Passion.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
