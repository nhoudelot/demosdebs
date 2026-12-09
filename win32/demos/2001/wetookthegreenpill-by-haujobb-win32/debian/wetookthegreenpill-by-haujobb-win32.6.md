% wetookthegreenpill-by-haujobb-win32(6) (we took the) greenpill User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Haujobb
% 2026-12-09

# NAME
wetookthegreenpill-by-haujobb-win32 - launcher for the (we took the) greenpill demo by Haujobb

# SYNOPSIS
**wetookthegreenpill-by-haujobb-win32** [**\--help** | **\--version**]

# DESCRIPTION
**wetookthegreenpill-by-haujobb-win32** starts *(we took the)
greenpill*, a Windows demo by Haujobb, ranked 14th in the combined demo
compo at Assembly 2001.

The Windows executable is run with **wine**(1), in the Wine prefix
*~/.wine*, and draws with OpenGL. A configuration window opens first:
choose a full screen resolution (640x480, 800x600 or 1024x768) or the
window mode, optionally the loop mode, then click "Run Demo".

When **gamescope**(1) is installed, the demo runs inside gamescope with a
1024x768 screen, which gamescope shows in full screen with its 4:3 aspect
ratio kept (black borders), without changing the screen mode. A smaller
resolution is enlarged by gamescope.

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
    Example: `APP_RES=1024x768 wetookthegreenpill-by-haujobb-win32`

**APP_NOKEEPRATIO**
:   When set to any value, do not use gamescope: the demo switches the
    screen to the resolution chosen in the configuration window.

# FILES
*/usr/share/win32/apps/wetookthegreenpill-by-haujobb-win32/*
:   The demo files: we.exe, the data directory, the link BASS.DLL to the
    BASS 0.8a library of the bassdll08a-win32 package and the link
    ijl11.dll to the Intel JPEG Library 1.1.2 of the ijldll112-win32
    package.

*/etc/wetookthegreenpill-by-haujobb-win32.conf*
:   Name, description and executable of the demo, read by the launcher.

# BUGS
Without gamescope, the screen switches to the chosen resolution, and if
the demo is killed, the screen can stay in that mode: restore it with
**xrandr**(1).

# SEE ALSO
**wine**(1), **gamescope**(1), https://www.pouet.net/prod.php?which=3292

# AUTHORS
(we took the) greenpill was made by Haujobb: code by Droid, graphics by
Visualice, music by Xhale.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
