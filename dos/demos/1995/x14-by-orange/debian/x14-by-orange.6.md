% x14-by-orange(6) X14 User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Orange
% 2026-12-04

# NAME
x14-by-orange - run the MS-DOS demo X14 by Orange in DOSBox-X

# SYNOPSIS
**x14-by-orange** [**\-\-window** | **\-\-fullscreen** | **\-\-debug** | **\-\-version** | **\-\-help**]

# DESCRIPTION
**X14** is a demo for MS-DOS made by the Finnish group Orange, winner of
the PC demo competition of Juhla 2 in 1995. The music is played by
ProTracker for GUS.

Code: Hoplite. Music: Dune. Graphics: Der Piipo.

**x14-by-orange** starts the demo in DOSBox-X, with an emulated Gravis
UltraSound and the CPU speed set to the maximum. DOSBox-X quits at the
end of the demo. The text of the demo asks not to press **Esc**.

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
    **X14** to start it.

**\-\-version**
:   Display the launcher name and the copyright information, then exit.

**\-\-help**
:   Display help for the command and exit.

# FILES
*/usr/share/x14-by-orange/X14.EXE*
:   The MS-DOS executable of the demo.

*/usr/share/x14-by-orange/DATA.DAT.init*, */usr/share/x14-by-orange/X14.S3M.init*
:   The data and the music of the demo. The demo opens them in
    read-write mode: the launcher puts writable copies, named DATA.DAT
    and X14.S3M, in a working directory private to the user,
    *$XDG_RUNTIME_DIR/x14-by-orange*, removed when DOSBox-X quits.

*/usr/share/x14-by-orange/x14-by-orange.conf*
:   The DOSBox-X configuration used by the launcher.

*/usr/share/doc/x14-by-orange/INFOFILE*
:   The text released with the demo.

# INFOS
https://www.pouet.net/prod.php?which=1301

# BUGS
No known bugs.

# SEE ALSO
**dosbox-x**(1)

# AUTHORS
The demo was made by Orange.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
