% narcoticflower-by-madvirgin-win32(6) Narcotic Flower User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Mad Virgin
% 2026-12-08

# NAME
narcoticflower-by-madvirgin-win32 - launcher for the Narcotic Flower demo by Mad Virgin

# SYNOPSIS
**narcoticflower-by-madvirgin-win32** [**\--help** | **\--version**]

# DESCRIPTION
**narcoticflower-by-madvirgin-win32** starts *Narcotic Flower*, a Windows
demo by Mad Virgin, ranked 1st in the PC 3D accelerated demo compo at VEP
2000.

The Windows executable is run with **wine**(1), in the Wine prefix
*~/.wine*, and draws with OpenGL. A configuration window, "MV DeMO
Configuration", opens first: keep the sound settings, tick "Full screen",
choose the display mode, then click "Run DEMO".

When **gamescope**(1) is installed, the demo runs inside gamescope with a
1024x768 screen, which gamescope shows in full screen with its 4:3 aspect
ratio kept (black borders), without changing the screen mode. Choose the
largest display mode offered there.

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
    Example: `APP_RES=1024x768 narcoticflower-by-madvirgin-win32`

**APP_NOKEEPRATIO**
:   When set to any value, do not use gamescope: the demo switches the
    screen to the display mode chosen in the configuration window.

# FILES
*/usr/share/win32/apps/narcoticflower-by-madvirgin-win32/*
:   The demo files: NarcoticFlower.exe, DEMO.MVD and fmod.dll (FMOD 3.6).

*/etc/narcoticflower-by-madvirgin-win32.conf*
:   Name, description and executable of the demo, read by the launcher.

# BUGS
Without gamescope, the screen switches to the chosen display mode, and if
the demo is killed, the screen can stay in that mode: restore it with
**xrandr**(1).

# SEE ALSO
**wine**(1), **gamescope**(1), https://www.pouet.net/prod.php?which=876

# AUTHORS
Narcotic Flower was made by Mad Virgin: code by NoaH, graphics by Ramona
and Freak, music by Ilke/PasMas, 3D modelling by Moneych.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
