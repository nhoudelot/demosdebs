% s-by-skarla(6) Version 1.0+6 | Games Manual
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Skarla
% 2026-12-06

# NAME
s-by-skarla - launcher for the Amiga intro S by Skarla

# SYNOPSIS
**s-by-skarla** [**\--fullscreen** | **\--window** | **\--help** | **\--version**]

# DESCRIPTION
**S** is a 40k intro for Amiga AGA by Skarla, ranked 17th in the Amiga
40k intro competition at The Party 1994, with code by Jamie and
Scarface, graphics by Norm, music by Marvin and objects by Horus.

**s-by-skarla** starts the intro with **fs-uae**(1). The emulated
machine is an Amiga 1200 with 4 MiB of fast memory, booted with the free
AROS ROM from the **amiga-kickstartaros** package: no Commodore
Kickstart is needed. The boot disk is the WHDLoad hard disk image of the
**amiga-whdloadharddisk** package. The intro is read from a second,
read-only hard disk (*DH1.zip*) and started by WHDLoad, with the install
made by Psygore in 2011. When the intro exits, fs-uae is closed.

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
**F10**
:   Quit the intro (WHDLoad quit key).

**F12**
:   Open the fs-uae menu.

**Alt+Enter**
:   Toggle between fullscreen and window mode.

**F12+G**
:   Release the mouse.

# FILES
*/usr/share/s-by-skarla/s-by-skarla.fs-uae*
:   fs-uae configuration of the intro.

*/usr/share/s-by-skarla/DH1.zip*
:   Hard disk with the intro and its WHDLoad install, mounted as DH1:.

*~/.local/share/whdload/*
:   Optional directory mounted as L: on the emulated Amiga.

*~/.local/share/games/fs-uae/WHDSaves/*
:   Directory mounted as WHDSaves: on the emulated Amiga.

*/usr/share/doc/s-by-skarla/ReadMe*
:   ReadMe of the WHDLoad install.

# BUGS
No known bugs.

# SEE ALSO
**fs-uae**(1)

Pouët page: <https://www.pouet.net/prod.php?which=7852>

# AUTHORS
S was made by Skarla. The WHDLoad install was made by Psygore.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
