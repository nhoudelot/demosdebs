% moralhardcandy-by-blasphemy-win32(6) moral hard candy User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Blasphemy
% 2026-12-08

# NAME
moralhardcandy-by-blasphemy-win32 - launcher for the moral hard candy demo by Blasphemy

# SYNOPSIS
**moralhardcandy-by-blasphemy-win32** [**\--help** | **\--version**]

# DESCRIPTION
**moralhardcandy-by-blasphemy-win32** starts *moral hard candy
[kingsizebullmaster]*, a Windows demo by Blasphemy feat. MD [tpolm],
ranked 1st in the combined demo compo at Summer Encounter 1999.

The Windows executable is run with **wine**(1), in the Wine prefix
*~/.wine*. The d7vk library replaces the DirectDraw of Wine
(DirectDraw over Vulkan). The demo has no configuration window: it
starts directly in full screen in 640x480.

When **gamescope**(1) is installed, the demo runs inside gamescope, which
shows it in full screen with its 4:3 aspect ratio kept (black borders),
without changing the screen mode.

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
    Example: `APP_RES=800x600 moralhardcandy-by-blasphemy-win32`

**APP_NOKEEPRATIO**
:   When set to any value, do not use gamescope: the demo switches the
    screen to 640x480 itself.

**APP_DXVK_DEBUG**
:   When set to any value, display the d7vk HUD (DXVK_HUD=full).

# FILES
*/usr/share/win32/apps/moralhardcandy-by-blasphemy-win32/*
:   The demo files: CANDYW.EXE, CANDY.DAT, 7KINGSI2.XM, BASS.DLL (BASS 0.6a)
    and the link to the ddraw.dll of d7vk.

*/etc/moralhardcandy-by-blasphemy-win32.conf*
:   Name, description and executable of the demo, read by the launcher.

# BUGS
Without gamescope, the screen switches to 640x480, which some drivers
stretch to the width of a wide screen, and if the demo is killed, the
screen can stay in 640x480: restore it with **xrandr**(1).

The MS-DOS version of the demo (CANDYD.EXE) is not installed.

# SEE ALSO
**wine**(1), **gamescope**(1), https://www.pouet.net/prod.php?which=11

# AUTHORS
moral hard candy was made by Blasphemy: code and graphics by Slyde,
graphics by Byter, music by kschzt.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
