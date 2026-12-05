% codliveroild-by-damones(6) Cod Liver Oil User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Damones
% 2026-12-05

# NAME
codliveroild-by-damones - run the MS-DOS demo Cod Liver Oil by Damones in DOSBox-X

# SYNOPSIS
**codliveroild-by-damones** [**\-\-window** | **\-\-fullscreen** | **\-\-debug** | **\-\-version** | **\-\-help**]

# DESCRIPTION
**Cod Liver Oil** is a demo for MS-DOS made by the Finnish group Damones
for the non-accelerated PC demo competition of Assembly 1999, where it
ranked 2nd. Its name comes from the soundtrack. The music is played by
MIDAS on a Gravis UltraSound or a Sound Blaster.

Programming: Kaarlo, Karva. Soundtrack: Krisse. Design and project
management: Kakka. Also: K4.

**codliveroild-by-damones** starts the demo in DOSBox-X, with an
emulated Gravis UltraSound, 24 MB of memory and the CPU speed set to the
maximum. DOSBox-X quits at the end of the demo.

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
    **KUHA** to start it.

**\-\-version**
:   Display the launcher name and the copyright information, then exit.

**\-\-help**
:   Display help for the command and exit.

# FILES
*/usr/share/codliveroild-by-damones/KUHA.EXE*
:   The MS-DOS executable of the demo, with its 3D scenes (*\*.3DS*) and
    its music (*FISHLIME.XM*).

*/usr/share/codliveroild-by-damones/codliveroild-by-damones.conf*
:   The DOSBox-X configuration used by the launcher.

# INFOS
https://www.pouet.net/prod.php?which=2416

# BUGS
No known bugs.

# SEE ALSO
**dosbox-x**(1)

# AUTHORS
The demo was made by Damones.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
