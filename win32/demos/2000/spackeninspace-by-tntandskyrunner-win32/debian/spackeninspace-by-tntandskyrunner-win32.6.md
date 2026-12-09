% spackeninspace-by-tntandskyrunner-win32(6) Spacken in Space User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,TnT and Skyrunner
% 2026-12-08

# NAME
spackeninspace-by-tntandskyrunner-win32 - launcher for the Spacken in Space demo by TnT and Skyrunner

# SYNOPSIS
**spackeninspace-by-tntandskyrunner-win32** [**\--help** | **\--version**]

# DESCRIPTION
**spackeninspace-by-tntandskyrunner-win32** starts *Spacken in Space*, a
Windows demo by TnT and Skyrunner, ranked 9th in the PC demo compo at
Dialogos 2000.

The Windows executable is run with **wine**(1), in the Wine prefix
*~/.wine*, and draws with OpenGL. The demo first asks "Would You Like To
Run In FullScreen Mode?": answer "Yes" for full screen, "No" for a
window.

When **gamescope**(1) is installed, the demo runs inside gamescope with a
640x480 screen, which gamescope shows in full screen with its 4:3 aspect
ratio kept (black borders), without changing the screen mode. Answer
"Yes" there.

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
    Example: `APP_RES=800x600 spackeninspace-by-tntandskyrunner-win32`

**APP_NOKEEPRATIO**
:   When set to any value, do not use gamescope: in full screen, the demo
    changes the screen mode itself.

# FILES
*/usr/share/win32/apps/spackeninspace-by-tntandskyrunner-win32/*
:   The demo files: Spacken_in_Space.exe, glaux.dll, the data directory
    and the link fmod.dll to the FMOD 3.20a library of the
    fmoddll320a-win32 package.

*/etc/spackeninspace-by-tntandskyrunner-win32.conf*
:   Name, description and executable of the demo, read by the launcher.

# BUGS
Without gamescope, the full screen mode changes the screen mode, and if
the demo is killed, the screen can stay in that mode: restore it with
**xrandr**(1).

# SEE ALSO
**wine**(1), **gamescope**(1), https://www.pouet.net/prod.php?which=14826

# AUTHORS
Spacken in Space was made by TnT (code) and Skyrunner (music).

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
