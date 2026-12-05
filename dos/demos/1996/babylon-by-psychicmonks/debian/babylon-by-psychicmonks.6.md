% babylon-by-psychicmonks(6) Babylon User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Psychic Monks
% 2026-12-05

# NAME
babylon-by-psychicmonks - run the MS-DOS demo Babylon by Psychic Monks in DOSBox-X

# SYNOPSIS
**babylon-by-psychicmonks** [**\-\-window** | **\-\-fullscreen** | **\-\-debug** | **\-\-version** | **\-\-help**]

# DESCRIPTION
**Babylon** is a demo for MS-DOS made by the North American group
Psychic Monks, first planned for NAID 1996 and released at Assembly
1996, on 16 August 1996. It shows a voxel landscape, a voxel tunnel, a
comet, recursive textures and environment mapped objects, with a poem
by Solstice. The music is played on a Gravis UltraSound.

Code and music: Necros. Vector engine and poetry: Solstice. Additional
code: Likuid Krystal, Pelusa (music replay, voxel tunnel), Ior.
Graphics: Iv and Aahz of Carcass.

**babylon-by-psychicmonks** starts the demo in DOSBox-X, with an
emulated Gravis UltraSound at port 240h. The CPU runs at a fixed speed
(22000 cycles, full core): some parts do not work as expected with a
faster emulation. DOSBox-X quits at the end of the demo.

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
    **BABYLON** to start it.

**\-\-version**
:   Display the launcher name and the copyright information, then exit.

**\-\-help**
:   Display help for the command and exit.

# FILES
*/usr/share/babylon-by-psychicmonks/BABYLON.EXE*
:   The MS-DOS executable of the demo, with the DOS/32A extender.

*/usr/share/babylon-by-psychicmonks/PM.DAT*, */usr/share/babylon-by-psychicmonks/BABYLON.S3M*
:   The data and the music of the demo.

*/usr/share/babylon-by-psychicmonks/babylon-by-psychicmonks.conf*
:   The DOSBox-X configuration used by the launcher.

*/usr/share/doc/babylon-by-psychicmonks/BABYLON.NFO*
:   The text released with the demo.

# INFOS
https://www.pouet.net/prod.php?which=3627

# BUGS
No known bugs.

# SEE ALSO
**dosbox-x**(1)

# AUTHORS
The demo was made by Psychic Monks. This product uses DOS/32 Advanced
DOS Extender technology.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
