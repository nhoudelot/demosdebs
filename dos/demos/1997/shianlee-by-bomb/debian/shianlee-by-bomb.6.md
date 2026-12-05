% shianlee-by-bomb(6) Shian Lee User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Bomb
% 2026-12-05

# NAME
shianlee-by-bomb - run the MS-DOS demo Shian Lee by Bomb in DOSBox-X

# SYNOPSIS
**shianlee-by-bomb** [**\-\-window** | **\-\-fullscreen** | **\-\-debug** | **\-\-version** | **\-\-help**]

# DESCRIPTION
**Shian Lee**, "the revenge", is a demo for MS-DOS made by the French
group Bomb for the Volcanic 3 party, held in France in February 1997,
where it ranked 1st in the PC demo competition. Its music is played on
the Gravis UltraSound by the cubic tiny GUS XM player.

Code: Zappy, Patapom, Mick. Design: Made, Haplo. Music: Rez.

**shianlee-by-bomb** starts the demo in DOSBox-X, with an emulated
Gravis UltraSound at port 240h and the CPU speed set to the maximum.
After the credits, the demo loops on its last screen ("BOMB, we have
explosive"): press **Escape** to quit, and DOSBox-X closes.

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
    **SHIANLEE** to start it.

**\-\-version**
:   Display the launcher name and the copyright information, then exit.

**\-\-help**
:   Display help for the command and exit.

# FILES
*/usr/share/shianlee-by-bomb/SHIANLEE.EXE*
:   The MS-DOS executable of the demo, with its data and the DOS/32A
    extender.

*/usr/share/shianlee-by-bomb/shianlee-by-bomb.conf*
:   The DOSBox-X configuration used by the launcher.

*/usr/share/doc/shianlee-by-bomb/BOMB.NFO*
:   The text released with the demo, with the credits and the history
    of Bomb.

# INFOS
https://www.pouet.net/prod.php?which=82

# BUGS
The demo does not quit by itself: press **Escape** on its last screen.

# SEE ALSO
**dosbox-x**(1)

# AUTHORS
The demo was made by Bomb. This product uses DOS/32 Advanced DOS
Extender technology.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
