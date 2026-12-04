% dawn-by-jamm(6) Dawn User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Jamm
% 2026-12-03

# NAME
dawn-by-jamm - run the MS-DOS intro Dawn by Jamm in DOSBox-X

# SYNOPSIS
**dawn-by-jamm** [**\-\-window** | **\-\-fullscreen** | **\-\-debug** | **\-\-version** | **\-\-help**]

# DESCRIPTION
**Dawn** is a 64k intro for MS-DOS made by the Finnish group Jamm. It
won the PC 64k intro competition at Juhla 3 pii (Juhla 1996). It needs
a Gravis UltraSound.

Code: Galvados. Graphics: Visualize. Music: Dune.

**dawn-by-jamm** starts the intro in DOSBox-X, with an emulated Gravis
UltraSound and the CPU speed set to the maximum. DOSBox-X quits at the
end of the intro.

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
    **DAWN** to start it.

**\-\-version**
:   Display the launcher name and the copyright information, then exit.

**\-\-help**
:   Display help for the command and exit.

# FILES
*/usr/share/dawn-by-jamm/DAWN.EXE*
:   The MS-DOS executable of the intro.

*/usr/share/dawn-by-jamm/dawn-by-jamm.conf*
:   The DOSBox-X configuration used by the launcher.

# INFOS
https://www.pouet.net/prod.php?which=2553

# BUGS
No known bugs.

# SEE ALSO
**dosbox-x**(1)

# AUTHORS
The intro was made by Jamm.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
