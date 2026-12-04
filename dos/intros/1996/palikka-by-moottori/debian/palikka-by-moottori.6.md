% palikka-by-moottori(6) Palikka User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Moottori
% 2026-12-03

# NAME
palikka-by-moottori - run the MS-DOS intro Palikka by Moottori in DOSBox-X

# SYNOPSIS
**palikka-by-moottori** [**\-\-window** | **\-\-fullscreen** | **\-\-debug** | **\-\-version** | **\-\-help**]

# DESCRIPTION
**Palikka** is a 64k intro for MS-DOS made by the Finnish group Moottori,
first shown at Assembly 1996, where it ranked 4th in the PC 64k intro
competition. It runs in text mode, with only 5 different characters and
the standard 16-color palette. The music is played by the MIDAS Sound
System, which supports the Gravis UltraSound, the Sound Blaster, the Pro
Audio Spectrum and the Windows Sound System.

Code and graphics: Fingers. Additional code: Jake. Music: Zptb0.

**palikka-by-moottori** starts the intro in DOSBox-X, with an emulated
Gravis UltraSound and the CPU speed set to the maximum. DOSBox-X quits
at the end of the intro.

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
    **TEXTDEMO** to start it.

**\-\-version**
:   Display the launcher name and the copyright information, then exit.

**\-\-help**
:   Display help for the command and exit.

# FILES
*/usr/share/palikka-by-moottori/TEXTDEMO.EXE*
:   The MS-DOS executable of the intro.

*/usr/share/palikka-by-moottori/palikka-by-moottori.conf*
:   The DOSBox-X configuration used by the launcher.

*/usr/share/doc/palikka-by-moottori/MOOTTORI.NFO*
:   The presentation of the group released with the intro.

# INFOS
https://www.pouet.net/prod.php?which=4744

# BUGS
No known bugs.

# SEE ALSO
**dosbox-x**(1)

# AUTHORS
The intro was made by Moottori.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
