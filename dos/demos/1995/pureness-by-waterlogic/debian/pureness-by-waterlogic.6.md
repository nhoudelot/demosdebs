% pureness-by-waterlogic(6) Pureness User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,WaterLogic
% 2026-12-04

# NAME
pureness-by-waterlogic - run the MS-DOS demo Pureness by WaterLogic in DOSBox-X

# SYNOPSIS
**pureness-by-waterlogic** [**\-\-window** | **\-\-fullscreen** | **\-\-debug** | **\-\-version** | **\-\-help**]

# DESCRIPTION
**Pureness** is a demo for MS-DOS made in ten months by the Singaporean
group WaterLogic, winner of the demo competition of The Scene 1995, held
in Singapore on 2 July 1995. The music is played by a sound system based
on MikMod 2.03, and needs a Gravis UltraSound.

Code: Rex Deathstar. Graphics: Agen. Music: Zane.

**pureness-by-waterlogic** starts the demo in DOSBox-X, with an emulated
Gravis UltraSound and the CPU speed set to the maximum. DOSBox-X quits at
the end of the demo.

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
    **PURENESS** to start it.

**\-\-version**
:   Display the launcher name and the copyright information, then exit.

**\-\-help**
:   Display help for the command and exit.

# FILES
*/usr/share/pureness-by-waterlogic/PURENESS.EXE*
:   The MS-DOS executable of the demo.

*/usr/share/pureness-by-waterlogic/PURENESS.DAT*, */usr/share/pureness-by-waterlogic/NEVER.S3M*
:   The data and the music of the demo.

*/usr/share/pureness-by-waterlogic/WATERLOG.IC!.init*
:   An empty file of the archive. The demo opens it in read-write mode:
    the launcher puts a writable copy, named WATERLOG.IC!, in a working
    directory private to the user,
    *$XDG_RUNTIME_DIR/pureness-by-waterlogic*, removed when DOSBox-X
    quits.

*/usr/share/pureness-by-waterlogic/pureness-by-waterlogic.conf*
:   The DOSBox-X configuration used by the launcher.

*/usr/share/doc/pureness-by-waterlogic/PURENESS.NFO*
:   The text released with the demo.

# INFOS
https://www.pouet.net/prod.php?which=5076

# BUGS
No known bugs.

# SEE ALSO
**dosbox-x**(1)

# AUTHORS
The demo was made by WaterLogic.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
