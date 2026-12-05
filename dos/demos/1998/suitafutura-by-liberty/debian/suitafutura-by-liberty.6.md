% suitafutura-by-liberty(6) Suita Futura User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Liberty
% 2026-12-05

# NAME
suitafutura-by-liberty - run the MS-DOS demo Suita Futura by Liberty in DOSBox-X

# SYNOPSIS
**suitafutura-by-liberty** [**\-\-window** | **\-\-fullscreen** | **\-\-debug** | **\-\-version** | **\-\-help**]

# DESCRIPTION
**Suita Futura** is a demo for MS-DOS made by the Polish group Liberty,
in three parts: Titan, Lithium and Cobalt. Its preview version ranked
2nd in the PC demo competition of Gravity 1998. This is the final
version, released in August 1999.

Code: Cheo and Jilt. Music: Rav. Graphics: Grass. 3D worlds: Horn. The
music is played by the Indoor Music System of Niklas Beisert and pascal.

**suitafutura-by-liberty** starts the demo in DOSBox-X, with an emulated
Gravis UltraSound, 24 MB of memory and the CPU speed set to the maximum.
At the setup screen of the Indoor Music System, the launcher presses
**Enter** twice to start the demo with the Gravis UltraSound. At the end, the
demo shows the logo of Liberty until **Escape** is pressed, then
DOSBox-X quits.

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
    **SUITA** to start it, then press **Enter** twice at the setup
    screen of the sound system (or choose another sound card).

**\-\-version**
:   Display the launcher name and the copyright information, then exit.

**\-\-help**
:   Display help for the command and exit.

# FILES
*/usr/share/suitafutura-by-liberty/SUITA.EXE*
:   The MS-DOS executable of the demo.

*/usr/share/suitafutura-by-liberty/\*.UDF*, *\*.XM*, *LADIES/*
:   The data of the three parts and their music.

*/usr/share/suitafutura-by-liberty/suitafutura-by-liberty.conf*
:   The DOSBox-X configuration used by the launcher.

*/usr/share/doc/suitafutura-by-liberty/SUITA.NFO*, *LIBERTY.NFO*
:   The texts released with the demo.

# INFOS
https://www.pouet.net/prod.php?which=15346

# BUGS
No known bugs.

# SEE ALSO
**dosbox-x**(1)

# AUTHORS
The demo was made by Liberty.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
