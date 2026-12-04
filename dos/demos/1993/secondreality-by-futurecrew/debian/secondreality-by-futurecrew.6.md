% secondreality-by-futurecrew(6) Second Reality User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Future Crew
% 2026-12-04

# NAME
secondreality-by-futurecrew - run the MS-DOS demo Second Reality by Future Crew in DOSBox-X

# SYNOPSIS
**secondreality-by-futurecrew** [**\-\-window** | **\-\-fullscreen** | **\-\-debug** | **\-\-version** | **\-\-help**]

# DESCRIPTION
**Second Reality** is a demo for MS-DOS made by the Finnish group Future
Crew. It won the PC demo competition of Assembly 1993, and was released
on 7 October 1993. The music plays on a Gravis UltraSound, a Sound
Blaster or a Sound Blaster Pro.

Code: Psi, Trug, Wildfire. Music: Purple Motion, Skaven. Graphics:
Marvel, Pixel.

**secondreality-by-futurecrew** starts the demo in DOSBox-X, with an
emulated Gravis UltraSound at port 240h and the speed of a 486 DX2 at
66 MHz. The demo first shows its SETUP screen (sound card, sound
quality, looping): the launcher validates it with **Enter**, using the
**AUTOTYPE** command of DOSBox-X. DOSBox-X quits at the end of the demo.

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
    **SECOND** to start it, or **SECOND** followed by a number from
    **1** to **5** to start from another part (1: beginning, 2: title
    screen, 3: landscape scroller, 4: vector part, 5: end credits).
    Change the settings on the SETUP screen if needed, then press
    **Enter**.

**\-\-version**
:   Display the launcher name and the copyright information, then exit.

**\-\-help**
:   Display help for the command and exit.

# FILES
*/usr/share/secondreality-by-futurecrew/SECOND.EXE*
:   The MS-DOS executable of the demo.

*/usr/share/secondreality-by-futurecrew/REALITY.FC*
:   The data file of the demo.

*/usr/share/secondreality-by-futurecrew/secondreality-by-futurecrew.conf*
:   The DOSBox-X configuration used by the launcher.

*/usr/share/doc/secondreality-by-futurecrew/README.1ST*
:   The text released with the demo.

*/usr/share/doc/secondreality-by-futurecrew/FCINFO10.TXT*
:   Information about Future Crew, released with the demo.

# INFOS
https://www.pouet.net/prod.php?which=63

The source code was released in 2013: https://github.com/mtuomi/SecondReality

# BUGS
No known bugs.

# SEE ALSO
**dosbox-x**(1)

# AUTHORS
The demo was made by Future Crew.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
