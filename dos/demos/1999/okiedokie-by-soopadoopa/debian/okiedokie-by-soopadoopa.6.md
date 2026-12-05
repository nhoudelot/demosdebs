% okiedokie-by-soopadoopa(6) okiedokie User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Soopa Doopa
% 2026-12-05

# NAME
okiedokie-by-soopadoopa - run the MS-DOS demo okiedokie by Soopa Doopa in DOSBox-X

# SYNOPSIS
**okiedokie-by-soopadoopa** [**\-\-window** | **\-\-fullscreen** | **\-\-debug** | **\-\-version** | **\-\-help**]

# DESCRIPTION
**okiedokie** is a demo for MS-DOS made by the group Soopa Doopa,
ranked 4th in the PC demo competition of The Gathering 1999. The music
is played by MIDAS on a Gravis UltraSound or a Sound Blaster.

Code: craft and vipa. Design, graphics and 3D: thorsten. Graphics:
mads. Music: falcon. The full list of credits is at the end of the demo.

**okiedokie-by-soopadoopa** starts the demo in DOSBox-X, with an
emulated Gravis UltraSound, 24 MB of memory and the CPU speed set to the
maximum. At startup, the launcher confirms the sound setup of MIDAS
(Gravis UltraSound, port 240h, 16-bit stereo). DOSBox-X quits at the
end of the demo.

DOSBox-X starts in full screen, without its menu bar. **F12+F**
toggles full screen and **Ctrl+F9** quits.

# OPTIONS
Only one option can be given.

**\-\-window**
:   Start the demo in a window.

**\-\-fullscreen**
:   Start the demo in full screen (the default).

**\-\-debug**
:   Start DOSBox-X on the drive of the demo, without running it. Type
    **DEMO** to start it, with **-32**, **-24** or **-15** for a colour
    depth, or **-8** for a greyscale mode.

**\-\-version**
:   Display the launcher name and the copyright information, then exit.

**\-\-help**
:   Display help for the command and exit.

# FILES
*/usr/share/okiedokie-by-soopadoopa/DEMO.EXE*
:   The MS-DOS executable of the demo, with its data.

*/usr/share/okiedokie-by-soopadoopa/MLB_TOUR.XM*
:   The music of the demo.

*/usr/share/okiedokie-by-soopadoopa/okiedokie-by-soopadoopa.conf*
:   The DOSBox-X configuration used by the launcher.

*/usr/share/doc/okiedokie-by-soopadoopa/OKSOURCE.ZIP*
:   The source code of the demo (Watcom C 11.0, TASM, MIDAS).

# INFOS
https://www.pouet.net/prod.php?which=468

# BUGS
No known bugs.

# SEE ALSO
**dosbox-x**(1)

# AUTHORS
The demo was made by Soopa Doopa.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
