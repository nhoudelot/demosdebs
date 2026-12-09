% haugyjobb-by-astral-win32(6) HAUgyJOBB User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Astral
% 2026-12-08

# NAME
haugyjobb-by-astral-win32 - launcher for the HAUgyJOBB demo by Astral

# SYNOPSIS
**haugyjobb-by-astral-win32** [**\--help** | **\--version**]

# DESCRIPTION
**haugyjobb-by-astral-win32** starts *HAUgyJOBB*, a Windows demo by
Astral, a parody of the Haujobb demos of Mekka & Symposium 2000, ranked
1st in the PC demo compo at FLaG 2000.

The Windows executable is run with **wine**(1), in the Wine prefix
*~/.wine*, and draws with OpenGL. The demo has no configuration window:
it starts directly in full screen.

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
    Example: `APP_RES=800x600 haugyjobb-by-astral-win32`

**APP_NOKEEPRATIO**
:   When set to any value, do not use gamescope: the demo changes the
    screen mode itself.

# FILES
*/usr/share/win32/apps/haugyjobb-by-astral-win32/*
:   The demo files: demo-win.exe, astral.scr, logo.vec, haugyjobb.mp3 and
    the maps and scenes directories.

*/etc/haugyjobb-by-astral-win32.conf*
:   Name, description and executable of the demo, read by the launcher.

# BUGS
With Wine, the picture quickly jumps back and forth during the demo,
with or without gamescope, and also on a single processor. System Apoc,
made by Astral with the same engine, does the same.

Without gamescope, the demo changes the screen mode, and if it is
killed, the screen can stay in that mode: restore it with **xrandr**(1).

# SEE ALSO
**wine**(1), **gamescope**(1), **systemapoc-by-astral-win32**(6),
https://www.pouet.net/prod.php?which=299

# AUTHORS
HAUgyJOBB was made by Astral: code by Arpi and Strepto, graphics by
Magicboy and Partikle, modelling by Wad, music by TowerX.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
