% legomania-by-doomsday-win32(6) Legomania User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Doomsday
% 2026-12-09

# NAME
legomania-by-doomsday-win32 - launcher for the Legomania demo by Doomsday

# SYNOPSIS
**legomania-by-doomsday-win32** [**\--help** | **\--version**]

# DESCRIPTION
**legomania-by-doomsday-win32** starts *Legomania* (party version), a
Windows demo by Doomsday, ranked 1st in the combined demo compo at
Assembly 2003.

The Windows executable is run with **wine**(1), in the Wine prefix
*~/.wine*. The demo uses OpenGL and the FMOD 3.40 sound library.

A start window opens first, with the Legomania logo: keep "OpenGL display
lists" ticked, leave "OpenGL texture compression" unticked, keep
"Fullscreen" ticked and choose a 4:3 screen mode, from 400x300 to
1600x1200 (640x480 by default), then click "Play >". "Exit" quits.

When **gamescope**(1) is installed, the demo runs inside gamescope with a
1600x1200 screen, which gamescope shows in full screen with its 4:3
aspect ratio kept (black borders), without changing the screen mode.
Choose 1600x1200 there: a smaller mode is enlarged by gamescope.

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
    Example: `APP_RES=1024x768 legomania-by-doomsday-win32`

**APP_NOKEEPRATIO**
:   When set to any value, do not use gamescope: the demo switches the
    screen to the mode chosen in the start window.

# FILES
*/usr/share/win32/apps/legomania-by-doomsday-win32/*
:   The demo files: dsd_lm.exe, lmania.ogg (the soundtrack), fmod.dll
    (FMOD 3.40) and the link ijl11.dll to the Intel JPEG Library 1.1.2 of
    the ijldll112-win32 package.

*/etc/legomania-by-doomsday-win32.conf*
:   Name, description and executable of the demo, read by the launcher.

*~/.wine/drive_c/users/*user*/AppData/Local/Temp/john316/*
:   The Demopaja plugins, extracted by the demo at each start.

# BUGS
Without gamescope, the screen switches to the chosen mode, stretched to
the width of a wide screen, and if the demo is killed, the screen can
stay in that mode: restore it with **xrandr**(1).

# SEE ALSO
**wine**(1), **gamescope**(1), https://www.pouet.net/prod.php?which=10540

# AUTHORS
Legomania was made by Doomsday with Moppi Demopaja: programming of the
Vivian 3D engine by MRI, 3D modeling, graphics, textures and animation
by Dice, synchronization, animation, graphics and textures by Wode,
soundtrack and synchronization by FireStorm, Demopaja and fixes by
Memon of Moppi.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
