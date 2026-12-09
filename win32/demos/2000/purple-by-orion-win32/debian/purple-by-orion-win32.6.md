% purple-by-orion-win32(6) Purple User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Orion
% 2026-12-08

# NAME
purple-by-orion-win32 - launcher for the Purple demo by Orion

# SYNOPSIS
**purple-by-orion-win32** [**\--help** | **\--version**]

# DESCRIPTION
**purple-by-orion-win32** starts *Purple* (final version), a Windows demo
by Orion, ranked 4th in the PC demo compo at the Lucky & Tigrou Party
2000.

The Windows executable is run with **wine**(1), in the Wine prefix
*~/.wine*. The d7vk library replaces the DirectDraw and Direct3D 7 of
Wine (Direct3D 7 over Vulkan). After the Orion logo, a round menu opens:
choose the resolution (640x480, 800x600 or 1024x768), the color depth and
"Fullscreen", then "Launch".

When **gamescope**(1) is installed, the demo runs inside gamescope with a
1024x768 screen, which gamescope shows in full screen with its 4:3 aspect
ratio kept (black borders), without changing the screen mode. Choose
1024x768 and 32 bit there.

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
    Example: `APP_RES=1024x768 purple-by-orion-win32`

**APP_NOKEEPRATIO**
:   When set to any value, do not use gamescope: the demo switches the
    screen to the resolution chosen in the menu.

**APP_DXVK_DEBUG**
:   When set to any value, display the d7vk HUD (DXVK_HUD=full).

# FILES
*/usr/share/win32/apps/purple-by-orion-win32/*
:   The demo files: orion_purple.exe (no longer packed with UPX),
    purple.pak and the link to the ddraw.dll of d7vk.

*/etc/purple-by-orion-win32.conf*
:   Name, description and executable of the demo, read by the launcher.

# BUGS
Without gamescope, the screen switches to the chosen resolution, and if
the demo is killed, the screen can stay in that mode: restore it with
**xrandr**(1).

# SEE ALSO
**wine**(1), **gamescope**(1), https://www.pouet.net/prod.php?which=271

# AUTHORS
Purple was made by Orion: code by NiaKoOL and JaYLeE, graphics by Splif
and Kacy|GLOU, music by Willbe and theBBO.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
