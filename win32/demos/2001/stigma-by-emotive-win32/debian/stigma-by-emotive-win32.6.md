% stigma-by-emotive-win32(6) Stigma User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Emotive
% 2026-12-09

# NAME
stigma-by-emotive-win32 - launcher for the Stigma demo by Emotive

# SYNOPSIS
**stigma-by-emotive-win32** [**\--help** | **\--version**]

# DESCRIPTION
**stigma-by-emotive-win32** starts *Stigma*, a Windows demo by Emotive,
winner of the PC demo compo at Ambience 2001.

The Windows executable is run with **wine**(1), in the Wine prefix
*~/.wine*. The dxvk library replaces the Direct3D 8 of Wine (Direct3D 8
over Vulkan). The demo starts at once, in full screen at 800x600,
without configuration window.

When **gamescope**(1) is installed, the demo runs inside gamescope with a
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
    Example: `APP_RES=1024x768 stigma-by-emotive-win32`

**APP_NOKEEPRATIO**
:   When set to any value, do not use gamescope: the demo switches the
    screen to 800x600.

**APP_DXVK_DEBUG**
:   When set to any value, display the dxvk HUD (DXVK_HUD=full).

# FILES
*/usr/share/win32/apps/stigma-by-emotive-win32/*
:   The demo files: Stigma.exe, the Data directory, the link Bass.dll to
    the BASS 0.8a library of the bassdll08a-win32 package and the links
    d3d8.dll and d3d9.dll to the DLLs of dxvk.

*/tmp/stigma-by-emotive-win32/*
:   The meshes and maps that the demo writes while it runs, copied there
    by the launcher and removed when the demo ends.

*/etc/stigma-by-emotive-win32.conf*
:   Name, description and executable of the demo, read by the launcher.

# BUGS
The author says in the Infofile that the demo is not finished.

Without gamescope, the screen switches to 800x600, and if the demo is
killed, the screen can stay in that mode: restore it with **xrandr**(1).

# SEE ALSO
**wine**(1), **gamescope**(1), https://www.pouet.net/prod.php?which=1474

# AUTHORS
Stigma was made by Emotive.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
