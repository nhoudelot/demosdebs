% solex-by-oxygene(6) Solex User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Oxygene
% 2026-12-05

# NAME
solex-by-oxygene - run the MS-DOS intro Solex by Oxygene in DOSBox-X

# SYNOPSIS
**solex-by-oxygene** [**\-\-window** | **\-\-fullscreen** | **\-\-debug** | **\-\-version** | **\-\-help**]

# DESCRIPTION
**Solex**, "how to draw a line (part 2)", is an intro for MS-DOS made
by the French group Oxygene. It was first meant for the intro
competition of Wired 1996, and was released in November 1996 with a few
graphic improvements, as the last production of the group. Its music,
"Oddity", is played by the MIDAS Sound System 0.50a.

Code: Oxbab. 3D graphics: Spiral, Mon. Soundtrack: Clawz.

**solex-by-oxygene** starts the intro in DOSBox-X, with an emulated
Gravis UltraSound at port 240h and the CPU speed set to the maximum.
The intro first shows the setup menu of MIDAS: the launcher keeps the
detected card and chooses the 16-bit stereo output with the
**AUTOTYPE** command of DOSBox-X. DOSBox-X quits at the end of the
intro.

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
    **O_SOLEX** to start it, then answer the setup menu of MIDAS.

**\-\-version**
:   Display the launcher name and the copyright information, then exit.

**\-\-help**
:   Display help for the command and exit.

# FILES
*/usr/share/solex-by-oxygene/O_SOLEX.EXE*
:   The MS-DOS executable of the intro, with the DOS/32A extender.

*/usr/share/solex-by-oxygene/ODDITY.XM*
:   The music of the intro.

*/usr/share/solex-by-oxygene/solex-by-oxygene.conf*
:   The DOSBox-X configuration used by the launcher.

*/usr/share/doc/solex-by-oxygene/SOLEX.TXT*
:   The text released with the intro.

# INFOS
https://www.pouet.net/prod.php?which=3036

# BUGS
No known bugs.

# SEE ALSO
**dosbox-x**(1)

# AUTHORS
The intro was made by Oxygene. This product uses DOS/32 Advanced DOS
Extender technology.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
