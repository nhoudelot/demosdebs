% arte-by-sanity-disk(6) Version 1.5 | Games Manual
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Sanity
% 2026-12-07

# NAME
arte-by-sanity-disk - launcher for the Amiga demo Arte by Sanity

# SYNOPSIS
**arte-by-sanity-disk** [**\--fullscreen** | **\--window** | **\--help** | **\--version**]

# DESCRIPTION
**Arte** is a demo for Amiga OCS/ECS released by Sanity at The Party
1993, where it ranked 3rd in the Amiga demo competition. Code by Chaos
and Mr. Pet, music by Moby.

**arte-by-sanity-disk** starts the demo with **fs-uae**(1). The emulated
machine is an Amiga 1200 with 4 MiB of fast memory, booted with the free
AROS ROM from the **amiga-kickstartaros** package: no Commodore
Kickstart is needed. The boot disk is the WHDLoad hard disk image of the
**amiga-whdloadharddisk** package. The demo is run by WHDLoad from the
image of its original disk, with the install made by Mr.Larmer and Wepl
(version 1.5): its files are extracted from *DH1.zip* into
*/tmp/arte-by-sanity-disk/*, mounted as DH1:, and removed when fs-uae
exits. When the demo is quit, fs-uae is closed.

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
*/usr/share/arte-by-sanity-disk/arte-by-sanity-disk.fs-uae*
:   fs-uae configuration of the demo.

*/usr/share/arte-by-sanity-disk/DH1.zip*
:   WHDLoad install of the demo, with the image of its original disk.

*/tmp/arte-by-sanity-disk/*
:   Temporary copy of DH1.zip, mounted as DH1: while the demo runs.

*~/.local/share/games/fs-uae/WHDSaves/*
:   Directory mounted as WHDSaves: on the emulated Amiga.

# BUGS
No known bugs.

# SEE ALSO
**fs-uae**(1)

Pouët page: <https://www.pouet.net/prod.php?which=1477>

# AUTHORS
Arte was made by Sanity.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
