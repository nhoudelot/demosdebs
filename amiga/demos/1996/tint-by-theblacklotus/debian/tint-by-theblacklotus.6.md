% tint-by-theblacklotus(6) Version 1.1+4 | Games Manual
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,The Black Lotus
% 2026-12-07

# NAME
tint-by-theblacklotus - launcher for the Amiga demo Tint by The Black Lotus

# SYNOPSIS
**tint-by-theblacklotus** [**\--fullscreen** | **\--window** | **\--help** | **\--version**]

# DESCRIPTION
**Tint** is a demo for Amiga AGA released by The Black Lotus in April
1996 at The Gathering, where it won the Amiga demo competition. Graphics
by Facet and Louie500. This version includes the A4000/040 fix and the
extended end part music.

**tint-by-theblacklotus** starts the demo with **fs-uae**(1). The emulated
machine is an Amiga 4000/040 with 8 MiB of fast memory, booted with the
free AROS ROM from the **amiga-kickstartaros** package: no Commodore
Kickstart is needed. The boot disk is the WHDLoad hard disk image of the
**amiga-whdloadharddisk** package. The demo is run by the WHDLoad install
made by Psygore (version 1.1), from a second, read-only hard disk
(*DH1.zip*). When the demo is quit, fs-uae is closed.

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
:   Quit the demo (WHDLoad QuitKey), then fs-uae.

**F12**
:   Open the fs-uae menu.

**Alt+Enter**
:   Toggle between fullscreen and window mode.

**F12+G**
:   Release the mouse.

# FILES
*/usr/share/tint-by-theblacklotus/tint-by-theblacklotus.fs-uae*
:   fs-uae configuration of the demo.

*/usr/share/tint-by-theblacklotus/DH1.zip*
:   Hard disk with the demo and its WHDLoad install, mounted as DH1:.

*~/.local/share/games/fs-uae/WHDSaves/*
:   Directory mounted as WHDSaves: on the emulated Amiga.

# BUGS
No known bugs.

# SEE ALSO
**fs-uae**(1)

Pouët page: <https://www.pouet.net/prod.php?which=701>

# AUTHORS
Tint was made by The Black Lotus. The WHDLoad install was made by
Psygore.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
