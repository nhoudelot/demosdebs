% secretultradry-by-broncs(6) Secret Ultra Dry User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Broncs
% 2026-12-06

# NAME
secretultradry-by-broncs - run the MS-DOS demo Secret Ultra Dry by Broncs in DOSBox-X

# SYNOPSIS
**secretultradry-by-broncs** [**\-\-window** | **\-\-fullscreen** | **\-\-debug** | **\-\-version** | **\-\-help**]

# DESCRIPTION
**Secret Ultra Dry** is a demo for MS-DOS made by the Czech group
Broncs, a parody of deodorant advertisements, ranked 3rd in the PC demo
competition of Demobit 2000. It runs on the Sagvan32b demo engine by
ReDox, in VESA 2.0 high color, and its music is played by MIDAS on a
Gravis UltraSound or a Sound Blaster.

Credits (FILE_ID.DIZ): d.ment, redoks, hellboy (graphics), pherda
(music).

**secretultradry-by-broncs** starts the demo in DOSBox-X, with an
emulated Gravis UltraSound, 64 MB of memory and the CPU speed set to
the maximum. MIDAS detects the Gravis UltraSound by itself. DOSBox-X
quits at the end of the demo, after about three minutes.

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
    **SUD** to start it.

**\-\-version**
:   Display the launcher name and the copyright information, then exit.

**\-\-help**
:   Display help for the command and exit.

# FILES
*/usr/share/secretultradry-by-broncs/SUD.EXE*, */usr/share/secretultradry-by-broncs/CWSDPMI.EXE*
:   The MS-DOS executable of the demo (DJGPP) and its DPMI host.

*/usr/share/secretultradry-by-broncs/SUD.DAT*, */usr/share/secretultradry-by-broncs/SUD.PLG*, */usr/share/secretultradry-by-broncs/SUD.XM*
:   The data, the script and the music of the demo.

*/usr/share/secretultradry-by-broncs/secretultradry-by-broncs.conf*
:   The DOSBox-X configuration used by the launcher.

# INFOS
https://www.pouet.net/prod.php?which=895

# BUGS
No known bugs.

# SEE ALSO
**dosbox-x**(1)

# AUTHORS
The demo was made by Broncs.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
