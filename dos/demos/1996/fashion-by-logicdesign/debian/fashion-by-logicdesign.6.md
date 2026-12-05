% fashion-by-logicdesign(6) Fashion User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Logic Design
% 2026-12-05

# NAME
fashion-by-logicdesign - run the MS-DOS demo Fashion by Logic Design in DOSBox-X

# SYNOPSIS
**fashion-by-logicdesign** [**\-\-window** | **\-\-fullscreen** | **\-\-debug** | **\-\-version** | **\-\-help**]

# DESCRIPTION
**Fashion** is a demo for MS-DOS made by the Dutch group Logic Design,
first planned for The Party 1995 and released on 7 April 1996 at the
X 1996 party, where it won the demo competition. Its music needs a
Gravis UltraSound.

Code: Jace, Balance. Graphics: Danny, Lowlife. Music: Jenkins, Rogue.

**fashion-by-logicdesign** starts the demo in DOSBox-X, with an
emulated Gravis UltraSound at port 240h and the CPU speed set to the
maximum. The demo first asks "Do you want [B]igscreen mode or [M]onitor
mode?": the launcher answers **M** with the **AUTOTYPE** command of
DOSBox-X. DOSBox-X quits at the end of the demo.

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
    **FASHION** to start it, then **M** or **B**.

**\-\-version**
:   Display the launcher name and the copyright information, then exit.

**\-\-help**
:   Display help for the command and exit.

# FILES
*/usr/share/fashion-by-logicdesign/FASHION.EXE*
:   The MS-DOS executable of the demo, with its data.

*/usr/share/fashion-by-logicdesign/fashion-by-logicdesign.conf*
:   The DOSBox-X configuration used by the launcher.

*/usr/share/doc/fashion-by-logicdesign/FASHION.DOC*
:   The text released with the demo.

# INFOS
https://www.pouet.net/prod.php?which=73

# BUGS
No known bugs.

# SEE ALSO
**dosbox-x**(1)

# AUTHORS
The demo was made by Logic Design.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
