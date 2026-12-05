% darkhour-by-sistavipcorporation(6) Dark Hour User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Sista Vip Corporation
% 2026-12-05

# NAME
darkhour-by-sistavipcorporation - run the MS-DOS demo Dark Hour by Sista Vip Corporation in DOSBox-X

# SYNOPSIS
**darkhour-by-sistavipcorporation** [**\-\-window** | **\-\-fullscreen** | **\-\-debug** | **\-\-version** | **\-\-help**]

# DESCRIPTION
**Dark Hour** is a demo for MS-DOS coded by Key-Real of Sista Vip
Corporation (later Very Important Pictures), ranked 21st in the PC demo
competition of Mekka & Symposium 2000. This is the final version 2.7,
released in 2012. The music, an XM module, is played by the Useless
Sound System on a Gravis UltraSound or a Sound Blaster.

**darkhour-by-sistavipcorporation** starts the demo in DOSBox-X, with
an emulated Gravis UltraSound and the CPU speed set to the maximum. The
Useless Sound System detects the Gravis UltraSound by itself. DOSBox-X
quits at the end of the demo, after about two minutes and a half.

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
    **DOSDARK** to start it. The demo accepts the parameters **M**
    (manual sound setup), **L** (loop the demo), **S** (scale the
    640x480 pictures to 320x200) and **?** (help).

**\-\-version**
:   Display the launcher name and the copyright information, then exit.

**\-\-help**
:   Display help for the command and exit.

# FILES
*/usr/share/darkhour-by-sistavipcorporation/DOSDARK.EXE*
:   The MS-DOS executable of the demo, with the WDOSX extender.

*/usr/share/darkhour-by-sistavipcorporation/DARKHOUR.DAT*, */usr/share/darkhour-by-sistavipcorporation/DARKHOUR.XM*
:   The data and the music of the demo.

*/usr/share/darkhour-by-sistavipcorporation/darkhour-by-sistavipcorporation.conf*
:   The DOSBox-X configuration used by the launcher.

*$XDG_RUNTIME_DIR/darkhour-by-sistavipcorporation*
:   The working directory private to the user, with links to the files
    of the demo, mounted by DOSBox-X and removed when it quits.

# INFOS
https://www.pouet.net/prod.php?which=20543

# BUGS
No known bugs.

# SEE ALSO
**dosbox-x**(1)

# AUTHORS
The demo was made by Key-Real of Sista Vip Corporation.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
