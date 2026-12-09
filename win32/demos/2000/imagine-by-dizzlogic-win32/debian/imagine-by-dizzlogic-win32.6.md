% imagine-by-dizzlogic-win32(6) Imagine User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Dizzlogic
% 2026-12-08

# NAME
imagine-by-dizzlogic-win32 - launcher for the Imagine demo by Dizzlogic

# SYNOPSIS
**imagine-by-dizzlogic-win32** [**\--help** | **\--version**]

# DESCRIPTION
**imagine-by-dizzlogic-win32** starts *Imagine*, a Windows demo by
Dizzlogic, ranked 11th in the PC 3D accelerated demo compo at Dreamhack
2000.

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
    Example: `APP_RES=800x600 imagine-by-dizzlogic-win32`

**APP_NOKEEPRATIO**
:   When set to any value, do not use gamescope: the demo changes the
    screen mode itself.

# FILES
*/usr/share/win32/apps/imagine-by-dizzlogic-win32/*
:   The demo files: imagine.exe, fmod.dll (FMOD 3.6), imagine.txt and the
    data directory.

*/etc/imagine-by-dizzlogic-win32.conf*
:   Name, description and executable of the demo, read by the launcher.

# BUGS
Without gamescope, the demo changes the screen mode, and if it is
killed, the screen can stay in that mode: restore it with **xrandr**(1).

# SEE ALSO
**wine**(1), **gamescope**(1), https://www.pouet.net/prod.php?which=956

# AUTHORS
Imagine was made by Dizzlogic: code by Mace and Volantiz, graphics by
Jewelaye, Miffo and Volantiz, music by Volantiz.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
