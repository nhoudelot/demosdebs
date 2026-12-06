% lethalexit-by-digital-disk(6) Version 1.0+5 | Games Manual
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Digital
% 2026-12-06

# NAME
lethalexit-by-digital-disk - launcher for the Amiga demo Lethal Exit by Digital

# SYNOPSIS
**lethalexit-by-digital-disk** [**\--fullscreen** | **\--window** | **\--help** | **\--version**]

# DESCRIPTION
**Lethal Exit** is a trackmo for Amiga OCS/ECS made by the French section
of Digital for The Party 1992 in Aars (Denmark), where it took the 9th
place of the Amiga demo competition. Code by Gengis, music by Reverse,
graphics by Azi, Twinage and SPH.

**lethalexit-by-digital-disk** starts the demo with **fs-uae**(1). The
emulated machine is an Amiga 500+, booted with the free AROS ROM from the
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

According to the scroll text, the hidden part is shown by pressing both
mouse buttons, the joystick fire button and pushing the joystick up.

# FILES
*/usr/share/lethalexit-by-digital-disk/lethalexit-by-digital-disk.fs-uae*
:   fs-uae configuration of the demo.

*/usr/share/lethalexit-by-digital-disk/lethalexit-by-digital-disk.adz*
:   Floppy disk image of the demo (gzip-compressed ADF).

# BUGS
No known bugs.

# SEE ALSO
**fs-uae**(1)

Pouët page: <https://www.pouet.net/prod.php?which=3226>

# AUTHORS
Lethal Exit was made by Digital.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
