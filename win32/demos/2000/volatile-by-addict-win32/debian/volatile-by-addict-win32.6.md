% volatile-by-addict-win32(6) Volatile User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,ADDiCT
% 2026-12-08

# NAME
volatile-by-addict-win32 - launcher for the Volatile demo by ADDiCT

# SYNOPSIS
**volatile-by-addict-win32** [**\--help** | **\--version**]

# DESCRIPTION
**volatile-by-addict-win32** starts *Volatile*, a fast demo by ADDiCT,
ranked 3rd in the PC demo compo at Satellite 2000.

The Windows executable is run with **wine**(1), in the Wine prefix
*~/.wine*. The d7vk library replaces the DirectDraw and Direct3D 7 of
Wine (Direct3D 7 over Vulkan). A configuration window of the Dragon
engine, "Renderer Setup", opens first: keep the rendering device and the
"D7VK T&L HAL" Direct3D device, choose the resolution, the depth buffer
and "Fullscreen", then click "OK".

When **gamescope**(1) is installed, the demo runs inside gamescope with a
640x480 screen, which gamescope shows in full screen with its 4:3 aspect
ratio kept (black borders), without changing the screen mode. Keep the
default "640 x 480 x 16 bpp" resolution there.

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
    Example: `APP_RES=1024x768 volatile-by-addict-win32`

**APP_NOKEEPRATIO**
:   When set to any value, do not use gamescope: the demo switches the
    screen to the resolution chosen in the configuration window.

**APP_DXVK_DEBUG**
:   When set to any value, display the d7vk HUD (DXVK_HUD=full).

# FILES
*/usr/share/win32/apps/volatile-by-addict-win32/*
:   The demo files: Volatile.exe, Dragon2.dll (the Dragon engine),
    volatile.alf, File_id.diz, the link bass.dll to the BASS 0.8a library
    of the bassdll08a-win32 package and the link to the ddraw.dll of d7vk.

*/etc/volatile-by-addict-win32.conf*
:   Name, description and executable of the demo, read by the launcher.

# BUGS
In gamescope with a screen larger than 640x480 (for example 1024x768),
the demo plays its music but shows no picture. The launcher therefore
uses a 640x480 screen, in which the configuration window offers no
larger resolution. In a 1024x768 Wine virtual desktop (**APP_RES**), the
picture is shown.

Without gamescope, the screen switches to the chosen resolution, and if
the demo is killed, the screen can stay in that mode: restore it with
**xrandr**(1).

# SEE ALSO
**wine**(1), **gamescope**(1), https://www.pouet.net/prod.php?which=828

# AUTHORS
Volatile was made by ADDiCT: Bayger, Hex, Reve and Neuroup.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
