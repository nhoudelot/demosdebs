% testament-by-pyrotech-win32(6) Testament User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Pyrotech
% 2026-12-09

# NAME
testament-by-pyrotech-win32 - launcher for the Testament demo by Pyrotech

# SYNOPSIS
**testament-by-pyrotech-win32** [**\--help** | **\--version**]

# DESCRIPTION
**testament-by-pyrotech-win32** starts *Testament*, a Windows demo by
Pyrotech, entered in the combined demo compo at Assembly 2001 but not
shown. This is the party version.

The Windows executable is run with **wine**(1), in the Wine prefix
*~/.wine*, and draws with the Direct3D 8 of Wine. The demo starts at
once, in full screen at 640x480, without configuration window.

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
    Example: `APP_RES=800x600 testament-by-pyrotech-win32`

**APP_NOKEEPRATIO**
:   When set to any value, do not use gamescope: the demo switches the
    screen to 640x480.

# FILES
*/usr/share/win32/apps/testament-by-pyrotech-win32/*
:   The demo files: Testament.exe, Testament.mp3 (the music), the
    textures (*.dds) and the scenes directory.

*/etc/testament-by-pyrotech-win32.conf*
:   Name, description and executable of the demo, read by the launcher.

# BUGS
Without gamescope, the screen switches to 640x480, and if the demo is
killed, the screen can stay in that mode: restore it with **xrandr**(1).

# SEE ALSO
**wine**(1), **gamescope**(1), https://www.pouet.net/prod.php?which=59681

# AUTHORS
Testament was made by Pyrotech: code by ftn and Aspect, music by
Outrider, graphics by Harlequin and Infernal, 3D by Hoax and Xz17.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
