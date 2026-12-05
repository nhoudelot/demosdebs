% entropia-by-exmortis(6) Entropia User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Exmortis
% 2026-12-05

# NAME
entropia-by-exmortis - run the MS-DOS demo Entropia by Exmortis in DOSBox-X

# SYNOPSIS
**entropia-by-exmortis** [**\-\-window** | **\-\-fullscreen** | **\-\-debug** | **\-\-version** | **\-\-help**]

# DESCRIPTION
**Entropia** is a demo for MS-DOS made by Exmortis, ranked 1st in the PC
demo competition of General Probe 1997. This is the party version of 15
February 1997, which its authors called unfinished. Its music is played
by the MIDAS Sound System.

**entropia-by-exmortis** starts the demo in DOSBox-X, with an emulated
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
    **ENTROPIA** to start it.

**\-\-version**
:   Display the launcher name and the copyright information, then exit.

**\-\-help**
:   Display help for the command and exit.

# FILES
*/usr/share/entropia-by-exmortis/ENTROPIA.EXE*
:   The MS-DOS executable of the demo, with the PMODE/W extender.

*/usr/share/entropia-by-exmortis/GRIND*, */usr/share/entropia-by-exmortis/HAND_MG.XM*
:   The data and the music of the demo.

*/usr/share/entropia-by-exmortis/entropia-by-exmortis.conf*
:   The DOSBox-X configuration used by the launcher.

# INFOS
https://www.pouet.net/prod.php?which=6843

# BUGS
Under DOSBox-X, the demo usually fails to synchronize with the display
refresh at startup: it prints "unable to synchronise vsync timer" and
DOSBox-X closes after a few seconds. Launch it again until it starts
(see */usr/share/doc/entropia-by-exmortis/README.Debian*).

# SEE ALSO
**dosbox-x**(1)

# AUTHORS
The demo was made by Exmortis. The MIDAS Sound System was made by Sahara
Surfers, PMODE/W by Charles Scheffold and Thomas Pytel.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
