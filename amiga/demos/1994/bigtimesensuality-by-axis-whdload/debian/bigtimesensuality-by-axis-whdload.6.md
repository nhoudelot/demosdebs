% bigtimesensuality-by-axis-whdload(6) Version 1.5 | Games Manual
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Axis
% 2026-12-07

# NAME
bigtimesensuality-by-axis-whdload - launcher for the Amiga demo Big Time Sensuality by Axis

# SYNOPSIS
**bigtimesensuality-by-axis-whdload** [**\--fullscreen** | **\--window** | **\--help** | **\--version**]

# DESCRIPTION
**Big Time Sensuality** is a two-disk demo for Amiga AGA released by Axis
in March 1994. Code by Anthony, graphics by Lowlife, music by h0l.

**bigtimesensuality-by-axis-whdload** starts the demo with **fs-uae**(1).
The emulated machine is an Amiga 1200 with 8 MiB of fast memory, booted
with the free AROS ROM from the **amiga-kickstartaros** package: no
Commodore Kickstart is needed. The boot disk is the WHDLoad hard disk
image of the **amiga-whdloadharddisk** package. The demo is run by the
WHDLoad install fixed by Graham/Oxyron and StingRay (version 1.5), with
the images of the two original disks. WHDLoad writes next to its slave,
so the launcher extracts *DH1.zip* into
*/tmp/bigtimesensuality-by-axis-whdload/* and removes it when fs-uae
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
:   Quit the demo (WHDLoad QuitKey), then fs-uae.

**F12**
:   Open the fs-uae menu.

**Alt+Enter**
:   Toggle between fullscreen and window mode.

**F12+G**
:   Release the mouse.

# FILES
*/usr/share/bigtimesensuality-by-axis-whdload/bigtimesensuality-by-axis-whdload.fs-uae*
:   fs-uae configuration of the demo.

*/usr/share/bigtimesensuality-by-axis-whdload/DH1.zip*
:   WHDLoad install and disk images, extracted at each start.

*/tmp/bigtimesensuality-by-axis-whdload/*
:   Extracted hard disk, mounted as DH1: while the demo runs.

*~/.local/share/games/fs-uae/WHDSaves/*
:   Directory mounted as WHDSaves: on the emulated Amiga.

# BUGS
No known bugs.

# SEE ALSO
**fs-uae**(1)

Pouët page: <https://www.pouet.net/prod.php?which=3449>

# AUTHORS
Big Time Sensuality was made by Axis. The WHDLoad install was fixed by
Graham/Oxyron and StingRay.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
