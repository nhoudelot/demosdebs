% exine-by-anarchy(6) Exine User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Anarchy
% 2026-12-05

# NAME
exine-by-anarchy - run the MS-DOS demo Exine by Anarchy in DOSBox-X

# SYNOPSIS
**exine-by-anarchy** [**\-\-window** | **\-\-fullscreen** | **\-\-debug** | **\-\-version** | **\-\-help**]

# DESCRIPTION
**Exine** is a demo for MS-DOS made by the group Anarchy for the
Volcanic 1996 party, where it ranked 2nd in the combined demo
competition. It runs on the "Extended Operating System" 2.19 of Anarchy
(protected mode, music replayer and unpacker), and its music needs a
Gravis UltraSound.

Code: Ice (Daniel Groth). Music: Tom.

**exine-by-anarchy** starts the demo in DOSBox-X, with an emulated
Gravis UltraSound at port 240h and the CPU speed set to the maximum,
with the command line of RUNME.BAT (**EXINE /debug0**). After loading,
the demo asks for the screen ("Tritube Projector" or "Usual Monitor"):
the launcher answers **B** (Usual Monitor) with the **AUTOTYPE** command
of DOSBox-X. DOSBox-X quits at the end of the demo.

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
    **EXINE /debug0** to start it, then **B** at the screen prompt.

**\-\-version**
:   Display the launcher name and the copyright information, then exit.

**\-\-help**
:   Display help for the command and exit.

# FILES
*/usr/share/exine-by-anarchy/EXINE.EXE*
:   The MS-DOS executable of the demo, with its data.

*/usr/share/exine-by-anarchy/exine-by-anarchy.conf*
:   The DOSBox-X configuration used by the launcher.

*/usr/share/doc/exine-by-anarchy/RUNME.BAT*
:   The batch file released with the demo, with its notes.

# INFOS
https://www.pouet.net/prod.php?which=57895

# BUGS
No known bugs.

# SEE ALSO
**dosbox-x**(1)

# AUTHORS
The demo was made by Anarchy.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
