% liquidwen-by-haujobb-win32(6) Liquid... Wen? User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Haujobb
% 2026-12-09

# NAME
liquidwen-by-haujobb-win32 - launcher for the Liquid... Wen? demo by Haujobb

# SYNOPSIS
**liquidwen-by-haujobb-win32** [**\--help** | **\--version**]

# DESCRIPTION
**liquidwen-by-haujobb-win32** starts *Liquid... Wen?*, a Windows demo
by Haujobb, winner of the combined demo compo at Assembly 2002.

The Windows executable is run with **wine**(1), in the Wine prefix
*~/.wine*, and draws with OpenGL. There is no configuration window: the
demo starts directly in full screen at 640x480, after a loading screen.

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
    Example: `APP_RES=640x480 liquidwen-by-haujobb-win32`

**APP_NOKEEPRATIO**
:   When set to any value, do not use gamescope: the demo switches the
    screen to 640x480.

# FILES
*/usr/share/win32/apps/liquidwen-by-haujobb-win32/*
:   The demo files: liquid.exe, liquid.wen, the data directory, the link
    BASS.DLL to the BASS 1.6a library of the bassdll16a-win32 package and
    the link ijl11.dll to the Intel JPEG Library 1.1.2 of the
    ijldll112-win32 package.

*/etc/liquidwen-by-haujobb-win32.conf*
:   Name, description and executable of the demo, read by the launcher.

# BUGS
The archive is the party version, described by its authors as a
"prebugfixed version released in hurry after the party"; no final
version was released.

Without gamescope, the screen switches to 640x480, stretched to the
whole width of a 16:9 screen by some drivers, and if the demo is killed,
the screen can stay in that mode: restore it with **xrandr**(1).

# SEE ALSO
**wine**(1), **gamescope**(1), https://www.pouet.net/prod.php?which=7130

# AUTHORS
Liquid... Wen? was made by Haujobb: Visualice, Cynic, Droid, Vic and
Kimmo S.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
