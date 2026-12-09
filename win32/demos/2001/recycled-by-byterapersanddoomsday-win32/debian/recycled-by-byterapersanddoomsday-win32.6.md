% recycled-by-byterapersanddoomsday-win32(6) Recycled User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Byterapers Inc. and Doomsday
% 2026-12-09

# NAME
recycled-by-byterapersanddoomsday-win32 - launcher for the Recycled demo by Byterapers Inc. and Doomsday

# SYNOPSIS
**recycled-by-byterapersanddoomsday-win32** [**\--help** | **\--version**]

# DESCRIPTION
**recycled-by-byterapersanddoomsday-win32** starts *Recycled*, a non
accelerated Windows demo by Byterapers Inc. and Doomsday, ranked 3rd in
the combined demo compo at Assembly 2001.

The Windows executable is run with **wine**(1), in the Wine prefix
*~/.wine*. It draws in software with OpenPTC, and the d7vk library
replaces the DirectDraw of Wine (DirectDraw over Vulkan). A small window
opens first: keep "Fullscreen" ticked and click "Start". The demo runs
in 640x480.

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
    Example: `APP_RES=800x600 recycled-by-byterapersanddoomsday-win32`

**APP_NOKEEPRATIO**
:   When set to any value, do not use gamescope: the demo switches the
    screen to 640x480.

**APP_DXVK_DEBUG**
:   When set to any value, display the d7vk HUD (DXVK_HUD=full).

# FILES
*/usr/share/win32/apps/recycled-by-byterapersanddoomsday-win32/*
:   The demo files: recycled.exe, recycled.dat, celebrant.mp3 (the
    music), ptc.dll and hermes.dll (OpenPTC), the link bass.dll to the
    BASS 1.6 library of the bassdll16a-win32 package and the link to the
    ddraw.dll of d7vk.

*/etc/recycled-by-byterapersanddoomsday-win32.conf*
:   Name, description and executable of the demo, read by the launcher.

# BUGS
Without gamescope, the screen switches to 640x480, and if the demo is
killed, the screen can stay in that mode: restore it with **xrandr**(1).

# SEE ALSO
**wine**(1), **gamescope**(1), https://www.pouet.net/prod.php?which=3287

# AUTHORS
Recycled was made by Byterapers Inc. and Doomsday: code by Sivu and
Mr.Sex, effects by Wode and Dice, graphics by Wode, Dice and
Kidlove/Scoopex, music by Firestorm.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
