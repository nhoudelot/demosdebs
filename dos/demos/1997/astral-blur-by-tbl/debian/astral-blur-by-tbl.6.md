% astral-blur-by-tbl(6) Astral Blur User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,The Black Lotus
% 2026-12-05

# NAME
astral-blur-by-tbl - run the MS-DOS demo Astral Blur by The Black Lotus in DOSBox-X

# SYNOPSIS
**astral-blur-by-tbl** [**\-\-window** | **\-\-fullscreen** | **\-\-debug** | **\-\-version** | **\-\-help**]

# DESCRIPTION
**Astral Blur** is a demo for MS-DOS made by The Black Lotus for The
Gathering 1997, held in Hamar (Norway) in March 1997, where it ranked
3rd in the PC demo competition. It runs in a 320x200 high color VESA
mode, with music on the Gravis UltraSound or the Sound Blaster.

The Black Lotus: Nix, Jace, Balance, Wox, Louie, Danny, Lowlife,
Azazel.

**astral-blur-by-tbl** starts the demo in DOSBox-X, with an emulated
Gravis UltraSound at port 240h and the CPU speed set to the maximum.
After checking the VESA modes, the demo asks to press a key to continue
loading: the launcher presses Space with the **AUTOTYPE** command of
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
    **ASTRAL** to start it, then press a key at the prompt, or
    **ASTRAL /H** to list its own options (**/S** for the Sound
    Blaster, **/N** for no sound).

**\-\-version**
:   Display the launcher name and the copyright information, then exit.

**\-\-help**
:   Display help for the command and exit.

# FILES
*/usr/share/astral-blur-by-tbl/ASTRAL.EXE*
:   The MS-DOS executable of the demo, with its data.

*/usr/share/astral-blur-by-tbl/astral-blur-by-tbl.conf*
:   The DOSBox-X configuration used by the launcher.

# INFOS
https://www.pouet.net/prod.php?which=1

# BUGS
No known bugs.

# SEE ALSO
**dosbox-x**(1)

# AUTHORS
The demo was made by The Black Lotus.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
