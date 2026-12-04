% falco-by-cryogen(6) Falco - The Space Rider User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Cryogen
% 2026-12-04

# NAME
falco-by-cryogen - run the MS-DOS intro Falco - The Space Rider by Cryogen in DOSBox-X

# SYNOPSIS
**falco-by-cryogen** [**\-\-window** | **\-\-fullscreen** | **\-\-debug** | **\-\-version** | **\-\-help**]

# DESCRIPTION
**Falco - The Space Rider** is a 64k intro for MS-DOS made by the
Polish group Cryogen. It ranked 9th in the PC 64k intro competition of
Mekka & Symposium 2000. It needs a VESA 2.0 graphics card, and a Gravis
UltraSound for the music.

**falco-by-cryogen** starts the intro in DOSBox-X, with an emulated
Gravis UltraSound and the CPU speed set to the maximum. DOSBox-X quits
at the end of the intro.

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
    **FALCO** to start it.

**\-\-version**
:   Display the launcher name and the copyright information, then exit.

**\-\-help**
:   Display help for the command and exit.

# FILES
*/usr/share/falco-by-cryogen/FALCO.EXE*
:   The MS-DOS executable of the intro.

*/usr/share/falco-by-cryogen/falco-by-cryogen.conf*
:   The DOSBox-X configuration used by the launcher.

*/usr/share/doc/falco-by-cryogen/!READ.ME*
:   The text released with the intro.

*/usr/share/doc/falco-by-cryogen/CRYOGEN.NFO*
:   The presentation of the group Cryogen.

# INFOS
https://www.pouet.net/prod.php?which=1771

# BUGS
The Windows 95/98 version for the Sound Blaster, included in the
original archive, is not installed: it cannot run in DOSBox-X.

# SEE ALSO
**dosbox-x**(1)

# AUTHORS
The intro was made by Cryogen.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
