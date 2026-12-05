% guggleme-by-doomsday(6) Guggle Me User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Doomsday
% 2026-12-05

# NAME
guggleme-by-doomsday - run the MS-DOS demo Guggle Me by Doomsday in DOSBox-X

# SYNOPSIS
**guggleme-by-doomsday** [**\-\-window** | **\-\-fullscreen** | **\-\-debug** | **\-\-version** | **\-\-help**]

# DESCRIPTION
**Guggle Me**, "the leftover demonstratum", is a demo for MS-DOS made by
the Finnish group Doomsday for the Skenery 1996 party, held in
Jyväskylä from 27 to 29 September 1996, where it ranked 2nd in the
combined demo competition. Its music is played by the MIDAS Sound
System.

Code: Doom, Mri. Music: Swallow. Dog, scanning: Wode. Cow: Swallow.
Design: Wode, Swallow.

**guggleme-by-doomsday** starts the demo in DOSBox-X, with an emulated
Gravis UltraSound at port 240h and the CPU speed set to the maximum.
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
    **GUGGLEME** to start it.

**\-\-version**
:   Display the launcher name and the copyright information, then exit.

**\-\-help**
:   Display help for the command and exit.

# FILES
*/usr/share/guggleme-by-doomsday/GUGGLEME.EXE*
:   The MS-DOS executable of the demo, with its data and the DOS/32A
    extender.

*/usr/share/guggleme-by-doomsday/GUGGLEME.XM*
:   The music of the demo.

*/usr/share/guggleme-by-doomsday/guggleme-by-doomsday.conf*
:   The DOSBox-X configuration used by the launcher.

*/usr/share/doc/guggleme-by-doomsday/GUGGLEME.NFO*
:   The text released with the demo.

# INFOS
https://www.pouet.net/prod.php?which=32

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
