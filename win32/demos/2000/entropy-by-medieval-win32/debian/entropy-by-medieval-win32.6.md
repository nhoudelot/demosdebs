% entropy-by-medieval-win32(6) entropy User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Medieval
% 2026-12-08

# NAME
entropy-by-medieval-win32 - launcher for the entropy demo by Medieval

# SYNOPSIS
**entropy-by-medieval-win32** [**\--help** | **\--version**]

# DESCRIPTION
**entropy-by-medieval-win32** starts *entropy*, a Windows demo by
Medieval, ranked 7th in the PC demo compo at The Party 2000.

The Windows executable is run with **wine**(1), in the Wine prefix
*~/.wine*. The d7vk library replaces the DirectDraw of Wine (DirectDraw
over Vulkan). The demo needs MFC42.DLL, the Microsoft Foundation Classes
library, which Wine does not provide: before each start, the launcher
runs `winetricks -q mfc42`, which downloads and installs it in the Wine
prefix the first time (an Internet connection is needed then), and does
nothing afterwards.

A configuration window opens first: choose "Full screen", then click
"Run!". The demo draws in 512x384 in software (no 3D acceleration).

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
    Example: `APP_RES=800x600 entropy-by-medieval-win32`

**APP_NOKEEPRATIO**
:   When set to any value, do not use gamescope: the demo switches the
    screen to 512x384 itself.

**APP_DXVK_DEBUG**
:   When set to any value, display the d7vk HUD (DXVK_HUD=full).

# FILES
*/usr/share/win32/apps/entropy-by-medieval-win32/*
:   The demo files: Entropy.exe, fmod.dll (FMOD 3.6), the OpenPTC library
    (ptc.dll, hermes.dll), the Gfx, Models and Music directories and the
    link to the ddraw.dll of d7vk.

*/etc/entropy-by-medieval-win32.conf*
:   Name, description and executable of the demo, read by the launcher.

*~/.wine/drive_c/windows/syswow64/mfc42.dll*
:   The MFC42 library installed by **winetricks**(1).

# BUGS
Without gamescope, the screen switches to 512x384, and if the demo is
killed, the screen can stay in that mode: restore it with **xrandr**(1).

# SEE ALSO
**wine**(1), **winetricks**(1), **gamescope**(1),
https://www.pouet.net/prod.php?which=2389

# AUTHORS
entropy was made by Medieval: code by Ector, graphics by Hexxon, sound by
Bozo, 3D by Luminous, additional code by Curly.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
