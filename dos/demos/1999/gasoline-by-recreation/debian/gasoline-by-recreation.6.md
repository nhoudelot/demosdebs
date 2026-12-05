% gasoline-by-recreation(6) Gasoline User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Recreation
% 2026-12-05

# NAME
gasoline-by-recreation - run the MS-DOS demo Gasoline by Recreation in DOSBox-X

# SYNOPSIS
**gasoline-by-recreation** [**\-\-window** | **\-\-fullscreen** | **\-\-debug** | **\-\-version** | **\-\-help**]

# DESCRIPTION
**Gasoline** is a demo for MS-DOS made by the Finnish group Recreation
for the non-accelerated PC demo competition of Assembly 1999, which it
won. The music is played by MIDAS on a Gravis UltraSound or a Sound
Blaster.

Code and 3D scenes: Spector. Music: Limbo Duck. Graphics: Los.

**gasoline-by-recreation** starts the demo in DOSBox-X, with an emulated
Gravis UltraSound and the CPU speed set to the maximum. After loading
its scenes, the demo asks for the colour depth: the launcher answers 1
(32 bits per pixel). DOSBox-X quits at the end of the demo.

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
    **GASOLINE** to start it, then **1** for 32 bits per pixel (or
    another depth) at the "Bpp?" prompt.

**\-\-version**
:   Display the launcher name and the copyright information, then exit.

**\-\-help**
:   Display help for the command and exit.

# FILES
*/usr/share/gasoline-by-recreation/GASOLINE.EXE.init*
:   The MS-DOS executable of the demo, with its data. It opens itself in
    read-write mode: the launcher puts a writable copy, named
    GASOLINE.EXE, in a working directory private to the user,
    *$XDG_RUNTIME_DIR/gasoline-by-recreation*, removed when DOSBox-X
    quits.

*/usr/share/gasoline-by-recreation/HAIRO3.XM*
:   The music of the demo.

*/usr/share/gasoline-by-recreation/gasoline-by-recreation.conf*
:   The DOSBox-X configuration used by the launcher.

# INFOS
https://www.pouet.net/prod.php?which=1611

# BUGS
No known bugs.

# SEE ALSO
**dosbox-x**(1)

# AUTHORS
The demo was made by Recreation.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
