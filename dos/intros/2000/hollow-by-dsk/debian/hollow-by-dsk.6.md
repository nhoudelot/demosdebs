% hollow-by-dsk(6) Hollow User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,dSK!
% 2026-12-04

# NAME
hollow-by-dsk - run the MS-DOS intro Hollow by dSK! in DOSBox-X

# SYNOPSIS
**hollow-by-dsk** [**\-\-window** | **\-\-fullscreen** | **\-\-debug** | **\-\-version** | **\-\-help**]

# DESCRIPTION
**Hollow** is a 64k intro for MS-DOS made by the Spanish group dSK!. It
ranked 3rd in the 64k intro competition of Fallas Party 2000. This is
the party version. The music needs a Gravis UltraSound.

Code: Shine. Music: Acidbeat.

**hollow-by-dsk** starts the intro in DOSBox-X, with an emulated Gravis
UltraSound, 64 MB of memory and the CPU speed set to the maximum.
DOSBox-X quits at the end of the intro.

DOSBox-X starts in full screen, without its menu bar. **F12+F**
toggles full screen and **Ctrl+F9** quits.

# OPTIONS
Only one option can be given.

**\-\-window**
:   Start the intro in a window.

**\-\-fullscreen**
:   Start the intro in full screen (the default).

**\-\-debug**
:   Start DOSBox-X on the drive of the intro, without running it. Type
    **HOLLOW** to start it. The Sound Blaster version is started with
    **CD SB** then **HOLLOWSB**.

**\-\-version**
:   Display the launcher name and the copyright information, then exit.

**\-\-help**
:   Display help for the command and exit.

# FILES
*/usr/share/hollow-by-dsk/HOLLOW.EXE*
:   The MS-DOS executable of the intro.

*/usr/share/hollow-by-dsk/Sb/HOLLOWSB.EXE*
:   The Sound Blaster version of the intro, with its music
    *HOLLOW.XM*.

*/usr/share/hollow-by-dsk/hollow-by-dsk.conf*
:   The DOSBox-X configuration used by the launcher.

*/usr/share/doc/hollow-by-dsk/HOLLOW.NFO*
:   The text released with the intro.

# INFOS
https://www.pouet.net/prod.php?which=539

# BUGS
No known bugs.

# SEE ALSO
**dosbox-x**(1)

# AUTHORS
The intro was made by dSK!.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
