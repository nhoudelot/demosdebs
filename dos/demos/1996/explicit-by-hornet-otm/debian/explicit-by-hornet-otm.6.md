% explicit-by-hornet-otm(6) Explicit User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Hornet & OTM
% 2026-12-05

# NAME
explicit-by-hornet-otm - run the MS-DOS demo Explicit by Hornet & OTM in DOSBox-X

# SYNOPSIS
**explicit-by-hornet-otm** [**\-\-window** | **\-\-fullscreen** | **\-\-debug** | **\-\-version** | **\-\-help**]

# DESCRIPTION
**Explicit** is a demo for MS-DOS made by the North American groups
Hornet and OTM, released on 2 June 1996 (version 0.97, competition
version) for the NAID 1996 party, where it ranked 3rd in the demo
competition. It is written in Borland Pascal 7 and runs in 16-bit
protected mode. Its music needs a Gravis UltraSound.

Code: Trixter. Graphics: Stony.

**explicit-by-hornet-otm** copies the files of the demo to a working
directory of the user (the demo opens them in read/write mode), then
starts it in DOSBox-X, with an emulated Gravis UltraSound at port 240h
and the CPU speed set to the maximum. The demo first asks for the sound
card, its port, IRQ and DMA: the launcher answers **9** (Gravis
UltraSound) and Enter to the default values with the **AUTOTYPE**
command of DOSBox-X. DOSBox-X quits at the end of the demo.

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
    **EXPLICIT** to start it, then **9** and Enter to the questions of
    the sound setup.

**\-\-version**
:   Display the launcher name and the copyright information, then exit.

**\-\-help**
:   Display help for the command and exit.

# FILES
*/usr/share/explicit-by-hornet-otm/EXPLICIT.EXE*
:   The MS-DOS executable of the demo, with the Borland run-time
    manager RTM.000 and DPMI16BI.000.

*/usr/share/explicit-by-hornet-otm/*
:   The data and the music of the demo.

*/usr/share/explicit-by-hornet-otm/explicit-by-hornet-otm.conf*
:   The DOSBox-X configuration used by the launcher.

*$XDG_RUNTIME_DIR/explicit-by-hornet-otm/*
:   The working directory of the demo, removed when DOSBox-X quits.

# INFOS
https://www.pouet.net/prod.php?which=2500

# BUGS
No known bugs.

# SEE ALSO
**dosbox-x**(1)

# AUTHORS
The demo was made by Hornet & OTM.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
