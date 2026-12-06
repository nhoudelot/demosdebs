% falling-by-realitybytes-amiga-whd(6) Version 1.0+1 | Games Manual
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Reality Bytes
% 2026-12-06

# NAME
falling-by-realitybytes-amiga-whd - launcher for the Amiga intro Falling by Reality Bytes

# SYNOPSIS
**falling-by-realitybytes-amiga-whd** [**\--fullscreen** | **\--window** | **\--help** | **\--version**]

# DESCRIPTION
**Falling** is a 64k intro for Amiga AGA released by Reality Bytes at
Icing 1999, where it won the combined 64k compo. Code by Nemonic,
graphics by Stealth, music by Phlow, and the Falling logo by Sharque.

**falling-by-realitybytes-amiga-whd** starts the intro with
**fs-uae**(1). The emulated machine is an Amiga 4000/040 with 4 MiB of
fast memory (the intro needs a 68030 with FPU, the AGA chipset and 4 MB
of memory), booted with the free AROS ROM from the
**amiga-kickstartaros** package: no Commodore Kickstart is needed. The
boot disk is the WHDLoad hard disk image of the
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
*/usr/share/falling-by-realitybytes-amiga-whd/falling-by-realitybytes-amiga-whd.fs-uae*
:   fs-uae configuration of the intro.

*/usr/share/falling-by-realitybytes-amiga-whd/DH1.zip*
:   Hard disk with the intro, mounted as DH1:.

*~/.local/share/games/fs-uae/WHDSaves/*
:   Directory mounted as WHDSaves: on the emulated Amiga.

# BUGS
No known bugs.

# SEE ALSO
**fs-uae**(1)

Pouët page: <https://www.pouet.net/prod.php?which=3932>

# AUTHORS
Falling was made by Reality Bytes.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
