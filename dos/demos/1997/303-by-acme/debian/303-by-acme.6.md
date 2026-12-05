% 303-by-acme(6) 303 User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Acme
% 2026-12-05

# NAME
303-by-acme - run the MS-DOS demo 303 by Acme in DOSBox-X

# SYNOPSIS
**303-by-acme** [**\-\-window** | **\-\-fullscreen** | **\-\-debug** | **\-\-version** | **\-\-help**]

# DESCRIPTION
**303** is a demo for MS-DOS made by Acme for the X 1997 party, where it
ranked 1st in the PC demo competition. It was finished ten minutes
before the competition, four hours after the deadline. Its soundtrack is
an original song sung by vic, played by the MIDAS Sound System with the
vocal extensions of statix. This is the bugfix version released after
the party, which fixes a sync bug at the end.

Code: Alex "statix" Evans. Voice: vic. Design and graphics: AAP.
Pictures: Acryl. Breakdancer: Harlequin.

**303-by-acme** starts the demo in DOSBox-X, with an emulated Gravis
UltraSound at port 240h and the CPU speed set to the maximum. The demo
first unpacks its vocals. At the end, the screen fades to black and the
demo waits: press **Escape** to quit, and DOSBox-X closes.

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
    **303** to start it, or **303 /?** to list its own options (**-n**
    for no sound, **-s** to choose the sound card, **-p** *n* to give
    more time to unpack the vocals).

**\-\-version**
:   Display the launcher name and the copyright information, then exit.

**\-\-help**
:   Display help for the command and exit.

# FILES
*/usr/share/303-by-acme/303.EXE*
:   The MS-DOS executable of the demo, with the PMODE/W extender.

*/usr/share/303-by-acme/\*.PAK*, */usr/share/303-by-acme/\*.LZW*
:   The data of the demo: pictures, music and vocals.

*/usr/share/303-by-acme/303-by-acme.conf*
:   The DOSBox-X configuration used by the launcher.

*/usr/share/doc/303-by-acme/303.NFO*, */usr/share/doc/303-by-acme/README.NOW*
:   The texts released with the demo and with the bugfix.

# INFOS
https://www.pouet.net/prod.php?which=44

# BUGS
The demo does not quit by itself at the end: press **Escape** when the
screen is black.

# SEE ALSO
**dosbox-x**(1)

# AUTHORS
The demo was made by Acme. The MIDAS Sound System was made by Sahara
Surfers, PMODE/W by Charles Scheffold and Thomas Pytel.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
