% stars-wondersoftheworld-by-noon(6) Stars: Wonders of the World User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,NoooN
% 2026-12-05

# NAME
stars-wondersoftheworld-by-noon - run the MS-DOS demo Stars: Wonders of the World by NoooN in DOSBox-X

# SYNOPSIS
**stars-wondersoftheworld-by-noon** [**\-\-window** | **\-\-fullscreen** | **\-\-debug** | **\-\-version** | **\-\-help**]

# DESCRIPTION
**Stars: Wonders of the World** is a demo for MS-DOS made by the French
group NoooN for the Assembly 1995 party, held in Helsinki, where it won
the PC demo competition. It runs in protected mode with PMODE 3.07 by
Tran, and its music needs a Gravis UltraSound.

System and special effects: Karl. 3D motion and vertices: Barti.
Script and pixels: Ra. Music: Groo. Sound: LCA.

**stars-wondersoftheworld-by-noon** copies STARS.EXE to a working
directory of the user (the demo writes into its own executable), then
starts the demo in DOSBox-X, with an emulated Gravis UltraSound at port
240h and the CPU speed set to the maximum. DOSBox-X quits at the end of
the demo.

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
    **STARS** to start it.

**\-\-version**
:   Display the launcher name and the copyright information, then exit.

**\-\-help**
:   Display help for the command and exit.

# FILES
*/usr/share/stars-wondersoftheworld-by-noon/STARS.EXE.init*
:   The MS-DOS executable of the demo, with its data, copied to the
    working directory.

*/usr/share/stars-wondersoftheworld-by-noon/stars-wondersoftheworld-by-noon.conf*
:   The DOSBox-X configuration used by the launcher.

*$XDG_RUNTIME_DIR/stars-wondersoftheworld-by-noon/*
:   The working directory of the demo, removed when DOSBox-X quits.

*/usr/share/doc/stars-wondersoftheworld-by-noon/STARS.NFO*
:   The text released with the demo.

# INFOS
https://www.pouet.net/prod.php?which=301

# BUGS
No known bugs.

# SEE ALSO
**dosbox-x**(1)

# AUTHORS
The demo was made by NoooN.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
