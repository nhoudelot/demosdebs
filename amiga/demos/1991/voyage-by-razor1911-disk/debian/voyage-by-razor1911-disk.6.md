% voyage-by-razor1911-disk(6) Version 1.0+6 | Games Manual
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Razor 1911
% 2026-12-06

# NAME
voyage-by-razor1911-disk - launcher for the Amiga demo Voyage by Razor 1911

# SYNOPSIS
**voyage-by-razor1911-disk** [**\--fullscreen** | **\--window** | **\--help** | **\--version**]

# DESCRIPTION
**Voyage** is a demo for Amiga OCS/ECS released by Razor 1911 in
December 1991, ranked 3rd in the Amiga demo competition of The Party
1991.

**voyage-by-razor1911-disk** starts the demo with **fs-uae**(1). The
emulated machine is an Amiga 500, booted with the free AROS ROM from the
**amiga-kickstartaros** package: no Commodore Kickstart is needed. The
demo boots from its disk image, inserted in the first floppy drive
(DF0:), and starts after about 20 seconds.

By default the demo runs in full screen. The demo does not close fs-uae
when it ends: quit fs-uae from its menu (**F12**) or close its window.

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
:   Open the fs-uae menu, which can also quit fs-uae.

**Alt+Enter**
:   Toggle between fullscreen and window mode.

**F12+G**
:   Release the mouse.

# FILES
*/usr/share/voyage-by-razor1911-disk/voyage-by-razor1911-disk.fs-uae*
:   fs-uae configuration of the demo.

*/usr/share/voyage-by-razor1911-disk/voyage-by-razor1911-disk.adz*
:   Disk image of the demo (gzip-compressed ADF).

# BUGS
No known bugs.

# SEE ALSO
**fs-uae**(1)

Pouët page: <https://www.pouet.net/prod.php?which=3521>

# AUTHORS
Voyage was made by Razor 1911.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
