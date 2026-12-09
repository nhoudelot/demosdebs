% demosceneactivist-by-nuance-win32(6) Demoscene Activist User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Nuance
% 2026-12-09

# NAME
demosceneactivist-by-nuance-win32 - launcher for the Demoscene Activist demo by Nuance

# SYNOPSIS
**demosceneactivist-by-nuance-win32** [**\--help** | **\--version**]

# DESCRIPTION
**demosceneactivist-by-nuance-win32** starts *Demoscene Activist*, a
Windows demo by Nuance, ranked 6th in the PC demo competition at
Breakpoint 2005. It is the official invitation to Buenzli 14.

The Windows executable is run with **wine**(1), in the Wine prefix
*~/.wine*, and draws with OpenGL. The demo first opens its configuration
window:

**640 x 480**, **800 x 600**, **1024 x 768**
:   The screen mode. The default is 1024 x 768.

**Fullscreen**
:   Run the demo in full screen (checked by default) or in a window.

**Music**
:   Play the music (checked by default).

**Go**
:   Start the demo.

**Leave**
:   Quit without starting the demo.

When **gamescope**(1) is installed, the demo runs inside gamescope with a
1024x768 screen, the largest mode of the configuration window. Gamescope
shows the chosen mode in full screen with its aspect ratio kept (black
borders), without changing the screen mode.

Without option, the demo is started.

# OPTIONS
**\--help**
:   Display the help and exit.

**\--version**
:   Display the name of the launcher and the copyright of the demo, then exit.

# ENVIRONMENT
**APP_RES**=*width*x*height*
:   Start the demo in a Wine virtual desktop of this size, without
    gamescope. Choose a mode that is not larger than the virtual desktop.
    Example: `APP_RES=1024x768 demosceneactivist-by-nuance-win32`

**APP_NOKEEPRATIO**
:   When set to any value, do not use gamescope: the demo switches the
    screen to the chosen mode itself.

# FILES
*/usr/share/win32/apps/demosceneactivist-by-nuance-win32/*
:   The demo files: activist.exe, the DevIL DLLs and the Data directory.
    fmod.dll is a link to the FMOD 3.75 DLL of the fmoddll375-win32
    package.

*/etc/demosceneactivist-by-nuance-win32.conf*
:   Name, description and executable of the demo, read by the launcher.

# BUGS
Without gamescope, the screen switches to the chosen mode, and if the
demo is killed, the screen can stay in that mode: restore it with
**xrandr**(1).

# SEE ALSO
**wine**(1), **gamescope**(1), https://www.pouet.net/prod.php?which=16365

# AUTHORS
Demoscene Activist was made by Nuance: code by pro and naitandu, music by
malik trey featuring svenja, 3D graphics by cosmic, 2D graphics by raven
and fireball, sync and design by gendrift.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
