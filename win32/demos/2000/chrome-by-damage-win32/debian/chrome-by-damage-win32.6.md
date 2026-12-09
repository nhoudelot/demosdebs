% chrome-by-damage-win32(6) Chrome User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Damage
% 2026-12-08

# NAME
chrome-by-damage-win32 - launcher for the Chrome demo by Damage

# SYNOPSIS
**chrome-by-damage-win32** [**\--help** | **\--version**]

# DESCRIPTION
**chrome-by-damage-win32** starts *Chrome*, a Windows demo by Damage,
ranked 3rd in the PC demo compo at The Party 2000.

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
    Example: `APP_RES=800x600 chrome-by-damage-win32`

**APP_NOKEEPRATIO**
:   When set to any value, do not use gamescope: the demo changes the
    screen mode itself.

# FILES
*/usr/share/win32/apps/chrome-by-damage-win32/*
:   The demo files: chrome.exe, the data directory, kromi.mp3 and the link
    BASS.DLL to the BASS 0.8 library of the bassdll08-win32 package.

*/etc/chrome-by-damage-win32.conf*
:   Name, description and executable of the demo, read by the launcher.

# BUGS
Without gamescope, the demo changes the screen mode, and if it is
killed, the screen can stay in that mode: restore it with **xrandr**(1).

# SEE ALSO
**wine**(1), **gamescope**(1), https://www.pouet.net/prod.php?which=1232

# AUTHORS
Chrome was made by Damage: art direction and graphics by Adam, code by
Ther, music by db_.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
