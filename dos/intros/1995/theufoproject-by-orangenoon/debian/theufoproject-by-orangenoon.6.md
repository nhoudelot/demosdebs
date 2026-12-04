% theufoproject-by-orangenoon(6) The UFO Project User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Orange and NoooN
% 2026-12-03

# NAME
theufoproject-by-orangenoon - run the MS-DOS demo The UFO Project by Orange and NoooN in DOSBox-X

# SYNOPSIS
**theufoproject-by-orangenoon** [**\-\-window** | **\-\-fullscreen** | **\-\-debug** | **\-\-version** | **\-\-help**]

# DESCRIPTION
**The UFO Project** is a production for MS-DOS released together by the
groups Orange and NoooN in December 1995. The music is played by the
LCA player 3.02 by Cedric Bermond, which supports the Gravis UltraSound
and the Sound Blaster.

**theufoproject-by-orangenoon** starts the demo in DOSBox-X, with an
emulated Gravis UltraSound and the CPU speed set to the maximum.
DOSBox-X quits at the end of the demo.

DOSBox-X starts in full screen, without its menu bar. **F12+F**
toggles full screen and **Ctrl+F9** quits.

# OPTIONS
Only one option can be given.

**\-\-window**
:   Start the demo in a window.

**\-\-fullscreen**
:   Start the demo in full screen (the default).

**\-\-debug**
:   Start DOSBox-X on the drive of the demo, without running it.

**\-\-version**
:   Display the launcher name and the copyright information, then exit.

**\-\-help**
:   Display help for the command and exit.

# FILES
*/usr/share/theufoproject-by-orangenoon/UFO.EXE*
:   The MS-DOS executable of the demo.

*/usr/share/theufoproject-by-orangenoon/UFO.UFO.init*
:   The data file of the demo, copied to
    *$XDG_RUNTIME_DIR/theufoproject-by-orangenoon/UFO.UFO* at startup.

*$XDG_RUNTIME_DIR/theufoproject-by-orangenoon/*
:   The working directory of the user mounted as drive X:, with links to
    the files of the demo, removed when DOSBox-X quits.

*/usr/share/theufoproject-by-orangenoon/theufoproject-by-orangenoon.conf*
:   The DOSBox-X configuration used by the launcher.

# INFOS
https://www.pouet.net/prod.php?which=2512

# BUGS
No known bugs.

# SEE ALSO
**dosbox-x**(1)

# AUTHORS
The demo was made by Orange and NoooN.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
