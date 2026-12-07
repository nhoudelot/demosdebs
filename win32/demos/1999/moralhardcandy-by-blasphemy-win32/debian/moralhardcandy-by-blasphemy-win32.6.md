% moralhardcandy-by-blasphemy-win32(6) moral hard candy User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Blasphemy
% 2026-12-07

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
(DirectDraw over Vulkan). The demo switches the screen to 640x480.

Without option, the demo is started.

# OPTIONS
**\--help**
:   Display the help and exit.

**\--version**
:   Display the name of the launcher and the copyright of the demo, then exit.

# ENVIRONMENT
**APP_RES**=*width*x*height*
:   Start the demo in a Wine virtual desktop of this size, instead of full
    screen. Example: `APP_RES=800x600 moralhardcandy-by-blasphemy-win32`

**APP_DXVK_DEBUG**
:   When set to any value, display the d7vk HUD (DXVK_HUD=full).

# FILES
*/usr/share/win32/apps/moralhardcandy-by-blasphemy-win32/*
:   The demo files: CANDYW.EXE, CANDY.DAT, 7KINGSI2.XM, BASS.DLL (BASS 0.6a)
    and the link to the ddraw.dll of d7vk.

*/etc/moralhardcandy-by-blasphemy-win32.conf*
:   Name, description and executable of the demo, read by the launcher.

# BUGS
If the demo is killed, the screen can stay in 640x480: restore it with
**xrandr**(1). The MS-DOS version of the demo (CANDYD.EXE) is not
installed.

# SEE ALSO
**wine**(1), https://www.pouet.net/prod.php?which=11

# AUTHORS
moral hard candy was made by Blasphemy: code and graphics by Slyde,
graphics by Byter, music by kschzt.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
