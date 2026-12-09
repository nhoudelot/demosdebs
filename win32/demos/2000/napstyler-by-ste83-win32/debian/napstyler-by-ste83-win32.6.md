% napstyler-by-ste83-win32(6) napstyler User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Ste83
% 2026-12-08

# NAME
napstyler-by-ste83-win32 - launcher for the napstyler demo by Ste83

# SYNOPSIS
**napstyler-by-ste83-win32** [**\--help** | **\--version**]

# DESCRIPTION
**napstyler-by-ste83-win32** starts *napstyler*, a Windows demo by Ste83
(Deluxe, a subdivision of Woorlic), ranked 6th in the combined demo compo
at Evoke 2000.

The Windows executable is run with **wine**(1), in the Wine prefix
*~/.wine*. The d7vk library replaces the DirectDraw of Wine (DirectDraw
over Vulkan). A small window asks for the mode first: click "Fullscreen
mode" or "Windowed mode" within 3 seconds.

When **gamescope**(1) is installed, the demo runs inside gamescope with a
640x480 screen, which gamescope shows in full screen with its 4:3 aspect
ratio kept (black borders), without changing the screen mode. Choose
"Fullscreen mode" there.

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
    Example: `APP_RES=800x600 napstyler-by-ste83-win32`

**APP_NOKEEPRATIO**
:   When set to any value, do not use gamescope: in full screen mode, the
    demo changes the screen mode itself.

**APP_DXVK_DEBUG**
:   When set to any value, display the d7vk HUD (DXVK_HUD=full).

# FILES
*/usr/share/win32/apps/napstyler-by-ste83-win32/*
:   The demo files: COMPU.EXE, COMPU.TAH, KL-JEPP.MP3, INFOFILE.TXT, the
    link BASS.DLL to the BASS 0.7 library of the bassdll07-win32 package
    and the link to the ddraw.dll of d7vk.

*/etc/napstyler-by-ste83-win32.conf*
:   Name, description and executable of the demo, read by the launcher.

# BUGS
Without gamescope, the full screen mode changes the screen mode, and if
the demo is killed, the screen can stay in that mode: restore it with
**xrandr**(1).

# SEE ALSO
**wine**(1), **gamescope**(1), https://www.pouet.net/prod.php?which=13615

# AUTHORS
napstyler was made by Ste83.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
