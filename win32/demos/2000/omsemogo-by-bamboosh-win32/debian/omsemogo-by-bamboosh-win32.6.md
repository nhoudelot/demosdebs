% omsemogo-by-bamboosh-win32(6) omse mogo User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Bamboosh
% 2026-12-08

# NAME
omsemogo-by-bamboosh-win32 - launcher for the omse mogo demo by Bamboosh

# SYNOPSIS
**omsemogo-by-bamboosh-win32** [**\--help** | **\--version**]

# DESCRIPTION
**omsemogo-by-bamboosh-win32** starts *omse mogo*, a Windows demo by
Bamboosh, ranked 2nd in the PC 3D accelerated demo compo at The Gathering
2000.

The Windows executable omsemogo-1024x768.exe, the 1024x768 version of
the demo, is run with **wine**(1), in the Wine prefix *~/.wine*, and
draws with OpenGL. The demo has no configuration window: it starts
directly in full screen, with its own black borders.

When **gamescope**(1) is installed, the demo runs inside gamescope with a
1024x768 screen, which gamescope shows in full screen with its 4:3 aspect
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
    Example: `APP_RES=1024x768 omsemogo-by-bamboosh-win32`

**APP_NOKEEPRATIO**
:   When set to any value, do not use gamescope: the demo switches the
    screen to 1024x768 itself.

# FILES
*/usr/share/win32/apps/omsemogo-by-bamboosh-win32/*
:   The demo files: omsemogo-1024x768.exe, omsemogo-640x480.exe (the
    640x480 version, not used by the launcher), dino.obj, heli.obj and
    VR-WO.IT.

*/etc/omsemogo-by-bamboosh-win32.conf*
:   Name, description and executable of the demo, read by the launcher.

# BUGS
Without gamescope, the screen switches to 1024x768, and if the demo is
killed, the screen can stay in that mode: restore it with **xrandr**(1).

# SEE ALSO
**wine**(1), **gamescope**(1), https://www.pouet.net/prod.php?which=1091

# AUTHORS
omse mogo was made by Bamboosh: code by Intellius, music by
Vermin/Deranged.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
