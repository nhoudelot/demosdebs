% horison4k-by-nocturnal(6) Horison 4k User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Nocturnal
% 2026-12-04

# NAME
horison4k-by-nocturnal - run the MS-DOS intro Horison 4k by Nocturnal in DOSBox-X

# SYNOPSIS
**horison4k-by-nocturnal** [**\-\-window** | **\-\-fullscreen** | **\-\-debug** | **\-\-version** | **\-\-help**]

# DESCRIPTION
**Horison 4k** is a silent 4k intro for MS-DOS made by Zien of the
Norwegian group Nocturnal. It missed the deadline of the 4k intro
competition of The Gathering 1999, and ranked 11th in the PC demo
competition (without 3D acceleration) instead. It moves over a textured
floor in a VESA 2.0 mode of 320x200 in 32 bits. The texture code comes
from "Spark of Hope" by Khamoon/Tube27.

**horison4k-by-nocturnal** starts the intro in DOSBox-X, with the
normal CPU core at the maximum speed (the dynamic core does not run
it). DOSBox-X quits at the end of the intro.

DOSBox-X starts in full screen, without its menu bar. **F12+F**
toggles full screen and **Ctrl+F9** quits.

# OPTIONS
Only one option can be given.

**\-\-window**
:   Start the intro in a window.

**\-\-fullscreen**
:   Start the intro in full screen (the default).

**\-\-debug**
:   Start DOSBox-X on the drive of the intro, without running it. Type
    **HORISON** to start it, or **HORIFAKE** for the slower version in
    a fake mode of 640x480 in 256 colours.

**\-\-version**
:   Display the launcher name and the copyright information, then exit.

**\-\-help**
:   Display help for the command and exit.

# FILES
*/usr/share/horison4k-by-nocturnal/HORISON.COM*
:   The MS-DOS executable of the intro.

*/usr/share/horison4k-by-nocturnal/HORIFAKE.COM*
:   The version of the intro in a fake mode, for video cards without the
    320x200 mode in 32 bits.

*/usr/share/horison4k-by-nocturnal/horison4k-by-nocturnal.conf*
:   The DOSBox-X configuration used by the launcher.

*/usr/share/doc/horison4k-by-nocturnal/README.TXT*, */usr/share/doc/horison4k-by-nocturnal/CREW.TXT*
:   The texts released with the intro.

*/usr/share/doc/horison4k-by-nocturnal/HORISRC.ZIP*
:   The assembly source code of the intro, for Borland TASM 4.0.

# INFOS
https://www.pouet.net/prod.php?which=17400

# BUGS
No known bugs.

# SEE ALSO
**dosbox-x**(1)

# AUTHORS
The intro was made by Zien/Nocturnal (Tom Robert Bryntesen).

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
