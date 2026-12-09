% mikrostrange-by-haujobb-win32(6) Mikrostrange User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Haujobb
% 2026-12-08

# NAME
mikrostrange-by-haujobb-win32 - launcher for the Mikrostrange demo by Haujobb

# SYNOPSIS
**mikrostrange-by-haujobb-win32** [**\--help** | **\--version**]

# DESCRIPTION
**mikrostrange-by-haujobb-win32** starts *Mikrostrange*, a Windows demo
by Haujobb, ranked 2nd in the PC demo compo at Mekka & Symposium 2000.

The Windows executable fscreen.exe, the full screen version of the demo,
is run with **wine**(1), in the Wine prefix *~/.wine*, and draws with
OpenGL. The demo has no configuration window: it starts directly in full
screen.

When **gamescope**(1) is installed, the demo runs inside gamescope with a
640x480 screen, which gamescope shows in full screen with its 4:3 aspect
ratio kept (black borders), without changing the screen mode.

Without option, the demo is started.

# OPTIONS
**\--help**
:   Display the help and exit.

**\--version**
:   Display the name of the launcher and the copyright of the demo, then exit.

# ENVIRONMENT
**APP_RES**=*width*x*height*
:   Start the demo in a Wine virtual desktop of this size, instead of full
    screen, without gamescope.
    Example: `APP_RES=800x600 mikrostrange-by-haujobb-win32`

**APP_NOKEEPRATIO**
:   When set to any value, do not use gamescope: the demo changes the
    screen mode itself.

# FILES
*/usr/share/win32/apps/mikrostrange-by-haujobb-win32/*
:   The demo files: fscreen.exe (full screen), windowed.exe (in a window,
    not used by the launcher), the data directory, the link bass.dll to
    the BASS 0.8a library of the bassdll08a-win32 package and the link
    ijl11.dll to the Intel JPEG Library 1.1.2 of the ijldll112-win32
    package.

*/etc/mikrostrange-by-haujobb-win32.conf*
:   Name, description and executable of the demo, read by the launcher.

# BUGS
Without gamescope, the demo changes the screen mode, and if it is
killed, the screen can stay in that mode: restore it with **xrandr**(1).

# SEE ALSO
**wine**(1), **gamescope**(1), https://www.pouet.net/prod.php?which=1092

# AUTHORS
Mikrostrange was made by Haujobb: code by Hfr and Cynic, graphics by
Acryl, music by Rtz.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
