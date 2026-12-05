% planetgroove-by-fudge(6) Planet Groove User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Fudge
% 2026-12-04

# NAME
planetgroove-by-fudge - run the MS-DOS demo Planet Groove by Fudge in DOSBox-X

# SYNOPSIS
**planetgroove-by-fudge** [**\-\-window** | **\-\-fullscreen** | **\-\-debug** | **\-\-version** | **\-\-help**]

# DESCRIPTION
**Planet Groove** is a demo for MS-DOS made by the group Fudge for the
PC demo competition of The Party 1995, where it ranked 20th. The music
is played by MikMod and needs a Gravis UltraSound.

Code: Echo. Graphics: Solon, Seth. Music: MC.

**planetgroove-by-fudge** starts the demo in DOSBox-X, with an emulated
Gravis UltraSound and the CPU speed set to the maximum. DOSBox-X quits at
the end of the demo.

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
    **GROOVE** to start it.

**\-\-version**
:   Display the launcher name and the copyright information, then exit.

**\-\-help**
:   Display help for the command and exit.

# FILES
*/usr/share/planetgroove-by-fudge/GROOVE.EXE.init*
:   The MS-DOS executable of the demo, with its data. It opens itself in
    read-write mode: the launcher puts a writable copy, named GROOVE.EXE,
    in a working directory private to the user,
    *$XDG_RUNTIME_DIR/planetgroove-by-fudge*, removed when DOSBox-X
    quits.

*/usr/share/planetgroove-by-fudge/planetgroove-by-fudge.conf*
:   The DOSBox-X configuration used by the launcher.

# INFOS
https://www.pouet.net/prod.php?which=918

# BUGS
No known bugs.

# SEE ALSO
**dosbox-x**(1)

# AUTHORS
The demo was made by Fudge.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
