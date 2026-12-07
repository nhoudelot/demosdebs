% love-by-virtualdreamsfairlight(6) Version 1.0+5 | Games Manual
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Virtual Dreams and Fairlight
% 2026-12-07

# NAME
love-by-virtualdreamsfairlight - launcher for the Amiga demo Love by Virtual Dreams and Fairlight

# SYNOPSIS
**love-by-virtualdreamsfairlight** [**\--fullscreen** | **\--window** | **\--help** | **\--version**]

# DESCRIPTION
**Love** is a demo for Amiga AGA released by Virtual Dreams and Fairlight
in June 1994 at the South Sealand Party, where it won the Amiga demo
competition. Code by Skull, graphics by Sulevi, music by Jogeir.

**love-by-virtualdreamsfairlight** starts the demo with **fs-uae**(1).
The emulated machine is an Amiga 1200 with a 68020 and 4 MiB of fast
memory, booted with the free AROS ROM from the **amiga-kickstartaros**
package: no Commodore Kickstart is needed. The boot disk is the WHDLoad
hard disk image of the **amiga-whdloadharddisk** package. The demo is
run by the WHDLoad install made by Mr.Larmer and Wepl (version 1.0),
from a second, read-only hard disk (*DH1.zip*). When the demo is quit,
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
:   Quit the demo (WHDLoad QuitKey), then fs-uae.

**F12**
:   Open the fs-uae menu.

**Alt+Enter**
:   Toggle between fullscreen and window mode.

**F12+G**
:   Release the mouse.

# FILES
*/usr/share/love-by-virtualdreamsfairlight/love-by-virtualdreamsfairlight.fs-uae*
:   fs-uae configuration of the demo.

*/usr/share/love-by-virtualdreamsfairlight/DH1.zip*
:   Hard disk with the demo and its WHDLoad install, mounted as DH1:.

*~/.local/share/games/fs-uae/WHDSaves/*
:   Directory mounted as WHDSaves: on the emulated Amiga.

# BUGS
No known bugs.

# SEE ALSO
**fs-uae**(1)

Pouët page: <https://www.pouet.net/prod.php?which=409>

# AUTHORS
Love was made by Virtual Dreams and Fairlight. The WHDLoad install was
made by Mr.Larmer and Wepl.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
