% enlightthesurreal-by-noice-win32(6) Enlight the Surreal User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Noice
% 2026-12-08

# NAME
enlightthesurreal-by-noice-win32 - launcher for the Enlight the Surreal demo by Noice

# SYNOPSIS
**enlightthesurreal-by-noice-win32** [**\--help** | **\--version**]

# DESCRIPTION
**enlightthesurreal-by-noice-win32** starts *Enlight the Surreal*, a
Windows demo by Noice, ranked 9th in the combined demo compo at Assembly
2000.

The Windows executable is run with **wine**(1), in the Wine prefix
*~/.wine*. The d7vk library replaces the DirectDraw of Wine (DirectDraw
over Vulkan). A configuration window opens first: keep the "DirectX 7"
driver, choose the "FullScreen" mode, then click "Goat Lover" to start
the demo ("Looser" quits).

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
    Example: `APP_RES=800x600 enlightthesurreal-by-noice-win32`

**APP_NOKEEPRATIO**
:   When set to any value, do not use gamescope: the demo changes the
    screen mode itself.

**APP_DXVK_DEBUG**
:   When set to any value, display the d7vk HUD (DXVK_HUD=full).

# FILES
*/usr/share/win32/apps/enlightthesurreal-by-noice-win32/*
:   The demo files: noc_enl.exe, goadll.dll, data.dat, font.ttf,
    music.mp3, sigtab.txt, the link BASS.DLL to the BASS 0.8 library of
    the bassdll08-win32 package and the link to the ddraw.dll of d7vk.

*/etc/enlightthesurreal-by-noice-win32.conf*
:   Name, description and executable of the demo, read by the launcher.

# BUGS
Without gamescope, the demo changes the screen mode, and if it is
killed, the screen can stay in that mode: restore it with **xrandr**(1).

# SEE ALSO
**wine**(1), **gamescope**(1), https://www.pouet.net/prod.php?which=124

# AUTHORS
Enlight the Surreal was made by Noice: code and design by Gnilk, graphics
and design by Flood, music by Evade.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
