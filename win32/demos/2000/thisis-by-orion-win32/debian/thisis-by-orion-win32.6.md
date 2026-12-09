% thisis-by-orion-win32(6) This Is User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Orion
% 2026-12-08

# NAME
thisis-by-orion-win32 - launcher for the This Is demo by Orion

# SYNOPSIS
**thisis-by-orion-win32** [**\--help** | **\--version**]

# DESCRIPTION
**thisis-by-orion-win32** starts *This Is*, a Windows demo by Orion,
ranked 3rd in the PC demo compo at Takeover 2000.

The Windows executable is run with **wine**(1), in the Wine prefix
*~/.wine*, and draws with the DirectDraw and Direct3D of Wine. After the
Orion logo, a configuration window opens: keep the driver and the
device, choose the resolution, tick "Fullscreen", then click "Start".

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
    Example: `APP_RES=1024x768 thisis-by-orion-win32`

**APP_NOKEEPRATIO**
:   When set to any value, do not use gamescope: the demo switches the
    screen to the resolution chosen in the configuration window.

# FILES
*/usr/share/win32/apps/thisis-by-orion-win32/*
:   The demo files: ThisIs.exe, which contains all the data, and the link
    bass.dll to the BASS 0.8a library of the bassdll08a-win32 package.

*/etc/thisis-by-orion-win32.conf*
:   Name, description and executable of the demo, read by the launcher.

# BUGS
Without gamescope, the screen switches to the chosen resolution, and if
the demo is killed, the screen can stay in that mode: restore it with
**xrandr**(1).

# SEE ALSO
**wine**(1), **gamescope**(1), https://www.pouet.net/prod.php?which=51

# AUTHORS
This Is was made by Orion: code by NiaKoOL and JaYLeE, graphics by Splif,
Danube and Kacy|GLOU, music by Willbe.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
