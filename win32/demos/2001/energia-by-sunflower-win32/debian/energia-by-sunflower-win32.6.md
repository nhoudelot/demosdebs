% energia-by-sunflower-win32(6) energia User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Sunflower
% 2026-12-09

# NAME
energia-by-sunflower-win32 - launcher for the energia demo by Sunflower

# SYNOPSIS
**energia-by-sunflower-win32** [**\--help** | **\--version**]

# DESCRIPTION
**energia-by-sunflower-win32** starts *energia*, a Windows demo by
Sunflower, ranked 6th in the combined demo compo at Assembly 2001. The
package contains the fixed version released after the party.

The Windows executable is run with **wine**(1), in the Wine prefix
*~/.wine*, and draws with OpenGL. The demo starts at once, in full
screen at 1024x768, without configuration window.

When **gamescope**(1) is installed, the demo runs inside gamescope with a
1024x768 screen, which gamescope shows in full screen with its 4:3 aspect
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
    Example: `APP_RES=1024x768 energia-by-sunflower-win32`

**APP_NOKEEPRATIO**
:   When set to any value, do not use gamescope: the demo switches the
    screen to 1024x768.

# FILES
*/usr/share/win32/apps/energia-by-sunflower-win32/*
:   The demo files: Energia_FIXED.exe, demo.dat, the soundtrack
    RinneRadio-Helsinki_[Crankshaft.mix].mp3 and the link bass.dll to the
    BASS 0.8a library of the bassdll08a-win32 package.

*/etc/energia-by-sunflower-win32.conf*
:   Name, description and executable of the demo, read by the launcher.

# BUGS
Without gamescope, the screen switches to 1024x768, and if the demo is
killed, the screen can stay in that mode: restore it with **xrandr**(1).

# SEE ALSO
**wine**(1), **gamescope**(1), https://www.pouet.net/prod.php?which=3290

# AUTHORS
energia was made by Sunflower: code by Unreal and Yoghurt, graphics by
Louie500 and Saffron, music by Yolk.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
