% just-by-legenddesign(6) Just User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Legend Design
% 2026-12-04

# NAME
just-by-legenddesign - run the MS-DOS demo Just by Legend Design in DOSBox-X

# SYNOPSIS
**just-by-legenddesign** [**\-\-window** | **\-\-fullscreen** | **\-\-debug** | **\-\-version** | **\-\-help**]

# DESCRIPTION
**Just** is a demo for MS-DOS made by the German group Legend Design,
ranked 2nd in the PC demo competition of Wired 1995 (final version). The
music is played by the DSIK sound system, and is only fully synchronised
with the Gravis UltraSound.

Code: Pit Bull. Pictures: Sky, Dawnrazor. Art: Dawnrazor, Sky, Pit Bull,
Alpha, Brian, Steam. Music: Necros. GUS jingle: Steam.

**just-by-legenddesign** starts the demo in DOSBox-X, with an emulated
Gravis UltraSound and the CPU speed set to the maximum. During the demo,
**+** and **-** change the volume, **M** mutes it and **Esc** quits.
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
    **JUST** to start it; **JUST -?** lists the options of the demo
    (sound card, demo looping with **-L**, standard VGA modes with
    **-V**).

**\-\-version**
:   Display the launcher name and the copyright information, then exit.

**\-\-help**
:   Display help for the command and exit.

# FILES
*/usr/share/just-by-legenddesign/JUST.EXE*
:   The MS-DOS executable of the demo.

*/usr/share/just-by-legenddesign/just-by-legenddesign.conf*
:   The DOSBox-X configuration used by the launcher.

*/usr/share/doc/just-by-legenddesign/JUST.DOC*
:   The text released with the demo.

# INFOS
https://www.pouet.net/prod.php?which=1523

# BUGS
No known bugs.

# SEE ALSO
**dosbox-x**(1)

# AUTHORS
The demo was made by Legend Design.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
