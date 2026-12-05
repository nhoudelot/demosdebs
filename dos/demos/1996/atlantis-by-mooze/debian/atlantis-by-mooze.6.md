% atlantis-by-mooze(6) Atlantis User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Mooze
% 2026-12-05

# NAME
atlantis-by-mooze - run the MS-DOS demo Atlantis by Mooze in DOSBox-X

# SYNOPSIS
**atlantis-by-mooze** [**\-\-window** | **\-\-fullscreen** | **\-\-debug** | **\-\-version** | **\-\-help**]

# DESCRIPTION
**Atlantis** ("our last hope?") is a demo for MS-DOS made by the Finnish
group Mooze for the PC demo competition of Assembly 1996. The music is
played by the MIDAS Sound System on a Gravis UltraSound, and the demo
uses the PMODE/W DOS extender.

Made by Juffo-Wup and Unsigned; one of the objects and the end screen
are by Breadfan.

**atlantis-by-mooze** starts the demo in DOSBox-X, with an emulated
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
    **ATLANTIS** to start it.

**\-\-version**
:   Display the launcher name and the copyright information, then exit.

**\-\-help**
:   Display help for the command and exit.

# FILES
*/usr/share/atlantis-by-mooze/ATLANTIS.EXE*, */usr/share/atlantis-by-mooze/ATLANTIS.XM*
:   The MS-DOS executable of the demo and its music.

*/usr/share/atlantis-by-mooze/atlantis-by-mooze.conf*
:   The DOSBox-X configuration used by the launcher.

*/usr/share/doc/atlantis-by-mooze/ATLANTIS.NFO*, */usr/share/doc/atlantis-by-mooze/RIGHTS.TXT*
:   The text and the license released with the demo.

# INFOS
https://www.pouet.net/prod.php?which=11427

# BUGS
No known bugs.

# SEE ALSO
**dosbox-x**(1)

# AUTHORS
The demo was made by Mooze.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
