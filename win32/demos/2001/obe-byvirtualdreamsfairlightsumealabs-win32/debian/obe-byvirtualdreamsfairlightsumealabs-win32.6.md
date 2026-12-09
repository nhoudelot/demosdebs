% obe-byvirtualdreamsfairlightsumealabs-win32(6) OBE User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Virtual Dreams, Fairlight and Sumea Labs
% 2026-12-09

# NAME
obe-byvirtualdreamsfairlightsumealabs-win32 - launcher for the OBE demo by Virtual Dreams, Fairlight and Sumea Labs

# SYNOPSIS
**obe-byvirtualdreamsfairlightsumealabs-win32** [**\--help** | **\--version**]

# DESCRIPTION
**obe-byvirtualdreamsfairlightsumealabs-win32** starts *OBE*, a Windows
demo by Virtual Dreams, Fairlight and Sumea Labs, ranked 10th in the
combined demo compo at Assembly 2001.

The Windows executable is run with **wine**(1), in the Wine prefix
*~/.wine*. The dxvk library replaces the Direct3D 8 of Wine (Direct3D 8
over Vulkan). The demo starts at once, in full screen at 640x480,
without configuration window. Press Esc to quit.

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
**APP_ARG**=*options*
:   Options given to obe.exe, listed in
    */usr/share/doc/obe-byvirtualdreamsfairlightsumealabs-win32/obe.txt*:
    for example **-nosound** (no music), **-win** (in a window),
    **-lowtex** (smaller textures), **-bpp** *n* (16, 24 or 32 bits per
    pixel).
    Example: `APP_ARG=-win obe-byvirtualdreamsfairlightsumealabs-win32`

**APP_RES**=*width*x*height*
:   Start the demo in a Wine virtual desktop of this size, instead of full
    screen, without gamescope.
    Example: `APP_RES=1024x768 obe-byvirtualdreamsfairlightsumealabs-win32`

**APP_NOKEEPRATIO**
:   When set to any value, do not use gamescope: the demo switches the
    screen to 640x480.

**APP_DXVK_DEBUG**
:   When set to any value, display the dxvk HUD (DXVK_HUD=full).

# FILES
*/usr/share/win32/apps/obe-byvirtualdreamsfairlightsumealabs-win32/*
:   The demo files: obe.exe, obe.dat, gd_d3d8.dll (the graphics driver
    of the engine), fmod.dll (FMOD 3.33), Msvcp60.dll and the links
    d3d8.dll and d3d9.dll to the DLLs of dxvk.

*/etc/obe-byvirtualdreamsfairlightsumealabs-win32.conf*
:   Name, description and executable of the demo, read by the launcher.

# BUGS
Without gamescope, the screen switches to 640x480, and if the demo is
killed, the screen can stay in that mode: restore it with **xrandr**(1).

# SEE ALSO
**wine**(1), **gamescope**(1), https://www.pouet.net/prod.php?which=3300

# AUTHORS
OBE was made by Virtual Dreams, Fairlight and Sumea Labs: code by Jani
Kajala, graphics by Jarkko Salminen and Mikko Kodisoja, sound by Sami
Arola.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
