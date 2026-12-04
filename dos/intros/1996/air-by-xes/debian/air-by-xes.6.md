% air-by-xes(6) Air User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Xes
% 2026-12-03

# NAME
air-by-xes - run the MS-DOS intro Air by Xes in DOSBox-X

# SYNOPSIS
**air-by-xes** [**\-\-window** | **\-\-fullscreen** | **\-\-debug** | **\-\-version** | **\-\-help**]

# DESCRIPTION
**Air** is a 64k intro for MS-DOS made by the Finnish group Xes. It
ranked 3rd in the PC 64k intro competition at Abduction 1996. The music
is played on a Gravis UltraSound.

Code: d-Mon, Pallo. Graphics: Smuumi. Music: Dune. Player: Asmu.
Protected mode: Tran.

**air-by-xes** starts the intro in DOSBox-X, with an emulated Gravis
UltraSound and the CPU speed set to the maximum. DOSBox-X quits at the
end of the intro.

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
    **AIR** to start it.

**\-\-version**
:   Display the launcher name and the copyright information, then exit.

**\-\-help**
:   Display help for the command and exit.

# FILES
*/usr/share/air-by-xes/AIR.EXE*
:   The MS-DOS executable of the intro.

*/usr/share/air-by-xes/air-by-xes.conf*
:   The DOSBox-X configuration used by the launcher.

# INFOS
https://www.pouet.net/prod.php?which=11124

# BUGS
No known bugs.

# SEE ALSO
**dosbox-x**(1)

# AUTHORS
The intro was made by Xes.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
