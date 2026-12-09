% heroes-by-fairlight-win32(6) heroes User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Fairlight
% 2026-12-09

# NAME
heroes-by-fairlight-win32 - launcher for the heroes cracktro by Fairlight

# SYNOPSIS
**heroes-by-fairlight-win32** [**\--help** | **\--version**]

# DESCRIPTION
**heroes-by-fairlight-win32** starts *heroes*, a Windows cracktro by
Fairlight, with Marvel comics heroes.

The Windows executable is run with **wine**(1), in the Wine prefix
*~/.wine*. The d7vk library replaces the DirectDraw of Wine (DirectDraw
over Vulkan). The cracktro starts at once, in full screen at 640x480,
without configuration window.

When **gamescope**(1) is installed, the cracktro runs inside gamescope
with a 640x480 screen, which gamescope shows in full screen with its 4:3
aspect ratio kept (black borders), without changing the screen mode.

Without option, the cracktro is started.

# OPTIONS
**\--help**
:   Display the help and exit.

**\--version**
:   Display the name of the launcher and the copyright of the cracktro,
    then exit.

# ENVIRONMENT
**APP_RES**=*width*x*height*
:   Start the cracktro in a Wine virtual desktop of this size, instead of
    full screen, without gamescope.
    Example: `APP_RES=1024x768 heroes-by-fairlight-win32`

**APP_NOKEEPRATIO**
:   When set to any value, do not use gamescope: the cracktro switches
    the screen to 640x480.

**APP_DXVK_DEBUG**
:   When set to any value, display the d7vk HUD (DXVK_HUD=full).

# FILES
*/usr/share/win32/apps/heroes-by-fairlight-win32/*
:   The cracktro files: 0xdeadbeef.exe, the JPEG pictures, ijl10.dll,
    the Intel JPEG Library 1.0.5, and the link to the ddraw.dll of d7vk.

*/etc/heroes-by-fairlight-win32.conf*
:   Name, description and executable of the cracktro, read by the
    launcher.

# BUGS
Without gamescope, the screen switches to 640x480, and if the cracktro is
killed, the screen can stay in that mode: restore it with **xrandr**(1).

# SEE ALSO
**wine**(1), **gamescope**(1), https://www.pouet.net/prod.php?which=3394

# AUTHORS
heroes was made by Fairlight: code by Macaw, music by Andromeda, logo
and font by Graffik.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
