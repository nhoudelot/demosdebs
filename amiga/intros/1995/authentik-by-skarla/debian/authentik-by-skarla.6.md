% authentik-by-skarla(6) Version 1.0+5 | Games Manual
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Skarla
% 2026-12-06

# NAME
authentik-by-skarla - launcher for the Amiga demo Authentik by Skarla

# SYNOPSIS
**authentik-by-skarla** [**\--fullscreen** | **\--window** | **\--help** | **\--version**]

# DESCRIPTION
**Authentik** is a demo for Amiga AGA released by Skarla at The Party
1995, where it was disqualified from the Amiga demo competition. Code by
Jamie and MajorX, graphics by Norm, music by Marvin and objects by Horus.

**authentik-by-skarla** starts the demo with **fs-uae**(1). The emulated
machine is an Amiga 4000/040 with 8 MiB of fast memory, booted with the
free AROS ROM from the **amiga-kickstartaros** package: no Commodore
Kickstart is needed. The boot disk is the WHDLoad hard disk image of the
**amiga-whdloadharddisk** package. The demo and its WHDLoad installer,
written by Psygore in 2002, are read from a second, read-only hard disk
(*DH1.zip*). When the demo exits, fs-uae is closed.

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
:   Quit the demo (WHDLoad quit key) and close fs-uae.

**F12**
:   Open the fs-uae menu.

**Alt+Enter**
:   Toggle between fullscreen and window mode.

**F12+G**
:   Release the mouse.

# FILES
*/usr/share/authentik-by-skarla/authentik-by-skarla.fs-uae*
:   fs-uae configuration of the demo.

*/usr/share/authentik-by-skarla/DH1.zip*
:   Hard disk with the demo and its WHDLoad installer, mounted as DH1:.

*~/.local/share/games/fs-uae/WHDSaves/*
:   Directory mounted as WHDSaves: on the emulated Amiga.

# BUGS
No known bugs.

# SEE ALSO
**fs-uae**(1)

Pouët page: <https://www.pouet.net/prod.php?which=3716>

# AUTHORS
Authentik was made by Skarla. The WHDLoad installer was written by
Psygore.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
