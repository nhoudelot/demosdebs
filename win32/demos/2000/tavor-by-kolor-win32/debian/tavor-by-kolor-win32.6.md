% tavor-by-kolor-win32(6) Tavor User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Kolor
% 2026-12-08

# NAME
tavor-by-kolor-win32 - launcher for the Tavor demo by Kolor

# SYNOPSIS
**tavor-by-kolor-win32** [**\--help** | **\--version**]

# DESCRIPTION
**tavor-by-kolor-win32** starts *Tavor*, a Windows demo by Kolor, ranked
8th in the PC demo compo at Mekka & Symposium 2000.

The Windows executable is run with **wine**(1), in the Wine prefix
*~/.wine*. It draws with the OpenPTC library, and the d7vk library
replaces the DirectDraw of Wine (DirectDraw over Vulkan). The demo has no
configuration window: it starts directly in full screen in 640x480.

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
    Example: `APP_RES=800x600 tavor-by-kolor-win32`

**APP_NOKEEPRATIO**
:   When set to any value, do not use gamescope: the demo switches the
    screen to 640x480 itself.

**APP_DXVK_DEBUG**
:   When set to any value, display the d7vk HUD (DXVK_HUD=full).

# FILES
*/usr/share/win32/apps/tavor-by-kolor-win32/*
:   The demo files: tavor.exe, tavor.wad, TAVOR.mo3, the OpenPTC library
    (ptc.dll, hermes.dll), the link bass.dll to the BASS 0.8a library of
    the bassdll08a-win32 package and the link to the ddraw.dll of d7vk.

*/etc/tavor-by-kolor-win32.conf*
:   Name, description and executable of the demo, read by the launcher.

# BUGS
Without gamescope, the screen switches to 640x480, and if the demo is
killed, the screen can stay in that mode: restore it with **xrandr**(1).

# SEE ALSO
**wine**(1), **gamescope**(1), https://www.pouet.net/prod.php?which=1085

# AUTHORS
Tavor was made by Kolor: code and graphics by Noize, music by Kritix.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
