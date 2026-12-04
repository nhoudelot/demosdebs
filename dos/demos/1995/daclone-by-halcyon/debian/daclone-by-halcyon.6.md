% daclone-by-halcyon(6) Da Clone User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Halcyon
% 2026-12-04

# NAME
daclone-by-halcyon - run the MS-DOS demo Da Clone by Halcyon in DOSBox-X

# SYNOPSIS
**daclone-by-halcyon** [**\-\-window** | **\-\-fullscreen** | **\-\-debug** | **\-\-version** | **\-\-help**]

# DESCRIPTION
**Da Clone** is a demo for MS-DOS released by the Finnish group Halcyon
in June 1995. The music is played by the MIDAS Sound System, which
supports the Gravis UltraSound and the Sound Blaster.

**daclone-by-halcyon** starts the demo in DOSBox-X, with an emulated
Gravis UltraSound and the speed of an i486DX-40. DOSBox-X quits at the
end of the demo.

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
    **DA_CLONE** to start it.

**\-\-version**
:   Display the launcher name and the copyright information, then exit.

**\-\-help**
:   Display help for the command and exit.

# FILES
*/usr/share/daclone-by-halcyon/DA_CLONE.EXE*
:   The MS-DOS executable of the demo.

*/usr/share/daclone-by-halcyon/KUVA.DAT.init*
:   The data file of the demo. The demo opens it in read-write mode: the
    launcher puts a writable copy, named KUVA.DAT, in a working directory
    private to the user, *$XDG_RUNTIME_DIR/daclone-by-halcyon*, removed
    when DOSBox-X quits.

*/usr/share/daclone-by-halcyon/daclone-by-halcyon.conf*
:   The DOSBox-X configuration used by the launcher.

*/usr/share/doc/daclone-by-halcyon/JOKU.NFO*
:   The text released with the demo.

# INFOS
https://www.pouet.net/prod.php?which=2085

# BUGS
No known bugs.

# SEE ALSO
**dosbox-x**(1)

# AUTHORS
The demo was made by Halcyon.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
