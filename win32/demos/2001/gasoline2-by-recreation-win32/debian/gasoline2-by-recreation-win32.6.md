% gasoline2-by-recreation-win32(6) Gasoline 2 User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Recreation
% 2026-12-09

# NAME
gasoline2-by-recreation-win32 - launcher for the Gasoline 2 demo by Recreation

# SYNOPSIS
**gasoline2-by-recreation-win32** [**\--help** | **\--version**]

# DESCRIPTION
**gasoline2-by-recreation-win32** starts *Gasoline 2*, a Windows demo by
Recreation, ranked 13th in the combined demo compo at Assembly 2001.

The Windows executable is run with **wine**(1), in the Wine prefix
*~/.wine*. The dxvk library replaces the Direct3D 8 of Wine (Direct3D 8
over Vulkan). A configuration window, "Gasoline 2 by recreation", opens
first: keep the device, choose the resolution, keep "Fullscreen" and
"Hardware T&L" ticked, then click "OK".

When **gamescope**(1) is installed, the demo runs inside gamescope with a
1024x768 screen, which gamescope shows in full screen with its 4:3 aspect
ratio kept (black borders), without changing the screen mode. Choose a
resolution up to 1024x768 there: a smaller one is enlarged by gamescope.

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
    Example: `APP_RES=1024x768 gasoline2-by-recreation-win32`

**APP_NOKEEPRATIO**
:   When set to any value, do not use gamescope: the demo switches the
    screen to the resolution chosen in the configuration window.

**APP_DXVK_DEBUG**
:   When set to any value, display the dxvk HUD (DXVK_HUD=full).

# FILES
*/usr/share/win32/apps/gasoline2-by-recreation-win32/*
:   The demo files: gasoline2.exe, data.zip, murikka.mp3, the link
    fmod.dll to the FMOD 3.20a library of the fmoddll320a-win32 package
    and the links d3d8.dll and d3d9.dll to the DLLs of dxvk.

*/etc/gasoline2-by-recreation-win32.conf*
:   Name, description and executable of the demo, read by the launcher.

# BUGS
Without gamescope, the screen switches to the chosen resolution, and if
the demo is killed, the screen can stay in that mode: restore it with
**xrandr**(1).

# SEE ALSO
**wine**(1), **gamescope**(1), https://www.pouet.net/prod.php?which=3299

# AUTHORS
Gasoline 2 was made by Recreation: code by Spector, 2D and 3D graphics by
Los, music by Gspot.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
