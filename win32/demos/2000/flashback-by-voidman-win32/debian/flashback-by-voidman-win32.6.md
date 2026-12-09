% flashback-by-voidman-win32(6) Flashback User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Void Main
% 2026-12-08

# NAME
flashback-by-voidman-win32 - launcher for the Flashback demo by Void Main

# SYNOPSIS
**flashback-by-voidman-win32** [**\--help** | **\--version**]

# DESCRIPTION
**flashback-by-voidman-win32** starts *Flashback*, a Windows demo by Void
Main, ranked 8th in the PC demo compo at Dialogos 2000.

The Windows executable is run with **wine**(1), in the Wine prefix
*~/.wine*. The d7vk library replaces the DirectDraw and Direct3D 7 of
Wine (Direct3D 7 over Vulkan). The demo has no configuration window: it
starts directly in full screen.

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
    Example: `APP_RES=800x600 flashback-by-voidman-win32`

**APP_NOKEEPRATIO**
:   When set to any value, do not use gamescope: the demo changes the
    screen mode itself.

**APP_DXVK_DEBUG**
:   When set to any value, display the d7vk HUD (DXVK_HUD=full).

# FILES
*/usr/share/win32/apps/flashback-by-voidman-win32/*
:   The demo files: flashback.exe, fmod.dll (FMOD 3.3), Sound.mp3 and the
    link to the ddraw.dll of d7vk.

*/etc/flashback-by-voidman-win32.conf*
:   Name, description and executable of the demo, read by the launcher.

# BUGS
Without gamescope, the demo changes the screen mode, and if it is
killed, the screen can stay in that mode: restore it with **xrandr**(1).

# SEE ALSO
**wine**(1), **gamescope**(1), https://www.pouet.net/prod.php?which=5547

# AUTHORS
Flashback was made by Void Main.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
