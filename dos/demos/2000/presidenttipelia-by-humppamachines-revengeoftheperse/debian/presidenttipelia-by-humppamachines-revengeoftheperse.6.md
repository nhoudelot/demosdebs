% presidenttipelia-by-humppamachines-revengeoftheperse(6) presidenttipeliä User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Humppamachines & Revenge The Perse
% 2026-12-05

# NAME
presidenttipelia-by-humppamachines-revengeoftheperse - run the MS-DOS demo presidenttipeliä by Humppamachines and Revenge The Perse in DOSBox-X

# SYNOPSIS
**presidenttipelia-by-humppamachines-revengeoftheperse** [**\-\-window** | **\-\-fullscreen** | **\-\-debug** | **\-\-version** | **\-\-help**]

# DESCRIPTION
**presidenttipeliä** ("the president game") is a demo for MS-DOS made
by the Finnish groups Humppamachines and Revenge The Perse, featuring
Mankeli, about the Finnish presidential election of 2000. It ranked 9th
in the PC demo competition of Elevator 2000. The music is played by
MIDAS on a Gravis UltraSound or a Sound Blaster.

Code and graphics: hasisjuna (Revenge The Perse), a.k.a. humppa-peke
(Humppamachines). Music: "hammaspeikkohumppa" (part 1) by humppa-peke,
"politiikkaa" (part 2) by kummitusmuna (Mankeli).

**presidenttipelia-by-humppamachines-revengeoftheperse** starts the
demo in DOSBox-X, with an emulated Gravis UltraSound and the CPU speed
set to the maximum. The sound setup saved in MIDAS.CFG selects the
Gravis UltraSound at port 240h. DOSBox-X quits at the end of the demo,
after about two minutes.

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
    **PRESIDEN** to start it.

**\-\-version**
:   Display the launcher name and the copyright information, then exit.

**\-\-help**
:   Display help for the command and exit.

# FILES
*/usr/share/presidenttipelia-by-humppamachines-revengeoftheperse/PRESIDEN.EXE*
:   The MS-DOS executable of the demo, with its data.

*/usr/share/presidenttipelia-by-humppamachines-revengeoftheperse/PRESIDEN.S3M*
:   The music of the demo.

*/usr/share/presidenttipelia-by-humppamachines-revengeoftheperse/MIDAS.CFG*
:   The sound setup of MIDAS: Gravis UltraSound at port 240h.

*/usr/share/presidenttipelia-by-humppamachines-revengeoftheperse/presidenttipelia-by-humppamachines-revengeoftheperse.conf*
:   The DOSBox-X configuration used by the launcher.

# INFOS
https://www.pouet.net/prod.php?which=4728

# BUGS
No known bugs.

# SEE ALSO
**dosbox-x**(1)

# AUTHORS
The demo was made by Humppamachines and Revenge The Perse.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
