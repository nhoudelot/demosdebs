% outofstyle2-by-stormstudiosbellbendergroup-win32(6) Out Of Style 2 User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Storm Studios and Hellbender Group
% 2026-12-09

# NAME
outofstyle2-by-stormstudiosbellbendergroup-win32 - launcher for the Out of Style 2 demo by Storm Studios and Hellbender Group

# SYNOPSIS
**outofstyle2-by-stormstudiosbellbendergroup-win32** [**\--help** | **\--version**]

# DESCRIPTION
**outofstyle2-by-stormstudiosbellbendergroup-win32** starts *Out of
Style 2*, a Windows demo by Storm Studios and Hellbender Group, ranked
15th in the combined demo compo at Assembly 2001.

The Windows executable is run with **wine**(1), in the Wine prefix
*~/.wine*. It draws in software with OpenPTC, and the d7vk library
replaces the DirectDraw of Wine (DirectDraw over Vulkan). The demo
starts at once, in full screen at 640x480, without configuration window.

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
    Example: `APP_RES=1024x768 outofstyle2-by-stormstudiosbellbendergroup-win32`

**APP_NOKEEPRATIO**
:   When set to any value, do not use gamescope: the demo switches the
    screen to 640x480.

**APP_DXVK_DEBUG**
:   When set to any value, display the d7vk HUD (DXVK_HUD=full).

# FILES
*/usr/share/win32/apps/outofstyle2-by-stormstudiosbellbendergroup-win32/*
:   The demo files: out.exe, demo.mo3 (the music), the RESOURCE
    directory, hermes.dll (HERMES 1.2), the link bass.dll to the BASS
    0.8a library of the bassdll08a-win32 package and the link to the
    ddraw.dll of d7vk.

*/etc/outofstyle2-by-stormstudiosbellbendergroup-win32.conf*
:   Name, description and executable of the demo, read by the launcher.

# BUGS
Without gamescope, the screen switches to 640x480, and if the demo is
killed, the screen can stay in that mode: restore it with **xrandr**(1).

# SEE ALSO
**wine**(1), **gamescope**(1), https://www.pouet.net/prod.php?which=3329

# AUTHORS
Out of Style 2 was made by Storm Studios and Hellbender Group: code by
Geltorn and FatCrazer (also design), 3D models by Red, 2D art by Yuran
G, iCE DraGon and NUR 5D, music by Manwe.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
