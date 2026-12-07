% technologicaldeath-by-madelks-disk(6) Version 1.0+4 | Games Manual
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Mad Elks
% 2026-12-07

# NAME
technologicaldeath-by-madelks-disk - launcher for the Amiga demo Technological Death by Mad Elks

# SYNOPSIS
**technologicaldeath-by-madelks-disk** [**\--fullscreen** | **\--window** | **\--help** | **\--version**]

# DESCRIPTION
**Technological Death** is a demo for Amiga OCS/ECS released by Mad Elks
at Mountain Congress 1993, where it won the Amiga demo competition. Code
by Mr. Dak and Valdi, graphics by Fly and Fli, music by XTD.

**technologicaldeath-by-madelks-disk** starts the demo with
**fs-uae**(1). The emulated machine is an Amiga 500+, booted with the
free AROS ROM from the **amiga-kickstartaros** package: no Commodore
Kickstart is needed. The demo boots from its floppy disk image in drive
DF0:. It does not close fs-uae at the end: quit fs-uae from its menu
(**F12**) or by closing its window.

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
*/usr/share/technologicaldeath-by-madelks-disk/technologicaldeath-by-madelks-disk.fs-uae*
:   fs-uae configuration of the demo.

*/usr/share/technologicaldeath-by-madelks-disk/technologicaldeath-by-madelks-disk.adz*
:   Floppy disk image of the demo (gzip-compressed ADF).

# BUGS
No known bugs.

# SEE ALSO
**fs-uae**(1)

Pouët page: <https://www.pouet.net/prod.php?which=2955>

# AUTHORS
Technological Death was made by Mad Elks.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
