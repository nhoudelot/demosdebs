% kayttokuksa-by-taat(6) Käyttökuksa User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,tAAt
% 2026-12-05

# NAME
kayttokuksa-by-taat - run the MS-DOS demo Käyttökuksa by tAAt in DOSBox-X

# SYNOPSIS
**kayttokuksa-by-taat** [**\-\-window** | **\-\-fullscreen** | **\-\-debug** | **\-\-version** | **\-\-help**]

# DESCRIPTION
**Käyttökuksa** is a demo for MS-DOS made by the Finnish group tAAt,
ranked 4th in the accelerated PC demo competition of Assembly 1999
(version 1.1). The music is played by MIDAS on a Gravis UltraSound or a
Sound Blaster.

**kayttokuksa-by-taat** starts the demo in DOSBox-X, with an emulated
Gravis UltraSound, 32 MB of memory and the CPU speed set to the maximum.
At startup, the demo asks for the video mode: the launcher answers
**a**, the best mode for graphical quality. DOSBox-X quits at the end
of the demo.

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
    **KUKSA** to start it, then choose a video mode (**a** for the best
    graphical quality, **b** or Enter for speed, or a number).

**\-\-version**
:   Display the launcher name and the copyright information, then exit.

**\-\-help**
:   Display help for the command and exit.

# FILES
*/usr/share/kayttokuksa-by-taat/KUKSA.EXE*
:   The MS-DOS executable of the demo.

*/usr/share/kayttokuksa-by-taat/KUKSA.DAT*, */usr/share/kayttokuksa-by-taat/KUKSA.XM*
:   The data and the music of the demo.

*/usr/share/kayttokuksa-by-taat/kayttokuksa-by-taat.conf*
:   The DOSBox-X configuration used by the launcher.

# INFOS
https://www.pouet.net/prod.php?which=790

# BUGS
No known bugs.

# SEE ALSO
**dosbox-x**(1)

# AUTHORS
The demo was made by tAAt.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
