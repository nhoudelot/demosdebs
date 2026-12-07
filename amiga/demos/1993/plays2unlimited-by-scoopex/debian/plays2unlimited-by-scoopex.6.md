% plays2unlimited-by-scoopex(6) Version 1.1a | Games Manual
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Scoopex
% 2026-12-07

# NAME
plays2unlimited-by-scoopex - launcher for the Amiga music disk Scoopex Plays 2 Unlimited

# SYNOPSIS
**plays2unlimited-by-scoopex** [**\--fullscreen** | **\--window** | **\--help** | **\--version**]

# DESCRIPTION
**Scoopex Plays 2 Unlimited** is a two-disk music disk for Amiga OCS/ECS
released by Scoopex at The Gathering 1993, made by Jaz and Decker.

**plays2unlimited-by-scoopex** starts the music disk with **fs-uae**(1).
The emulated machine is an Amiga 4000/040 with 4 MiB of fast memory,
booted with the free AROS ROM from the **amiga-kickstartaros** package:
no Commodore Kickstart is needed. The boot disk is the WHDLoad hard disk
image of the **amiga-whdloadharddisk** package. The music disk is run by
WHDLoad, with the install made by Mick (version 1.0) and StingRay
(version 1.1A): its files are extracted from *DH1.zip* into
*/tmp/plays2unlimited-by-scoopex/*, mounted as DH1:, and removed when
fs-uae exits. When the music disk is quit, fs-uae is closed.

By default the music disk runs in full screen.

# OPTIONS
**\--fullscreen**
:   Start the music disk in full screen. This is the default.

**\--window**
:   Start the music disk in a 720x576 window.

**\--help**
:   Display a short help message and exit.

**\--version**
:   Display version and author information and exit.

Only one option can be given.

# KEYS
**F10**
:   Quit the music disk (WHDLoad quit key), then fs-uae.

**F12**
:   Open the fs-uae menu.

**Alt+Enter**
:   Toggle between fullscreen and window mode.

**F12+G**
:   Release the mouse.

# FILES
*/usr/share/plays2unlimited-by-scoopex/plays2unlimited-by-scoopex.fs-uae*
:   fs-uae configuration of the music disk.

*/usr/share/plays2unlimited-by-scoopex/DH1.zip*
:   WHDLoad install of the music disk.

*/tmp/plays2unlimited-by-scoopex/*
:   Temporary copy of DH1.zip, mounted as DH1: while the music disk runs.

*~/.local/share/games/fs-uae/WHDSaves/*
:   Directory mounted as WHDSaves: on the emulated Amiga.

# BUGS
No known bugs.

# SEE ALSO
**fs-uae**(1)

Pouët page: <https://www.pouet.net/prod.php?which=21401>

# AUTHORS
Scoopex Plays 2 Unlimited was made by Scoopex.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
