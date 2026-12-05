% solstice-by-valhalla(6) Solstice User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Valhalla
% 2026-12-04

# NAME
solstice-by-valhalla - run the MS-DOS demo Solstice by Valhalla in DOSBox-X

# SYNOPSIS
**solstice-by-valhalla** [**\-\-window** | **\-\-fullscreen** | **\-\-debug** | **\-\-version** | **\-\-help**]

# DESCRIPTION
**Solstice** is a demo for MS-DOS made by the British group Valhalla,
released on 14 November 1995, winner of the PC demo competition of Wired
1995. The music is played by the MIDAS Sound System.

Code: Sandman. Music: Big Jim. Graphics: Sandman, Dambuster, Vision FX.

**solstice-by-valhalla** starts the demo in DOSBox-X, with an emulated
Gravis UltraSound at port 240h and the CPU speed set to the maximum. The
demo first shows the setup of the MIDAS Sound System (sound card, port,
output mode): the launcher confirms Gravis UltraSound, 240h and 16-bit
stereo with the **AUTOTYPE** command of DOSBox-X. DOSBox-X quits at the end of the demo.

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
    **SOLSTICE** to start it (or **SOLSTICE rgbfix** to remove the
    banding of the hi-color effects, slower), then press **Enter** in
    the three setup menus.

**\-\-version**
:   Display the launcher name and the copyright information, then exit.

**\-\-help**
:   Display help for the command and exit.

# FILES
*/usr/share/solstice-by-valhalla/SOLSTICE.EXE*
:   The MS-DOS executable of the demo.

*/usr/share/solstice-by-valhalla/SOLSTICE.DAT*, */usr/share/solstice-by-valhalla/SOLSTICE.MOO*
:   The data and the music of the demo.

*/usr/share/solstice-by-valhalla/solstice-by-valhalla.conf*
:   The DOSBox-X configuration used by the launcher.

*/usr/share/doc/solstice-by-valhalla/README.TXT*
:   The text released with the demo.

# INFOS
https://www.pouet.net/prod.php?which=106

# BUGS
No known bugs.

# SEE ALSO
**dosbox-x**(1)

# AUTHORS
The demo was made by Valhalla.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
