% tungsram-by-haujobb(6) Tungsram User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Haujobb
% 2026-12-04

# NAME
tungsram-by-haujobb - run the MS-DOS intro Tungsram by Haujobb in DOSBox-X

# SYNOPSIS
**tungsram-by-haujobb** [**\-\-window** | **\-\-fullscreen** | **\-\-debug** | **\-\-version** | **\-\-help**]

# DESCRIPTION
**Tungsram** is a 64k intro for MS-DOS made by the group Haujobb,
released in December 1998. It ranked 1st in the PC 64k intro
competition at Jumper 1998. It shows a 320x240 hicolour display, and
the music (*jalayt*, a FastTracker 2 module) is played by the MIDAS
Sound System. The text released with the intro asks for a Pentium 200
and a Gravis UltraSound. This is the final version released after the
party, larger than 64 KB, with the music in a separate file.

Credits from TUNGSRAM.NFO: drums by Muffler, perspective polygon mapper
by Hellfire, graphics by Warpig, camera by Cynic, idea by D-Lee, musical
code sponsored by Digisnap/Matrix, extended memory by Tran.

**tungsram-by-haujobb** starts the intro in DOSBox-X, with 24 MB of
memory, an emulated Gravis UltraSound and the CPU speed set to the
maximum. The intro finds the card by itself and needs no key at
startup. It lasts about three minutes, then DOSBox-X quits.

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
    **TUNGSRAM** to start it.

**\-\-version**
:   Display the launcher name and the copyright information, then exit.

**\-\-help**
:   Display help for the command and exit.

# FILES
*/usr/share/tungsram-by-haujobb/TUNGSRAM.EXE*
:   The MS-DOS executable of the intro.

*/usr/share/tungsram-by-haujobb/JALAYT.XM*
:   The music of the intro.

*/usr/share/tungsram-by-haujobb/tungsram-by-haujobb.conf*
:   The DOSBox-X configuration used by the launcher.

*/usr/share/doc/tungsram-by-haujobb/TUNGSRAM.NFO*, */usr/share/doc/tungsram-by-haujobb/FILE_ID.DIZ*
:   The texts released with the intro.

# INFOS
https://www.pouet.net/prod.php?which=2115

# BUGS
No known bugs.

# SEE ALSO
**dosbox-x**(1)

# AUTHORS
The intro was made by Haujobb.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
