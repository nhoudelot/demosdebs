% fairplaytothequeen-by-candela-win32(6) Fair play to the queen User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Candela
% 2026-12-09

# NAME
fairplaytothequeen-by-candela-win32 - launcher for the Fair play to the queen demo by Candela

# SYNOPSIS
**fairplaytothequeen-by-candela-win32** [**\--help** | **\--version**]

# DESCRIPTION
**fairplaytothequeen-by-candela-win32** starts *Fair play to the queen*,
a Windows demo by Candela, ranked 1st in the combined demo competition at
Birdie 15 in 2005. It celebrates the 10th anniversary of Candela, and is
their first demo.

The Windows executable is run with **wine**(1), in the Wine prefix
*~/.wine*, and draws with OpenGL. The demo has no configuration window:
it starts at once and switches the screen to 640x480 in full screen.

When **gamescope**(1) is installed, the demo runs inside gamescope with a
640x480 screen. Gamescope shows it in full screen with its 4:3 aspect
ratio kept (black borders), without changing the screen mode.

Without option, the demo is started.

# OPTIONS
**\--help**
:   Display the help and exit.

**\--version**
:   Display the name of the launcher and the copyright of the demo, then exit.

# ENVIRONMENT
**APP_RES**=*width*x*height*
:   Start the demo in a Wine virtual desktop of this size, without
    gamescope. The demo resizes the virtual desktop to 640x480.
    Example: `APP_RES=640x480 fairplaytothequeen-by-candela-win32`

**APP_NOKEEPRATIO**
:   When set to any value, do not use gamescope: the demo switches the
    screen to 640x480 itself.

# FILES
*/usr/share/win32/apps/fairplaytothequeen-by-candela-win32/*
:   The demo files: queen.exe and the data directory. fmod.dll is a link
    to the FMOD 3.75 DLL of the fmoddll375-win32 package.

*/etc/fairplaytothequeen-by-candela-win32.conf*
:   Name, description and executable of the demo, read by the launcher.

# BUGS
Without gamescope, the screen switches to 640x480, and if the demo is
killed, the screen can stay in that mode: restore it with **xrandr**(1).

The demo was written for a GeForce 6800 graphics card (party version).

# SEE ALSO
**wine**(1), **gamescope**(1), https://www.pouet.net/prod.php?which=17088

# AUTHORS
Fair play to the queen was made by Candela: music by teetow, code by
matricks and phobos, levels by red com, robot by mad.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
