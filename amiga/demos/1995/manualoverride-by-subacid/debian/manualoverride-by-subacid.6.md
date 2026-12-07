% manualoverride-by-subacid(6) Version 1.0+4 | Games Manual
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Subacid
% 2026-12-07

# NAME
manualoverride-by-subacid - launcher for the Amiga demo Manual Override by Subacid

# SYNOPSIS
**manualoverride-by-subacid** [**\--fullscreen** | **\--window** | **\--help** | **\--version**]

# DESCRIPTION
**Manual Override** is a demo for Amiga AGA released by Subacid in April
1995, ranked 6th in the Amiga demo competition at The Gathering 1995.
Its music module, "metro", is signed by Lava.

**manualoverride-by-subacid** starts the demo with **fs-uae**(1). The
emulated machine is an Amiga 1200 with a 68020 and 4 MiB of fast memory,
booted with the free AROS ROM from the **amiga-kickstartaros** package:
no Commodore Kickstart is needed. The boot disk is the WHDLoad hard disk
image of the **amiga-whdloadharddisk** package, and the demo is read from
a second, read-only hard disk (*DH1.zip*). When the demo exits, fs-uae is
closed.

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
**F12**
:   Open the fs-uae menu.

**Alt+Enter**
:   Toggle between fullscreen and window mode.

**F12+G**
:   Release the mouse.

# FILES
*/usr/share/manualoverride-by-subacid/manualoverride-by-subacid.fs-uae*
:   fs-uae configuration of the demo.

*/usr/share/manualoverride-by-subacid/DH1.zip*
:   Hard disk with the demo, mounted as DH1:.

*~/.local/share/games/fs-uae/WHDSaves/*
:   Directory mounted as WHDSaves: on the emulated Amiga.

# BUGS
No known bugs.

# SEE ALSO
**fs-uae**(1)

Pouët page: <https://www.pouet.net/prod.php?which=14475>

# AUTHORS
Manual Override was made by Subacid.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
