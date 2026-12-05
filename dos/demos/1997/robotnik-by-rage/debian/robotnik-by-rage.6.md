% robotnik-by-rage(6) Robotnik User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Rage
% 2026-12-05

# NAME
robotnik-by-rage - run the MS-DOS demo Robotnik by Rage in DOSBox-X

# SYNOPSIS
**robotnik-by-rage** [**\-\-window** | **\-\-fullscreen** | **\-\-debug** | **\-\-version** | **\-\-help**]

# DESCRIPTION
**Robotnik**, "punish your machine", is a demo for MS-DOS made by the
Swedish group Rage for The Gathering 1997, held in Hamar (Norway) from
26 to 31 March 1997, where it ranked 2nd in the PC demo competition. Its
3D parts use the vector engine of Digimatic, and its music is played by
the MIDAS Sound System.

Code: Moons, Digimatic, Nadir. Music: Fajser. Graphics: Foxx.

**robotnik-by-rage** starts the demo in DOSBox-X, with an emulated
Gravis UltraSound at port 240h and the CPU speed set to the maximum.
Under DOSBox-X, the MIDAS Sound System usually cannot synchronize to
the display refresh, and the demo waits for a key after a warning: the
launcher presses Space with the **AUTOTYPE** command of DOSBox-X.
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
:   Start DOSBox-X on the drive of the demo, without running it. Type
    **ROBOTNIK** to start it, or **ROBOTNIK /h** to list its own
    options (**/i** for the intro only, **/d** for the demo only,
    **/s**_n_ to start at the position _n_, **/m** for the MIDAS sound
    setup).

**\-\-version**
:   Display the launcher name and the copyright information, then exit.

**\-\-help**
:   Display help for the command and exit.

# FILES
*/usr/share/robotnik-by-rage/ROBOTNIK.EXE*
:   The MS-DOS executable of the demo, with its data and the DOS/32A
    extender.

*/usr/share/robotnik-by-rage/robotnik-by-rage.conf*
:   The DOSBox-X configuration used by the launcher.

*/usr/share/doc/robotnik-by-rage/ROBOTNIK.NFO*
:   The text released with the demo, with the credits of each part.

# INFOS
https://www.pouet.net/prod.php?which=81

# BUGS
No known bugs.

# SEE ALSO
**dosbox-x**(1)

# AUTHORS
The demo was made by Rage. This product uses DOS/32 Advanced DOS
Extender technology.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
