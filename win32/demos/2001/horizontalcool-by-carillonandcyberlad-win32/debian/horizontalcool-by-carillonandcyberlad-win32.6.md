% horizontalcool-by-carillonandcyberlad-win32(6) Horizontal Cool User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Carillon & Cyberiad
% 2026-12-09

# NAME
horizontalcool-by-carillonandcyberlad-win32 - launcher for the Horizontal Cool demo by Carillon & Cyberiad

# SYNOPSIS
**horizontalcool-by-carillonandcyberlad-win32** [**\--help** | **\--version**]

# DESCRIPTION
**horizontalcool-by-carillonandcyberlad-win32** starts *Horizontal Cool*,
a Windows demo by Carillon & Cyberiad (CNCD), ranked 8th in the combined
demo compo at Assembly 2001. The demo hides a game.

The Windows executable is run with **wine**(1), in the Wine prefix
*~/.wine*. The dxvk library replaces the Direct3D 8 of Wine (Direct3D 8
over Vulkan). A configuration window, "come on my selector", opens
first: choose the display mode (by default "window", or a full screen
resolution), keep the other settings, then click "on".

When **gamescope**(1) is installed, the demo runs inside gamescope with a
1024x768 screen, which gamescope shows in full screen with its 4:3 aspect
ratio kept (black borders), without changing the screen mode. Choose a
full screen mode up to 1024x768 there: a smaller one is enlarged by
gamescope.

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
    Example: `APP_RES=1024x768 horizontalcool-by-carillonandcyberlad-win32`

**APP_NOKEEPRATIO**
:   When set to any value, do not use gamescope: the demo switches the
    screen to the mode chosen in the configuration window.

**APP_DXVK_DEBUG**
:   When set to any value, display the dxvk HUD (DXVK_HUD=full).

# FILES
*/usr/share/win32/apps/horizontalcool-by-carillonandcyberlad-win32/*
:   The demo files: horizontalcool.exe, the engine DLLs (math.dll,
    polygon.dll, surface.dll, util.dll), the data directories, the link
    bass.dll to the BASS 0.8a library of the bassdll08a-win32 package and
    the links d3d8.dll and d3d9.dll to the DLLs of dxvk.

*/etc/horizontalcool-by-carillonandcyberlad-win32.conf*
:   Name, description and executable of the demo, read by the launcher.

# BUGS
The high score of the hidden game is not saved: the demo writes it in
its own directory, which is read-only.

Without gamescope, the screen switches to the chosen mode, and if the
demo is killed, the screen can stay in that mode: restore it with
**xrandr**(1).

# SEE ALSO
**wine**(1), **gamescope**(1), https://www.pouet.net/prod.php?which=3321

# AUTHORS
Horizontal Cool was made by Carillon & Cyberiad: graphics and design by
Destop, music by Yolk.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
