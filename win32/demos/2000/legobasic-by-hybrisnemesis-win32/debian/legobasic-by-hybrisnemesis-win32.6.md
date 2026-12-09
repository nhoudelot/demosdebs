% legobasic-by-hybrisnemesis-win32(6) LEGO Basics User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Hybris/NEMESIS
% 2026-12-08

# NAME
legobasic-by-hybrisnemesis-win32 - launcher for the LEGO Basics demo by Hybris/NEMESIS

# SYNOPSIS
**legobasic-by-hybrisnemesis-win32** [**\--help** | **\--version**]

# DESCRIPTION
**legobasic-by-hybrisnemesis-win32** starts *LEGO Basics* (final version
1.2), a Windows demo by Hybris/NEMESIS, ranked 2nd in the PC demo compo
at The Party 2000.

The Windows executable is run with **wine**(1), in the Wine prefix
*~/.wine*, and draws with OpenGL through SDL. The demo has no
configuration window: it starts directly in full screen in 800x600.

When **gamescope**(1) is installed, the demo runs inside gamescope with an
800x600 screen, which gamescope shows in full screen with its 4:3 aspect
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
    Example: `APP_RES=800x600 legobasic-by-hybrisnemesis-win32`

**APP_NOKEEPRATIO**
:   When set to any value, do not use gamescope: the demo switches the
    screen to 800x600 itself.

# FILES
*/usr/share/win32/apps/legobasic-by-hybrisnemesis-win32/*
:   The demo files: LEGOBasics.exe, SDL.dll, fmod.dll (FMOD 3.21), the
    expat library (xmlparse.dll, xmltok.dll), the models (\*.x3d), the
    pictures (\*.jpg, heigh.bmp), LegoBasics.xmo and mixdown.mp3.

*/etc/legobasic-by-hybrisnemesis-win32.conf*
:   Name, description and executable of the demo, read by the launcher.

# BUGS
Without gamescope, the screen switches to 800x600, and if the demo is
killed, the screen can stay in that mode: restore it with **xrandr**(1).

# SEE ALSO
**wine**(1), **gamescope**(1), https://www.pouet.net/prod.php?which=1323

# AUTHORS
LEGO Basics was made by Hybris/NEMESIS.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
