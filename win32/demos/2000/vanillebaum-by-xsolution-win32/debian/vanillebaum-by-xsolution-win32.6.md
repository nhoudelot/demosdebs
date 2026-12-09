% vanillebaum-by-xsolution-win32(6) Vanillebaum User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,xsolution
% 2026-12-08

# NAME
vanillebaum-by-xsolution-win32 - launcher for the Vanillebaum demo by xsolution

# SYNOPSIS
**vanillebaum-by-xsolution-win32** [**\--help** | **\--version**]

# DESCRIPTION
**vanillebaum-by-xsolution-win32** starts *Vanillebaum* (party release),
a Windows demo by xsolution, ranked 18th in the PC demo compo at Mekka &
Symposium 2000.

The Windows executable is run with **wine**(1), in the Wine prefix
*~/.wine*, and draws with OpenGL. The demo first asks "Switch to
Fullscreen?": answer "Yes" for full screen, "No" for a window.

When **gamescope**(1) is installed, the demo runs inside gamescope with a
640x480 screen, which gamescope shows in full screen with its 4:3 aspect
ratio kept (black borders), without changing the screen mode. Answer
"Yes" there.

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
    Example: `APP_RES=800x600 vanillebaum-by-xsolution-win32`

**APP_NOKEEPRATIO**
:   When set to any value, do not use gamescope: in full screen, the demo
    changes the screen mode itself.

# FILES
*/usr/share/win32/apps/vanillebaum-by-xsolution-win32/*
:   The demo files: vanillebaum.exe, which contains all the data, the link
    BASS.DLL to the BASS 0.8a library of the bassdll08a-win32 package and
    the link ijl11.dll to the Intel JPEG Library 1.1.2 of the
    ijldll112-win32 package.

*/etc/vanillebaum-by-xsolution-win32.conf*
:   Name, description and executable of the demo, read by the launcher.

# BUGS
Without gamescope, the full screen mode changes the screen mode, and if
the demo is killed, the screen can stay in that mode: restore it with
**xrandr**(1).

# SEE ALSO
**wine**(1), **gamescope**(1), https://www.pouet.net/prod.php?which=5100

# AUTHORS
Vanillebaum was made by xsolution.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
