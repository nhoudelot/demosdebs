% machineofmadness-by-dublus(6) Machines of Madness User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Dubius
% 2026-12-05

# NAME
machineofmadness-by-dublus - run the MS-DOS demo Machines of Madness by Dubius in DOSBox-X

# SYNOPSIS
**machineofmadness-by-dublus** [**\-\-window** | **\-\-fullscreen** | **\-\-debug** | **\-\-version** | **\-\-help**]

# DESCRIPTION
**Machines of Madness** is a demo for MS-DOS made by the Finnish group
Dubius for the Assembly 1996 party, held in Helsinki, where it won the
PC demo competition. Its 3D engine shows shadowed scenes modelled in 3D
Studio, and its music player supports the Gravis UltraSound. The name
of the package keeps the old spelling "dublus" of the group.

Code, vector engine and music player: Tremor. Music: Nitro. Graphics
and fonts: Tonic. 3D modelling: Tremor, Nitro, Sol.

**machineofmadness-by-dublus** starts the demo in DOSBox-X, with an
emulated Gravis UltraSound at port 240h and the CPU speed set to the
maximum. The screen stays black for a few seconds while the demo loads.
DOSBox-X quits at the end of the demo.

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
    **MACHINES** to start it.

**\-\-version**
:   Display the launcher name and the copyright information, then exit.

**\-\-help**
:   Display help for the command and exit.

# FILES
*/usr/share/machineofmadness-by-dublus/MACHINES.EXE*
:   The MS-DOS executable of the demo, with the DOS/32A extender.

*/usr/share/machineofmadness-by-dublus/MACHINES.DAT*
:   The data and the music of the demo.

*/usr/share/machineofmadness-by-dublus/machineofmadness-by-dublus.conf*
:   The DOSBox-X configuration used by the launcher.

*/usr/share/doc/machineofmadness-by-dublus/MACHINES.NFO*
:   The text released with the demo.

# INFOS
https://www.pouet.net/prod.php?which=312

# BUGS
No known bugs.

# SEE ALSO
**dosbox-x**(1)

# AUTHORS
The demo was made by Dubius. This product uses DOS/32 Advanced DOS
Extender technology.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
