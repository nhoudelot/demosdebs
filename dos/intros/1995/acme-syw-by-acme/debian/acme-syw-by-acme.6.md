% acme-syw-by-acme(6) ACME Smoke Yellow Weed User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Acme
% 2026-12-03

# NAME
acme-syw-by-acme - run the MS-DOS intro Smoke Yellow Weed by Acme in DOSBox-X

# SYNOPSIS
**acme-syw-by-acme** [**\-\-window** | **\-\-fullscreen** | **\-\-debug** | **\-\-version** | **\-\-help**]

# DESCRIPTION
**Smoke Yellow Weed** (SYW) is a 64k intro for MS-DOS released by Acme
in July 1995. It ranked 1st in the PC 64k intro competition at
Somewhere in Holland 1995. The music is played by PolyPlayer 2.0 by
Lone Ranger/Acme, and needs a Gravis UltraSound.

**acme-syw-by-acme** starts the intro in DOSBox-X, with an emulated
Gravis UltraSound and the CPU speed set to the maximum. DOSBox-X quits
at the end of the intro.

Press **Esc** to stop the intro. DOSBox-X starts in full screen,
without its menu bar. **F12+F** toggles full screen and **Ctrl+F9**
quits.

# OPTIONS
Only one option can be given.

**\-\-window**
:   Start the intro in a window.

**\-\-fullscreen**
:   Start the intro in full screen (the default).

**\-\-debug**
:   Start DOSBox-X on the drive of the intro, without running it.

**\-\-version**
:   Display the launcher name and the copyright information, then exit.

**\-\-help**
:   Display help for the command and exit.

# FILES
*/usr/share/acme-syw-by-acme/ACME-SYW.EXE*
:   The MS-DOS executable of the intro.

*/usr/share/acme-syw-by-acme/acme-syw-by-acme.conf*
:   The DOSBox-X configuration used by the launcher.

# INFOS
https://www.pouet.net/prod.php?which=2454

# BUGS
No known bugs.

# SEE ALSO
**dosbox-x**(1)

# AUTHORS
The intro was made by Acme.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
