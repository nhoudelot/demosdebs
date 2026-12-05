% vividexperiment-by-doomsday(6) Vivid Experiment User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Doomsday
% 2026-12-05

# NAME
vividexperiment-by-doomsday - run the MS-DOS demo Vivid Experiment by Doomsday in DOSBox-X

# SYNOPSIS
**vividexperiment-by-doomsday** [**\-\-window** | **\-\-fullscreen** | **\-\-debug** | **\-\-version** | **\-\-help**]

# DESCRIPTION
**Vivid Experiment** is a demo for MS-DOS made by the Finnish group
Doomsday for the Assembly 1996 party, held in Helsinki, where it ranked
3rd in the PC demo competition. Its two XM modules are played by the
MIDAS Sound System.

Code: Doom. Graphics: Dice. Music: Wode.

**vividexperiment-by-doomsday** starts the demo in DOSBox-X, with an
emulated Gravis UltraSound at port 240h and the CPU speed set to the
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
    **VIVID** to start it.

**\-\-version**
:   Display the launcher name and the copyright information, then exit.

**\-\-help**
:   Display help for the command and exit.

# FILES
*/usr/share/vividexperiment-by-doomsday/VIVID.EXE*
:   The MS-DOS executable of the demo, with its data and the DOS/32A
    extender.

*/usr/share/vividexperiment-by-doomsday/EXPRMNT1.XM*, */usr/share/vividexperiment-by-doomsday/EXPRMNT2.XM*
:   The music of the demo.

*/usr/share/vividexperiment-by-doomsday/vividexperiment-by-doomsday.conf*
:   The DOSBox-X configuration used by the launcher.

*/usr/share/doc/vividexperiment-by-doomsday/STUPHPH.NFO*
:   The text released with the demo.

# INFOS
https://www.pouet.net/prod.php?which=2167

# BUGS
No known bugs.

# SEE ALSO
**dosbox-x**(1)

# AUTHORS
The demo was made by Doomsday. This product uses DOS/32 Advanced DOS
Extender technology.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
