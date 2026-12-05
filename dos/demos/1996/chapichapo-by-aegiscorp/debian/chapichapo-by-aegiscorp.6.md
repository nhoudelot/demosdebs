% chapichapo-by-aegiscorp(6) Chapi Chapo User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Aegis Corp.
% 2026-12-05

# NAME
chapichapo-by-aegiscorp - run the MS-DOS demo Chapi Chapo by Aegis Corp. in DOSBox-X

# SYNOPSIS
**chapichapo-by-aegiscorp** [**\-\-window** | **\-\-fullscreen** | **\-\-debug** | **\-\-version** | **\-\-help**]

# DESCRIPTION
**Chapi Chapo** is a demo for MS-DOS made by the French group Aegis
Corp., inspired by the French TV program for children "Chapi Chapo".
It was first shown at the Saturne party 1996, held in Chelles, where it
ranked 3rd in the PC demo competition. The music, almost a sample of
the TV soundtrack, is played by MikMod 2.10 and needs a Gravis
UltraSound.

Main code: Lone Runner. Additional code: Manu Too, Number Six.
Graphics: Shaman, DGM. Art director: Gandalf.

**chapichapo-by-aegiscorp** starts the demo in DOSBox-X, with an
emulated Gravis UltraSound at port 240h and the CPU speed set to the
maximum. DOSBox-X quits at the end of the demo.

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
    **CHAPI** to start it.

**\-\-version**
:   Display the launcher name and the copyright information, then exit.

**\-\-help**
:   Display help for the command and exit.

# FILES
*/usr/share/chapichapo-by-aegiscorp/CHAPI.EXE*
:   The MS-DOS executable of the demo, with the DOS/32A extender.

*/usr/share/chapichapo-by-aegiscorp/RESOURCE.DAT*, */usr/share/chapichapo-by-aegiscorp/MUSIC[1-3].XM*
:   The data and the music of the demo.

*/usr/share/chapichapo-by-aegiscorp/chapichapo-by-aegiscorp.conf*
:   The DOSBox-X configuration used by the launcher.

*/usr/share/doc/chapichapo-by-aegiscorp/CHAPI.DOC*, */usr/share/doc/chapichapo-by-aegiscorp/AEGIS.NFO*
:   The texts released with the demo.

# INFOS
https://www.pouet.net/prod.php?which=300

# BUGS
No known bugs.

# SEE ALSO
**dosbox-x**(1)

# AUTHORS
The demo was made by Aegis Corp. This product uses DOS/32 Advanced DOS
Extender technology.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
