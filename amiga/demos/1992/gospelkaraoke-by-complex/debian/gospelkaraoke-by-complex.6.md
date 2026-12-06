% gospelkaraoke-by-complex(6) Version 1.0+6 | Games Manual
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Complex
% 2026-12-06

# NAME
gospelkaraoke-by-complex - launcher for the Amiga demo Gospel Karaoke by Complex

# SYNOPSIS
**gospelkaraoke-by-complex** [**\--fullscreen** | **\--window** | **\--help** | **\--version**]

# DESCRIPTION
**Gospel Karaoke** is a demo for Amiga OCS/ECS released by the Finnish
group Complex in June 1992, with music by Der HM, code by Saviour, logo
by Tomcat, cross by Cockatrice and fonts by Jugi.

**gospelkaraoke-by-complex** starts the demo with **fs-uae**(1). The
emulated machine is an Amiga 1200 with 4 MiB of fast memory, booted with
the free AROS ROM from the **amiga-kickstartaros** package: no Commodore
Kickstart is needed. The boot disk is the WHDLoad hard disk image of the
**amiga-whdloadharddisk** package, and the demo is read from a second,
read-only hard disk (*DH1.zip*). When the demo exits, fs-uae is closed.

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
**Right mouse button**
:   Switch to the karaoke mode (according to the scroll text, which
    also mentions secret modes).

**F12**
:   Open the fs-uae menu.

**Alt+Enter**
:   Toggle between fullscreen and window mode.

**F12+G**
:   Release the mouse.

# FILES
*/usr/share/gospelkaraoke-by-complex/gospelkaraoke-by-complex.fs-uae*
:   fs-uae configuration of the demo.

*/usr/share/gospelkaraoke-by-complex/DH1.zip*
:   Hard disk with the demo, mounted as DH1:.

*~/.local/share/games/fs-uae/WHDSaves/*
:   Directory mounted as WHDSaves: on the emulated Amiga.

# BUGS
No known bugs.

# SEE ALSO
**fs-uae**(1)

Pouët page: <https://www.pouet.net/prod.php?which=5371>

# AUTHORS
Gospel Karaoke was made by Complex.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
