% darkroom-by-stellar(6) Version 1.0+6 | Games Manual
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Stellar
% 2026-12-06

# NAME
darkroom-by-stellar - launcher for the Amiga intro Darkroom by Stellar

# SYNOPSIS
**darkroom-by-stellar** [**\--fullscreen** | **\--window** | **\--help** | **\--version**]

# DESCRIPTION
**Darkroom** is a 40k intro for Amiga OCS/ECS by Stellar, ranked 3rd in
the Amiga 40k intro competition at Assembly 1994, with code by Dweezil
and music by Strobo.

**darkroom-by-stellar** starts the intro with **fs-uae**(1). The
emulated machine is an Amiga 4000 with a 68040 and 4 MiB of fast memory,
booted with the free AROS ROM from the **amiga-kickstartaros** package:
no Commodore Kickstart is needed. The boot disk is the WHDLoad hard disk
image of the **amiga-whdloadharddisk** package. The intro is read from a
second, read-only hard disk (*DH1.zip*) and started by WHDLoad, with the
install made by StingRay in 2015. When the intro exits, fs-uae is
closed.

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
**F10**
:   Quit the intro (WHDLoad quit key).

**F12**
:   Open the fs-uae menu.

**Alt+Enter**
:   Toggle between fullscreen and window mode.

**F12+G**
:   Release the mouse.

# FILES
*/usr/share/darkroom-by-stellar/darkroom-by-stellar.fs-uae*
:   fs-uae configuration of the intro.

*/usr/share/darkroom-by-stellar/DH1.zip*
:   Hard disk with the intro and its WHDLoad install, mounted as DH1:.

*~/.local/share/whdload/*
:   Optional directory mounted as L: on the emulated Amiga.

*~/.local/share/games/fs-uae/WHDSaves/*
:   Directory mounted as WHDSaves: on the emulated Amiga.

*/usr/share/doc/darkroom-by-stellar/ReadMe*
:   ReadMe of the WHDLoad install.

# BUGS
No known bugs.

# SEE ALSO
**fs-uae**(1)

Pouët page: <https://www.pouet.net/prod.php?which=3452>

# AUTHORS
Darkroom was made by Stellar. The WHDLoad install was made by StingRay.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
