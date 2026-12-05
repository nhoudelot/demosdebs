% claudia-by-deathstar(6) Claudia User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Deathstar
% 2026-12-05

# NAME
claudia-by-deathstar - run the MS-DOS demo Claudia by Deathstar in DOSBox-X

# SYNOPSIS
**claudia-by-deathstar** [**\-\-window** | **\-\-fullscreen** | **\-\-debug** | **\-\-version** | **\-\-help**]

# DESCRIPTION
**Claudia** is a demo for MS-DOS made by the Italian group Deathstar,
ranked 1st in the PC demo competition of Mekka & Symposium 1997. This is
the final version, released after the party. Its 3D engine, N-Genius,
draws the worlds and the body of Claudia in a 320x240 high color VESA
2.0 mode. Its music is played by the MIDAS Sound System.

3D code: CdS. Art and still code: FrOYd. 3D art and motion: Asavaris.
Code: pix. Music: Ez, FrOYd.

**claudia-by-deathstar** starts the demo in DOSBox-X, with an emulated
Gravis UltraSound at port 240h and the CPU speed set to the maximum. The
demo first shows the three menus of the MIDAS setup: the launcher
answers them with their preselected choice (Gravis UltraSound, port
240h, 16-bit stereo) with the **AUTOTYPE** command of DOSBox-X.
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
    **CLAUDIA** to start it, then press **Enter** in each menu of the
    MIDAS setup. **CLAUDIA /SUXXX** uses a software emulation of the
    video mode, in 640x480.

**\-\-version**
:   Display the launcher name and the copyright information, then exit.

**\-\-help**
:   Display help for the command and exit.

# FILES
*/usr/share/claudia-by-deathstar/CLAUDIA.EXE*
:   The MS-DOS executable of the demo, with the DOS/32A extender.

*/usr/share/claudia-by-deathstar/CLAUDIA.DAT*, */usr/share/claudia-by-deathstar/CLAUDIA.S3M*
:   The data and the music of the demo.

*/usr/share/claudia-by-deathstar/claudia-by-deathstar.conf*
:   The DOSBox-X configuration used by the launcher.

*/usr/share/doc/claudia-by-deathstar/CLAUDIA.NFO*
:   The text released with the demo: its history, its engine and how
    to solve video mode problems.

# INFOS
https://www.pouet.net/prod.php?which=1604

# BUGS
No known bugs.

# SEE ALSO
**dosbox-x**(1)

# AUTHORS
The demo was made by Deathstar. This product uses DOS/32 Advanced DOS
Extender technology.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
