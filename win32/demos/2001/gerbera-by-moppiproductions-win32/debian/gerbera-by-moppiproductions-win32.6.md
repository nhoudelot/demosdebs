% gerbera-by-moppiproductions-win32(6) gerbera User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Moppi Productions
% 2026-12-09

# NAME
gerbera-by-moppiproductions-win32 - launcher for the gerbera demo by Moppi Productions

# SYNOPSIS
**gerbera-by-moppiproductions-win32** [**\--help** | **\--version**]

# DESCRIPTION
**gerbera-by-moppiproductions-win32** starts *gerbera*, a Windows demo by
Moppi Productions, ranked 2nd in the combined demo compo at Assembly
2001.

The Windows executable, the player of the Demopaja demo system, is run
with **wine**(1), in the Wine prefix *~/.wine*, and draws with OpenGL. A
small window opens first: keep "Fullscreen" ticked and click "Play".
The demo runs in 640x480.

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
    Example: `APP_RES=1024x768 gerbera-by-moppiproductions-win32`

**APP_NOKEEPRATIO**
:   When set to any value, do not use gamescope: the demo switches the
    screen to 640x480.

# FILES
*/usr/share/win32/apps/gerbera-by-moppiproductions-win32/*
:   The demo files: PajaPlayer.exe, gerbera.dat, final_001.mp3, the
    plugins directory, fmod.dll, the FMOD 3.3 sound library, and the link
    ijl11.dll to the Intel JPEG Library 1.1.2 of the ijldll112-win32
    package.

*/etc/gerbera-by-moppiproductions-win32.conf*
:   Name, description and executable of the demo, read by the launcher.

# BUGS
Without gamescope, the screen switches to 640x480, and if the demo is
killed, the screen can stay in that mode: restore it with **xrandr**(1).

# SEE ALSO
**wine**(1), **gamescope**(1), https://www.pouet.net/prod.php?which=3286

# AUTHORS
gerbera was made by Moppi Productions: code, modelling and design by
Memon, 3D graphics and design by Gstep, music and design by Sumo Lounge.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
