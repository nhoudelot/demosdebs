% thedaytheearthwasborn-by-theplanetofleathermoomins-win32(6) the day the earth was born User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,The Planet Of Leather Moomins
% 2026-12-08

# NAME
thedaytheearthwasborn-by-theplanetofleathermoomins-win32 - launcher for the the day the earth was born demo by The Planet Of Leather Moomins

# SYNOPSIS
**thedaytheearthwasborn-by-theplanetofleathermoomins-win32** [**\--help** | **\--version**]

# DESCRIPTION
**thedaytheearthwasborn-by-theplanetofleathermoomins-win32** starts *the
day the earth was born* (version fixed for Windows 2000), a Windows demo
by The Planet Of Leather Moomins, ranked 2nd in the PC non 3D accelerated
demo compo at Remedy 2000.

The Windows executable is run with **wine**(1), in the Wine prefix
*~/.wine*. The d7vk library replaces the DirectDraw of Wine (DirectDraw
over Vulkan). The demo has no configuration window: it starts directly
in full screen.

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
    Example: `APP_RES=800x600 thedaytheearthwasborn-by-theplanetofleathermoomins-win32`

**APP_NOKEEPRATIO**
:   When set to any value, do not use gamescope: the demo changes the
    screen mode itself.

**APP_DXVK_DEBUG**
:   When set to any value, display the d7vk HUD (DXVK_HUD=full).

# FILES
*/usr/share/win32/apps/thedaytheearthwasborn-by-theplanetofleathermoomins-win32/*
:   The demo files: tpolm_-_the_day_that_earth_was_born.exe, Lib.dll,
    Rasterizer.dll, tekno.xm, the tekstit and texture directories, the
    link bass.dll to the BASS 0.8a library of the bassdll08a-win32 package
    and the link to the ddraw.dll of d7vk.

*/etc/thedaytheearthwasborn-by-theplanetofleathermoomins-win32.conf*
:   Name, description and executable of the demo, read by the launcher.

# BUGS
Without gamescope, the demo changes the screen mode, and if it is
killed, the screen can stay in that mode: restore it with **xrandr**(1).

# SEE ALSO
**wine**(1), **gamescope**(1), https://www.pouet.net/prod.php?which=328

# AUTHORS
the day the earth was born was made by The Planet Of Leather Moomins:
code by Reiska, graphics by Fthr, music by Dune.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
