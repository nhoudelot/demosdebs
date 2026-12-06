% censurationii-by-therapy(6) Version 1.0+5 | Games Manual
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Therapy
% 2026-12-06

# NAME
censurationii-by-therapy - launcher for the Amiga intro Censuration II by Therapy

# SYNOPSIS
**censurationii-by-therapy** [**\--fullscreen** | **\--window** | **\--help** | **\--version**]

# DESCRIPTION
**Censuration II** is a 40k intro for Amiga AGA by Therapy, ranked 23rd
in the Amiga 40k intro competition at The Party 1994, with code by Ray.

**censurationii-by-therapy** starts the intro with **fs-uae**(1). The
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
*/usr/share/censurationii-by-therapy/censurationii-by-therapy.fs-uae*
:   fs-uae configuration of the intro.

*/usr/share/censurationii-by-therapy/DH1.zip*
:   Hard disk with the intro, mounted as DH1:.

*~/.local/share/games/fs-uae/WHDSaves/*
:   Directory mounted as WHDSaves: on the emulated Amiga.

# BUGS
No known bugs.

# SEE ALSO
**fs-uae**(1)

Pouët page: <https://www.pouet.net/prod.php?which=57969>

# AUTHORS
Censuration II was made by Therapy.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
