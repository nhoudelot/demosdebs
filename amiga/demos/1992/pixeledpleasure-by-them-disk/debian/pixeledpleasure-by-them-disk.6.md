% pixeledpleasure-by-them-disk(6) Version 1.0+5 | Games Manual
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Them
% 2026-12-06

# NAME
pixeledpleasure-by-them-disk - launcher for the Amiga demo Pixeled Pleasures by Them

# SYNOPSIS
**pixeledpleasure-by-them-disk** [**\--fullscreen** | **\--window** | **\--help** | **\--version**]

# DESCRIPTION
**Pixeled Pleasures** is a trackmo for Amiga OCS/ECS released by Them in
May 1991.

**pixeledpleasure-by-them-disk** starts the demo with **fs-uae**(1). The
emulated machine is an Amiga 500 (512 KiB of chip memory and 512 KiB of
slow memory), booted with the free AROS ROM from the
**amiga-kickstartaros** package: no Commodore Kickstart is needed. The
demo boots from its original floppy disk image in drive DF0:. It does not
close fs-uae at the end: quit fs-uae from its menu (**F12**) or by
closing its window.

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
*/usr/share/pixeledpleasure-by-them-disk/pixeledpleasure-by-them-disk.fs-uae*
:   fs-uae configuration of the demo.

*/usr/share/pixeledpleasure-by-them-disk/pixeledpleasure-by-them-disk.adz*
:   Floppy disk image of the demo (gzip-compressed ADF).

# BUGS
The demo stays on a black screen on an emulated Amiga 500+ with the AROS
ROM, which is why an Amiga 500 is emulated.

# SEE ALSO
**fs-uae**(1)

Pouët page: <https://www.pouet.net/prod.php?which=83365>

# AUTHORS
Pixeled Pleasures was made by Them.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
