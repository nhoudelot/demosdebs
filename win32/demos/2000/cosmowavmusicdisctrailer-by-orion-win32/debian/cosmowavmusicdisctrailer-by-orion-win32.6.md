% cosmowavmusicdisctrailer-by-orion-win32(6) Cosmowav Music Disc Trailer User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Orion
% 2026-12-08

# NAME
cosmowavmusicdisctrailer-by-orion-win32 - launcher for the Cosmowav Music Disc Trailer demo by Orion

# SYNOPSIS
**cosmowavmusicdisctrailer-by-orion-win32** [**\--help** | **\--version**]

# DESCRIPTION
**cosmowavmusicdisctrailer-by-orion-win32** starts *Cosmowav Music Disc
Trailer*, a Windows demo by Orion, ranked 8th in the combined demo compo
at the Very Important Party 2000.

The Windows executable is run with **wine**(1), in the Wine prefix
*~/.wine*. The d7vk library replaces the DirectDraw of Wine (DirectDraw
over Vulkan). A configuration window opens first: keep the driver and
the device, choose the resolution, tick "Fullscreen", then click "Start".

When **gamescope**(1) is installed, the demo runs inside gamescope with a
1024x768 screen, which gamescope shows in full screen with its 4:3 aspect
ratio kept (black borders), without changing the screen mode. Choose the
largest resolution offered there.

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
    Example: `APP_RES=1024x768 cosmowavmusicdisctrailer-by-orion-win32`

**APP_NOKEEPRATIO**
:   When set to any value, do not use gamescope: the demo switches the
    screen to the resolution chosen in the configuration window.

**APP_DXVK_DEBUG**
:   When set to any value, display the d7vk HUD (DXVK_HUD=full).

# FILES
*/usr/share/win32/apps/cosmowavmusicdisctrailer-by-orion-win32/*
:   The demo files: CosmoWave.exe, the link bass.dll to the BASS 1.6a
    library of the bassdll16a-win32 package (the demo was released with
    BASS 0.8a, which plays no sound with Wine) and the link to the
    ddraw.dll of d7vk.

*/etc/cosmowavmusicdisctrailer-by-orion-win32.conf*
:   Name, description and executable of the demo, read by the launcher.

# BUGS
Without gamescope, the screen switches to the chosen resolution, and if
the demo is killed, the screen can stay in that mode: restore it with
**xrandr**(1).

# SEE ALSO
**wine**(1), **gamescope**(1), https://www.pouet.net/prod.php?which=27

# AUTHORS
Cosmowav Music Disc Trailer was made by Orion: code by NiaKoOL and
JaYLeE, graphics by Splif, Willbe, Sear and Fra, music by Willbe and
theBBO.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
