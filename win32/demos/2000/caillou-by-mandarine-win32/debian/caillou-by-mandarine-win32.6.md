% caillou-by-mandarine-win32(6) Caillou User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Mandarine
% 2026-12-08

# NAME
caillou-by-mandarine-win32 - launcher for the Caillou demo by Mandarine

# SYNOPSIS
**caillou-by-mandarine-win32** [**\--help** | **\--version**]

# DESCRIPTION
**caillou-by-mandarine-win32** starts *Caillou*, a Windows demo by
Mandarine, ranked 7th in the PC demo compo at the Lucky & Tigrou Party
2000.

The Windows executable is run with **wine**(1), in the Wine prefix
*~/.wine*. The d7vk library replaces the DirectDraw and Direct3D 7 of
Wine (Direct3D 7 over Vulkan). A configuration window, "Select Rendering
DLL", opens first: keep the rivaGE D3D renderer and the driver, choose the
resolution, tick "Fullscreen", then click "OK".

When **gamescope**(1) is installed, the demo runs inside gamescope with a
1024x768 screen, which gamescope shows in full screen with its 4:3 aspect
ratio kept (black borders), without changing the screen mode. Choose the
largest resolution offered there.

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
    Example: `APP_RES=1024x768 caillou-by-mandarine-win32`

**APP_NOKEEPRATIO**
:   When set to any value, do not use gamescope: the demo switches the
    screen to the resolution chosen in the configuration window.

**APP_DXVK_DEBUG**
:   When set to any value, display the d7vk HUD (DXVK_HUD=full).

# FILES
*/usr/share/win32/apps/caillou-by-mandarine-win32/*
:   The demo files: Caillou.exe, the rivaGE engine (rivaGE.dll,
    rivD3D.dll), Artworks2D, Artworks3D, Music, the link BASS.DLL to the
    BASS 0.8a library of the bassdll08a-win32 package and the link to the
    ddraw.dll of d7vk.

*/etc/caillou-by-mandarine-win32.conf*
:   Name, description and executable of the demo, read by the launcher.

# BUGS
Without gamescope, the screen switches to the chosen resolution, and if
the demo is killed, the screen can stay in that mode: restore it with
**xrandr**(1).

# SEE ALSO
**wine**(1), **gamescope**(1), https://mandarine.planet-d.net/#Productions

# AUTHORS
Caillou was made by Mandarine: code by Tuo and Analogue, graphics by
Danube, Fra and Alexkidd, music by Kenet and Redribbon.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
