% nation0part2-by-jamm(6) Nation Zero 2 User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Jamm
% 2026-12-03

# NAME
nation0part2-by-jamm - run the MS-DOS intro Nation Zero 2 by Jamm in DOSBox-X

# SYNOPSIS
**nation0part2-by-jamm** [**\-\-window** | **\-\-fullscreen** | **\-\-debug** | **\-\-version** | **\-\-help**]

# DESCRIPTION
**Nation Zero 2: "The Arrival"** is a 64k intro for MS-DOS made by the
Finnish group Jamm, released on 16 August 1996. It ranked 3rd in the PC
64k intro competition at Assembly 1996. The music is played on a Gravis
UltraSound by the player of Penguin/A-Men.

Code: Galvados. Design: Visualize. Music: Dune.

**nation0part2-by-jamm** starts the intro in DOSBox-X, with an emulated
Gravis UltraSound and the CPU speed set to the maximum. The intro first
computes its data ("Evaluating highly complex equations") for a few
seconds. DOSBox-X quits at the end of the intro.

DOSBox-X starts in full screen, without its menu bar. **F12+F**
toggles full screen and **Ctrl+F9** quits.

# OPTIONS
Only one option can be given.

**\-\-window**
:   Start the intro in a window.

**\-\-fullscreen**
:   Start the intro in full screen (the default).

**\-\-debug**
:   Start DOSBox-X on the drive of the intro, without running it. Type
    **NATION2** to start it.

**\-\-version**
:   Display the launcher name and the copyright information, then exit.

**\-\-help**
:   Display help for the command and exit.

# FILES
*/usr/share/nation0part2-by-jamm/NATION2.EXE*
:   The MS-DOS executable of the intro.

*/usr/share/nation0part2-by-jamm/nation0part2-by-jamm.conf*
:   The DOSBox-X configuration used by the launcher.

*/usr/share/doc/nation0part2-by-jamm/NATION2.TXT*
:   The text released with the intro.

# INFOS
https://www.pouet.net/prod.php?which=1367

# BUGS
No known bugs.

# SEE ALSO
**dosbox-x**(1)

# AUTHORS
The intro was made by Jamm.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
