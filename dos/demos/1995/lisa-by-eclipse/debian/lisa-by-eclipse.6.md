% lisa-by-eclipse(6) Lisa User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Eclipse
% 2026-12-04

# NAME
lisa-by-eclipse - run the MS-DOS demo Lisa by Eclipse in DOSBox-X

# SYNOPSIS
**lisa-by-eclipse** [**\-\-window** | **\-\-fullscreen** | **\-\-debug** | **\-\-version** | **\-\-help**]

# DESCRIPTION
**Lisa** is a demo for MS-DOS made by the French group Eclipse, ranked
1st in the PC demo competition of Gasp 1995. It is dedicated to all the
women who understand the passion for demos. It needs a Super VGA card,
and a Gravis UltraSound or a Sound Blaster for the music.

Code: Light Show. Graphics: Profil, Zany Bird. Music: Rez.

**lisa-by-eclipse** starts the demo in DOSBox-X, with an emulated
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
    **LISA** to start it.

**\-\-version**
:   Display the launcher name and the copyright information, then exit.

**\-\-help**
:   Display help for the command and exit.

# FILES
*/usr/share/lisa-by-eclipse/LISA.EXE.init*
:   The MS-DOS executable of the demo. It opens itself in read-write
    mode: the launcher puts a writable copy, named LISA.EXE, in a working
    directory private to the user, *$XDG_RUNTIME_DIR/lisa-by-eclipse*,
    removed when DOSBox-X quits.

*/usr/share/lisa-by-eclipse/lisa-by-eclipse.conf*
:   The DOSBox-X configuration used by the launcher.

*/usr/share/doc/lisa-by-eclipse/LISA.DOC*
:   The text released with the demo.

# INFOS
https://www.pouet.net/prod.php?which=210

# BUGS
No known bugs.

# SEE ALSO
**dosbox-x**(1)

# AUTHORS
The demo was made by Eclipse.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
