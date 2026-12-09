% nowhere-by-threestate-win32(6) nowhere User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Threestate
% 2026-12-08

# NAME
nowhere-by-threestate-win32 - launcher for the nowhere demo by Threestate

# SYNOPSIS
**nowhere-by-threestate-win32** [**\--help** | **\--version**]

# DESCRIPTION
**nowhere-by-threestate-win32** starts *nowhere* (patched version), a
Windows demo by Threestate, ranked 2nd in the PC demo compo at Takeover
2000.

The Windows executable is run with **wine**(1), in the Wine prefix
*~/.wine*, and draws with the DirectDraw and Direct3D of Wine. A
configuration window opens first: keep the video card and the pixel
depth, tick "Run the demo in fullscreen", then click "Going Nowhere" to
start the demo ("Going Windows" quits).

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
    Example: `APP_RES=800x600 nowhere-by-threestate-win32`

**APP_NOKEEPRATIO**
:   When set to any value, do not use gamescope: the demo changes the
    screen mode itself.

# FILES
*/usr/share/win32/apps/nowhere-by-threestate-win32/*
:   The demo files: demo.exe, the Axiom and Zeus engine (Axiom.dll,
    Zeus.dll), the scenes (\*.srx), nowhere.stv, sound.vic, entry.nfo and
    the link fmod.dll to the FMOD 3.20a library of the fmoddll320a-win32
    package.

*/etc/nowhere-by-threestate-win32.conf*
:   Name, description and executable of the demo, read by the launcher.

# BUGS
Without gamescope, the demo changes the screen mode, and if it is
killed, the screen can stay in that mode: restore it with **xrandr**(1).

# SEE ALSO
**wine**(1), **gamescope**(1), https://www.pouet.net/prod.php?which=161

# AUTHORS
nowhere was made by Threestate: code by Sagacity and Sarix, design by
Stevie.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
