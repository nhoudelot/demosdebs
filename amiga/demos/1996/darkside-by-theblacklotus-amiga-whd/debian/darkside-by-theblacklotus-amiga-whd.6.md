% darkside-by-theblacklotus-amiga-whd(6) Version 1.0+4 | Games Manual
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,The Black Lotus
% 2026-12-07

# NAME
darkside-by-theblacklotus-amiga-whd - launcher for the Amiga demo Darkside by The Black Lotus

# SYNOPSIS
**darkside-by-theblacklotus-amiga-whd** [**\--fullscreen** | **\--window** | **\--help** | **\--version**]

# DESCRIPTION
**Darkside** is a demo for Amiga AGA released by The Black Lotus in June
1996 at Remedy, where it won the Amiga demo competition. Code by Noy,
Rubberduck and Offa, graphics by Facet, Danny and Tudor, music by Lizard.
This is the fixed version.

**darkside-by-theblacklotus-amiga-whd** starts the demo with
**fs-uae**(1). The emulated machine is an Amiga 4000/040 with 4 MiB of
fast memory, booted with the free AROS ROM from the
**amiga-kickstartaros** package: no Commodore Kickstart is needed. The
boot disk is the WHDLoad hard disk image of the **amiga-whdloadharddisk**
package. The demo is run by the WHDLoad install made by Psygore (version
1.0). The launcher extracts it into
*/tmp/darkside-by-theblacklotus-amiga-whd/*, mounted as DH1:, and removes
this directory when fs-uae exits. When the demo is quit, fs-uae is closed.

The demo is decrunched before it starts: the screen stays black for a few
seconds.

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
*/usr/share/darkside-by-theblacklotus-amiga-whd/darkside-by-theblacklotus-amiga-whd.fs-uae*
:   fs-uae configuration of the demo.

*/usr/share/darkside-by-theblacklotus-amiga-whd/DH1.zip*
:   Hard disk with the demo and its WHDLoad install, extracted at start.

*/tmp/darkside-by-theblacklotus-amiga-whd/*
:   Extracted hard disk, mounted as DH1:.

*~/.local/share/games/fs-uae/WHDSaves/*
:   Directory mounted as WHDSaves: on the emulated Amiga.

# BUGS
No known bugs.

# SEE ALSO
**fs-uae**(1)

Pouët page: <https://www.pouet.net/prod.php?which=3588>

# AUTHORS
Darkside was made by The Black Lotus. The WHDLoad install was made by
Psygore.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
