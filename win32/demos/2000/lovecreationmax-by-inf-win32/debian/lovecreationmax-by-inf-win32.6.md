% lovecreationmax-by-inf-win32(6) love creation MAX User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,inf
% 2026-12-08

# NAME
lovecreationmax-by-inf-win32 - launcher for the love creation MAX demo by inf

# SYNOPSIS
**lovecreationmax-by-inf-win32** [**\--help** | **\--version**]

# DESCRIPTION
**lovecreationmax-by-inf-win32** starts *love creation MAX*, a Windows
demo by inf, ranked 1st in the PC demo compo at The Party 2000.

The Windows executable is run with **wine**(1), in the Wine prefix
*~/.wine*, and draws with OpenGL. A configuration window opens first:
choose the resolution, the frame buffer and depth buffer depths and the
sound output, tick "Fullscreen", then click "Start".

When **gamescope**(1) is installed, the demo runs inside gamescope with a
1024x768 screen, which gamescope shows in full screen with its 4:3 aspect
ratio kept (black borders), without changing the screen mode. Tick
"Fullscreen" and "Use Desktop Settings" there: the demo then keeps the
mode of the gamescope screen.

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
    Example: `APP_RES=1024x768 lovecreationmax-by-inf-win32`

**APP_NOKEEPRATIO**
:   When set to any value, do not use gamescope: the demo switches the
    screen to the resolution chosen in the configuration window.

# FILES
*/usr/share/win32/apps/lovecreationmax-by-inf-win32/*
:   The demo files: love.exe, the data directory and fmod.dll (FMOD 3.6,
    unpacked from UPX when the package is built).

*/etc/lovecreationmax-by-inf-win32.conf*
:   Name, description and executable of the demo, read by the launcher.

# BUGS
In gamescope, when "Use Desktop Settings" is not ticked, the demo changes
the screen mode and gamescope stops, which ends the demo.

Without gamescope, the screen switches to the chosen resolution, and if
the demo is killed, the screen can stay in that mode: restore it with
**xrandr**(1).

# SEE ALSO
**wine**(1), **gamescope**(1), https://www.pouet.net/prod.php?which=1230

# AUTHORS
love creation MAX was made by inf: code by Krav, graphics by Tmk.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
