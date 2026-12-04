% magiccarpet-by-keenlikefrogs(6) Magic Carpet User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Keen Like Frogs
% 2026-12-03

# NAME
magiccarpet-by-keenlikefrogs - run the MS-DOS intro Magic Carpet by Keen Like Frogs in DOSBox-X

# SYNOPSIS
**magiccarpet-by-keenlikefrogs** [**\-\-window** | **\-\-fullscreen** | **\-\-debug** | **\-\-version** | **\-\-help**]

# DESCRIPTION
**Magic Carpet** is a 64k intro for MS-DOS released by the German group
Keen Like Frogs (K.L.F.) in November 1995. This party version ranked
1st in the PC 64k intro competition at Wired 1995.

Code: Hotblack, with r0k. Music: r0k.

**magiccarpet-by-keenlikefrogs** starts the intro in DOSBox-X, with an
emulated Gravis UltraSound and the CPU speed set to 15000 cycles.
DOSBox-X quits at the end of the intro.

DOSBox-X starts in full screen, without its menu bar. **F12+F**
toggles full screen and **Ctrl+F9** quits.

# OPTIONS
Only one option can be given.

**\-\-window**
:   Start the intro in a window.

**\-\-fullscreen**
:   Start the intro in full screen (the default).

**\-\-debug**
:   Start DOSBox-X on the drive of the intro, without running it.

**\-\-version**
:   Display the launcher name and the copyright information, then exit.

**\-\-help**
:   Display help for the command and exit.

# FILES
*/usr/share/magiccarpet-by-keenlikefrogs/MAGIC64.EXE*
:   The MS-DOS executable of the intro.

*/usr/share/magiccarpet-by-keenlikefrogs/magiccarpet-by-keenlikefrogs.conf*
:   The DOSBox-X configuration used by the launcher.

*$XDG_RUNTIME_DIR/magiccarpet-by-keenlikefrogs/*
:   The working directory of the user mounted as drive X:, with links to
    the files of the intro, removed when DOSBox-X quits.

*$XDG_RUNTIME_DIR/magiccarpet-by-keenlikefrogs/\_\_\_KLF\_\_.EXE*
:   The program extracted by the intro when it starts.

*/usr/share/doc/magiccarpet-by-keenlikefrogs/64KARPET.DOC*
:   The text released with the intro.

# INFOS
https://www.pouet.net/prod.php?which=1525

# BUGS
No known bugs.

# SEE ALSO
**dosbox-x**(1)

# AUTHORS
The intro was made by Keen Like Frogs.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
