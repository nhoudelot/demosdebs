% mindexpanding-by-melondezign(6) Version 1.0+6 | Games Manual
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Melon Dezign
% 2026-12-06

# NAME
mindexpanding-by-melondezign - launcher for the Amiga intro Mind Expanding by Melon Dezign

# SYNOPSIS
**mindexpanding-by-melondezign** [**\--fullscreen** | **\--window** | **\--help** | **\--version**]

# DESCRIPTION
**Mind Expanding** is an intro for Amiga by Melon Dezign, ranked 22nd
in the Amiga demo competition at The Party 1993. It was made by
Schmoovy-Schmoov and Walt, who also adapted "I'm a Man" by the Spencer
Davis Group for the music.

**mindexpanding-by-melondezign** starts the intro with **fs-uae**(1).
The emulated machine is an Amiga 1200 with 4 MiB of fast memory, booted
with the free AROS ROM from the **amiga-kickstartaros** package: no
Commodore Kickstart is needed. The boot disk is the WHDLoad hard disk
image of the **amiga-whdloadharddisk** package, and the intro is read
from a second, read-only hard disk (*DH1.zip*). When the intro exits,
fs-uae is closed.

The intro starts with a text screen: press the left mouse button to go
on.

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
**Left mouse button**
:   Leave the first text screen.

**F12**
:   Open the fs-uae menu.

**Alt+Enter**
:   Toggle between fullscreen and window mode.

**F12+G**
:   Release the mouse.

# FILES
*/usr/share/mindexpanding-by-melondezign/mindexpanding-by-melondezign.fs-uae*
:   fs-uae configuration of the intro.

*/usr/share/mindexpanding-by-melondezign/DH1.zip*
:   Hard disk with the intro, mounted as DH1:.

*~/.local/share/games/fs-uae/WHDSaves/*
:   Directory mounted as WHDSaves: on the emulated Amiga.

# BUGS
No known bugs.

# SEE ALSO
**fs-uae**(1)

Pouët page: <https://www.pouet.net/prod.php?which=4433>

# AUTHORS
Mind Expanding was made by Melon Dezign.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
