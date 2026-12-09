% sunkdemo-by-evilninjamob-win32(6) SunkDemo User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Evilninjamob
% 2026-12-08

# NAME
sunkdemo-by-evilninjamob-win32 - launcher for the SunkDemo demo by Evilninjamob

# SYNOPSIS
**sunkdemo-by-evilninjamob-win32** [**\--help** | **\--version**]

# DESCRIPTION
**sunkdemo-by-evilninjamob-win32** starts *SunkDemo*, a Windows demo by
Evilninjamob, ranked 8th in the PC 3D accelerated demo compo at Dreamhack
2000.

The Windows executable is run with **wine**(1), in the Wine prefix
*~/.wine*, and draws with OpenGL. The demo has no configuration window:
it starts directly in full screen in 640x480.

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
    Example: `APP_RES=800x600 sunkdemo-by-evilninjamob-win32`

**APP_NOKEEPRATIO**
:   When set to any value, do not use gamescope: the demo switches the
    screen to 640x480 itself.

# FILES
*/usr/share/win32/apps/sunkdemo-by-evilninjamob-win32/*
:   The demo files: SunkDemo.exe, gaudio1x.dll (its sound library) and
    the data directory.

*/etc/sunkdemo-by-evilninjamob-win32.conf*
:   Name, description and executable of the demo, read by the launcher.

# BUGS
Without gamescope, the screen switches to 640x480, and if the demo is
killed, the screen can stay in that mode: restore it with **xrandr**(1).

# SEE ALSO
**wine**(1), **gamescope**(1), https://www.pouet.net/prod.php?which=6639

# AUTHORS
SunkDemo was made by Evilninjamob.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
