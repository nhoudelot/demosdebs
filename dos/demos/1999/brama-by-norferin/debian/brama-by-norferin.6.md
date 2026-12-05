% brama-by-norferin(6) Brama User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Norferin
% 2026-12-05

# NAME
brama-by-norferin - run the MS-DOS demo Brama by Norferin in DOSBox-X

# SYNOPSIS
**brama-by-norferin** [**\-\-window** | **\-\-fullscreen** | **\-\-debug** | **\-\-version** | **\-\-help**]

# DESCRIPTION
**Brama** ("The Gate") is a demo for MS-DOS made by the Polish group
Norferin for the PC demo competition of Analogue 1999 in Kraków, where
it ranked 3rd. It shows raytraced and hand-painted pictures in true
colour, on a poem by R. D. Laing. The music is played by MIDAS on a
Gravis UltraSound.

Code, raytracing and design: Zsacul. Code, graphics and design:
dr.Frankenstein. Music: Juve. 3D scenes: Soulless, Yasi.

**brama-by-norferin** starts the demo in DOSBox-X, with an emulated
Gravis UltraSound, 24 MB of memory and the CPU speed set to the maximum.
The demo first loads its pictures, then shows a menu of video modes:
the launcher presses Enter to select the recommended mode, 320x200 in
32-bit true colour. DOSBox-X quits at the end of the demo.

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
    **NFNBRAMA** to start it, then press Enter in the menu of video
    modes.

**\-\-version**
:   Display the launcher name and the copyright information, then exit.

**\-\-help**
:   Display help for the command and exit.

# FILES
*/usr/share/brama-by-norferin/NFNBRAMA.EXE*
:   The MS-DOS executable of the demo; its pictures are in *DANE/* and
    its music in *KILL_ME.IT*.

*/usr/share/brama-by-norferin/brama-by-norferin.conf*
:   The DOSBox-X configuration used by the launcher.

*/usr/share/doc/brama-by-norferin/BRAMA.INF*
:   The information file of the demo (credits, requirements, poem).

# INFOS
https://www.pouet.net/prod.php?which=15049

# BUGS
No known bugs.

# SEE ALSO
**dosbox-x**(1)

# AUTHORS
The demo was made by Norferin.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
