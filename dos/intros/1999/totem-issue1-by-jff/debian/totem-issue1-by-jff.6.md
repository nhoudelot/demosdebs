% totem-issue1-by-jff(6) Totem issue #1 User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Just For Fun
% 2026-12-04

# NAME
totem-issue1-by-jff - run the MS-DOS diskmag Totem issue #1 by Just For Fun in DOSBox-X

# SYNOPSIS
**totem-issue1-by-jff** [**\-\-window** | **\-\-fullscreen** | **\-\-debug** | **\-\-version** | **\-\-help**]

# DESCRIPTION
**Totem issue #1** is "the weird chartsmag by JFF": a diskmag for
MS-DOS made by the French group Just For Fun, released in July 1999,
with the results of a vote of the scene (best groups, coders,
graphicians, musicians, demos, 64k intros, parties... and the worst
ones). It was the first and last issue of Totem.

Code: Cleaner. Graphics: Exocet, Bat (intro logo and rabbit). Music:
Benji. Votes count: Benji and Exocet. VESA library: Revelation VBE by
Babyloon/Revelation. Sound system: USMP by FreddyV/Useless.

**totem-issue1-by-jff** starts the diskmag in DOSBox-X, with an
emulated Sound Blaster 16 and Gravis UltraSound, and the CPU speed set
to the maximum. Use the mouse to read it.

DOSBox-X starts in full screen, without its menu bar. **F12+F**
toggles full screen and **Ctrl+F9** quits.

# OPTIONS
Only one option can be given.

**\-\-window**
:   Start the diskmag in a window.

**\-\-fullscreen**
:   Start the diskmag in full screen (the default).

**\-\-debug**
:   Start DOSBox-X on the drive of the diskmag, without running it. Type
    **TOTEM** to start it.

**\-\-version**
:   Display the launcher name and the copyright information, then exit.

**\-\-help**
:   Display help for the command and exit.

# FILES
*/usr/share/totem-issue1-by-jff/TOTEM.EXE.init*
:   The MS-DOS executable of the diskmag, copied to the working
    directory as TOTEM.EXE, as the diskmag opens it in read-write mode.

*/usr/share/totem-issue1-by-jff/totem-issue1-by-jff.conf*
:   The DOSBox-X configuration used by the launcher.

*$XDG_RUNTIME_DIR/totem-issue1-by-jff/*
:   The working directory of the user mounted as drive X:, with the
    copy of TOTEM.EXE, removed when DOSBox-X quits.

*/usr/share/doc/totem-issue1-by-jff/TOTEM.NFO*
:   The text released with the diskmag.

*/usr/share/doc/totem-issue1-by-jff/HEROIN#2.VOT*
:   The voting form of the diskmag Heroin #2 by Beyond, spread with
    Totem.

# INFOS
https://www.pouet.net/prod.php?which=1480

# BUGS
No known bugs.

# SEE ALSO
**dosbox-x**(1)

# AUTHORS
The diskmag was made by Just For Fun.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
