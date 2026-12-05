% muhammad-by-bbagf(6) Muhammad User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Outbreak
% 2026-12-05

# NAME
muhammad-by-bbagf - run the MS-DOS demo Muhammad by Outbreak in DOSBox-X

# SYNOPSIS
**muhammad-by-bbagf** [**\-\-window** | **\-\-fullscreen** | **\-\-debug** | **\-\-version** | **\-\-help**]

# DESCRIPTION
**Muhammad** is a humorous demo for MS-DOS, an unofficial release of the
Swedish group Outbreak, ranked 2nd in the demo competition of Hype 1999
in Malmö. The music is played by the Useless Sound System on a Gravis
UltraSound or a Sound Blaster.

Code: Breakin. Graphics: Grip, Abdullah. Music: Fugue. Vocals and
guitar: Bliss. Camera: Adde.

**muhammad-by-bbagf** starts the demo in DOSBox-X, with an emulated
Gravis UltraSound, 24 MB of memory and the CPU speed set to the maximum.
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
    **MUHAMMAD** to start it.

**\-\-version**
:   Display the launcher name and the copyright information, then exit.

**\-\-help**
:   Display help for the command and exit.

# FILES
*/usr/share/muhammad-by-bbagf/MUHAMMAD.EXE*
:   The MS-DOS executable of the demo.

*/usr/share/muhammad-by-bbagf/MUHAMMAD.DAT*
:   The data and the music of the demo.

*/usr/share/muhammad-by-bbagf/muhammad-by-bbagf.conf*
:   The DOSBox-X configuration used by the launcher.

# INFOS
https://files.scene.org/view/parties/1999/hype99/demo/otb-muha.zip

# BUGS
No known bugs.

# SEE ALSO
**dosbox-x**(1)

# AUTHORS
The demo was made by Outbreak.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
