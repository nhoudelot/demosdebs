% radon-by-thethirdfoundation-win32(6) Radon User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,The Third Foundation and AiR
% 2026-12-09

# NAME
radon-by-thethirdfoundation-win32 - launcher for the Radon demo by The Third Foundation and AiR

# SYNOPSIS
**radon-by-thethirdfoundation-win32** [**\--help** | **\--version**]

# DESCRIPTION
**radon-by-thethirdfoundation-win32** starts *Radon*, a Windows demo by
The Third Foundation and AiR, ranked 2nd in the PC demo compo at
Ambience 2001.

The Windows executable is run with **wine**(1), in the Wine prefix
*~/.wine*, and draws with Direct3D 7. A loading window, "Ambience 2k+1
demo", opens first, then the demo runs in full screen at 640x480,
without configuration window.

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
    Example: `APP_RES=1024x768 radon-by-thethirdfoundation-win32`

**APP_NOKEEPRATIO**
:   When set to any value, do not use gamescope: the demo switches the
    screen to 640x480.

# FILES
*/usr/share/win32/apps/radon-by-thethirdfoundation-win32/*
:   The demo files: radon.exe, the graphics, models and music
    directories, and the link bass.dll to the BASS 0.8a library of the
    bassdll08a-win32 package.

*/etc/radon-by-thethirdfoundation-win32.conf*
:   Name, description and executable of the demo, read by the launcher.

# BUGS
The authors explain in file_id.diz that the demo is experimental: no
sync with the music, one effect at a time.

Without gamescope, the screen switches to 640x480, and if the demo is
killed, the screen can stay in that mode: restore it with **xrandr**(1).

# SEE ALSO
**wine**(1), **gamescope**(1), https://www.pouet.net/prod.php?which=15357

# AUTHORS
Radon was made by The Third Foundation and AiR: main code and demo
system by The Awakener, code by Sabre2th, pictures by Myst and Voltath,
soundtrack by Arathorn.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
