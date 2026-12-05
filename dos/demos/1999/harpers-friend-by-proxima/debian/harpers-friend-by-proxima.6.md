% harpers-friend-by-proxima(6) Harper's Friend User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Proxima
% 2026-12-05

# NAME
harpers-friend-by-proxima - run the MS-DOS demo Harper's Friend by Proxima in DOSBox-X

# SYNOPSIS
**harpers-friend-by-proxima** [**\-\-window** | **\-\-fullscreen** | **\-\-debug** | **\-\-version** | **\-\-help**]

# DESCRIPTION
**Harper's Friend** is a VGA demo for MS-DOS made by the group Proxima,
ranked 10th in the PC demo competition of The Gathering 1999. The music
is played by MIDAS on a Gravis UltraSound or a Sound Blaster.

Code: theo. Graphics: 720. Music: oce. Additional graphics: sunday.

**harpers-friend-by-proxima** starts the demo in DOSBox-X, with an
emulated Gravis UltraSound and the CPU speed set to the maximum. After
the memory manager message (about 12 seconds), the launcher answers the
sound setup of MIDAS (Gravis UltraSound, port 240h, 16-bit stereo).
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
    **DEMO** to start it, then choose the sound card in the setup of
    MIDAS.

**\-\-version**
:   Display the launcher name and the copyright information, then exit.

**\-\-help**
:   Display help for the command and exit.

# FILES
*/usr/share/harpers-friend-by-proxima/DEMO.EXE.init*
:   The MS-DOS executable of the demo, with its data. It opens itself in
    read-write mode: the launcher puts a writable copy, named DEMO.EXE,
    in a working directory private to the user,
    *$XDG_RUNTIME_DIR/harpers-friend-by-proxima*, removed when DOSBox-X
    quits.

*/usr/share/harpers-friend-by-proxima/harpers-friend-by-proxima.conf*
:   The DOSBox-X configuration used by the launcher.

# INFOS
https://www.pouet.net/prod.php?which=59014

# BUGS
No known bugs.

# SEE ALSO
**dosbox-x**(1)

# AUTHORS
The demo was made by Proxima.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
