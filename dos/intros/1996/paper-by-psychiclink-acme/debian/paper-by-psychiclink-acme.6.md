% paper-by-psychiclink-acme(6) Paper User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Psychic Link & Acme
% 2026-12-03

# NAME
paper-by-psychiclink-acme - run the MS-DOS intro Paper by Psychic Link and Acme in DOSBox-X

# SYNOPSIS
**paper-by-psychiclink-acme** [**\-\-window** | **\-\-fullscreen** | **\-\-debug** | **\-\-version** | **\-\-help**]

# DESCRIPTION
**Paper** is a 64k intro for MS-DOS made by Statix of Psychic Link, with
music by Vic of Acme. It won the PC 64k intro competition at Wired 1996.
The music is played on a Gravis UltraSound.

Code, graphics and design: Statix. Music: Vic. Protected mode: Tran.

**paper-by-psychiclink-acme** starts the intro in DOSBox-X, with an
emulated Gravis UltraSound and the CPU speed set to the maximum.
DOSBox-X quits at the end of the intro.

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
    **PAPER** to start it.

**\-\-version**
:   Display the launcher name and the copyright information, then exit.

**\-\-help**
:   Display help for the command and exit.

# FILES
*/usr/share/paper-by-psychiclink-acme/PAPER.EXE*
:   The MS-DOS executable of the intro.

*/usr/share/paper-by-psychiclink-acme/paper-by-psychiclink-acme.conf*
:   The DOSBox-X configuration used by the launcher.

*/usr/share/doc/paper-by-psychiclink-acme/PAPER.NFO*
:   The text released with the intro.

# INFOS
https://www.pouet.net/prod.php?which=75

# BUGS
No known bugs.

# SEE ALSO
**dosbox-x**(1)

# AUTHORS
The intro was made by Statix (Psychic Link) and Vic (Acme).

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
