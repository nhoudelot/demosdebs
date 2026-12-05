% dxproject-by-realtech(6) DX Project User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Realtech
% 2026-12-04

# NAME
dxproject-by-realtech - run the MS-DOS demo DX Project by Realtech in DOSBox-X

# SYNOPSIS
**dxproject-by-realtech** [**\-\-window** | **\-\-fullscreen** | **\-\-debug** | **\-\-version** | **\-\-help**]

# DESCRIPTION
**DX Project** is a demo for MS-DOS made by the French group Realtech,
ranked 3rd in the PC demo competition of Assembly 1995. It runs in Super
VGA 640x480, with music in Dolby Surround played by the MCP/AMP sound
system of Otto Chrons.

Code and design: Execom. Graphics: Guen. Music and 3D graphics:
Toalnkor. Music: Fairnight.

**dxproject-by-realtech** starts the demo in DOSBox-X, with an emulated
Gravis UltraSound and the CPU speed set to the maximum. The demo first
shows a setup screen used with the mouse: click **START DEMO**. The demo
then measures the speed of the video card (Realstone).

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
    **DX** to start it.

**\-\-version**
:   Display the launcher name and the copyright information, then exit.

**\-\-help**
:   Display help for the command and exit.

# FILES
*/usr/share/dxproject-by-realtech/DX.EXE*
:   The MS-DOS executable of the demo.

*/usr/share/dxproject-by-realtech/dxproject-by-realtech.conf*
:   The DOSBox-X configuration used by the launcher.

*/usr/share/doc/dxproject-by-realtech/DX.NFO*
:   The text released with the demo.

# INFOS
https://www.pouet.net/prod.php?which=955

# BUGS
The setup screen needs the mouse: the launcher cannot start the demo by
itself. The keys Up then Enter also start the speed test, but its result
screen then waits for the mouse.

# SEE ALSO
**dosbox-x**(1)

# AUTHORS
The demo was made by Realtech.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
