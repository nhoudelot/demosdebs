% harmagedon-by-infect-amiga-whd(6) Version 1.01 | Games Manual
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Infect
% 2026-12-07

# NAME
harmagedon-by-infect-amiga-whd - launcher for the Amiga demo Harmagedon by Infect

# SYNOPSIS
**harmagedon-by-infect-amiga-whd** [**\--fullscreen** | **\--window** | **\--help** | **\--version**]

# DESCRIPTION
**Harmagedon** is a demo for Amiga AGA released by Infect at The Party
1993, where it ranked 5th in the Amiga demo competition.

**harmagedon-by-infect-amiga-whd** starts the demo with **fs-uae**(1).
The emulated machine is an Amiga 4000/040 with 4 MiB of fast memory,
booted with the free AROS ROM from the **amiga-kickstartaros** package:
no Commodore Kickstart is needed. The boot disk is the WHDLoad hard disk
image of the **amiga-whdloadharddisk** package. The demo is run by
WHDLoad, with the install made by StingRay (version 1.01): its files are
extracted from *DH1.zip* into */tmp/harmagedon-by-infect-amiga-whd/*,
mounted as DH1:, and removed when fs-uae exits. When the demo is quit,
fs-uae is closed.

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
*/usr/share/harmagedon-by-infect-amiga-whd/harmagedon-by-infect-amiga-whd.fs-uae*
:   fs-uae configuration of the demo.

*/usr/share/harmagedon-by-infect-amiga-whd/DH1.zip*
:   WHDLoad install of the demo.

*/tmp/harmagedon-by-infect-amiga-whd/*
:   Temporary copy of DH1.zip, mounted as DH1: while the demo runs.

*~/.local/share/games/fs-uae/WHDSaves/*
:   Directory mounted as WHDSaves: on the emulated Amiga.

# BUGS
No known bugs.

# SEE ALSO
**fs-uae**(1)

Pouët page: <https://www.pouet.net/prod.php?which=12435>

# AUTHORS
Harmagedon was made by Infect.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
