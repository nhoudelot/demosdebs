% 96-by-damage-win32(6) 96 User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Damage
% 2026-12-08

# NAME
96-by-damage-win32 - launcher for the 96 demo by Damage

# SYNOPSIS
**96-by-damage-win32** [**\--help** | **\--version**]

# DESCRIPTION
**96-by-damage-win32** starts *96*, a Windows demo by Damage, ranked 10th
in the PC demo compo at Mekka & Symposium 2000.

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
    Example: `APP_RES=800x600 96-by-damage-win32`

**APP_NOKEEPRATIO**
:   When set to any value, do not use gamescope: the demo changes the
    screen mode itself.

# FILES
*/usr/share/win32/apps/96-by-damage-win32/*
:   The demo files: 96.EXE, the scenes (\*.ASE, DATA), SOD.MP3 and the
    link BASS.DLL to the BASS 0.8 library of the bassdll08-win32 package.

*/etc/96-by-damage-win32.conf*
:   Name, description and executable of the demo, read by the launcher.

# BUGS
Without gamescope, the demo changes the screen mode, and if it is
killed, the screen can stay in that mode: restore it with **xrandr**(1).

# SEE ALSO
**wine**(1), **gamescope**(1), https://www.pouet.net/prod.php?which=349

# AUTHORS
96 was made by Damage: code by Ther, graphics by Teppo-, music by Biotek
and db_.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
