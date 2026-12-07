% fullmoon-by-virtualdreamsandfairlight(6) Version 1.0+5 | Games Manual
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Virtual Dreams and Fairlight
% 2026-12-07

# NAME
fullmoon-by-virtualdreamsandfairlight - launcher for the Amiga demo Fullmoon by Virtual Dreams and Fairlight

# SYNOPSIS
**fullmoon-by-virtualdreamsandfairlight** [**\--fullscreen** | **\--window** | **\--help** | **\--version**]

# DESCRIPTION
**Fullmoon** is a demo for Amiga AGA released by Virtual Dreams and
Fairlight at The Party 1993, where it ranked 2nd in the Amiga demo
competition. Code by Skull, graphics by Sulevi, music by AEB and Jogeir.

**fullmoon-by-virtualdreamsandfairlight** starts the demo with
**fs-uae**(1). The emulated machine is an Amiga 4000/040 with 64 MiB of
Zorro III memory, booted with the free AROS ROM from the
**amiga-kickstartaros** package: no Commodore Kickstart is needed. The
boot disk is the WHDLoad hard disk image of the **amiga-whdloadharddisk**
package. The demo is run by WHDLoad, with the install made by Mr.Larmer
(version 1.0), from a second, read-only hard disk (*DH1.zip*). When the
demo is quit, fs-uae is closed.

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
*/usr/share/fullmoon-by-virtualdreamsandfairlight/fullmoon-by-virtualdreamsandfairlight.fs-uae*
:   fs-uae configuration of the demo.

*/usr/share/fullmoon-by-virtualdreamsandfairlight/DH1.zip*
:   WHDLoad install of the demo, mounted as DH1:.

*~/.local/share/games/fs-uae/WHDSaves/*
:   Directory mounted as WHDSaves: on the emulated Amiga.

# BUGS
No known bugs.

# SEE ALSO
**fs-uae**(1)

Pouët page: <https://www.pouet.net/prod.php?which=410>

# AUTHORS
Fullmoon was made by Virtual Dreams and Fairlight.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
