% fears-by-nah-kolor-win32(6) Fears User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Nah-Kolor
% 2026-12-09

# NAME
fears-by-nah-kolor-win32 - launcher for the Fears demo by Nah-Kolor

# SYNOPSIS
**fears-by-nah-kolor-win32** [**\--help** | **\--version**]

# DESCRIPTION
**fears-by-nah-kolor-win32** starts *Fears*, a Windows demo by Nah-Kolor,
ranked 1st in the PC demo compo at Abstract 2001. The package contains
the final version, released after the party.

The Windows executable is run with **wine**(1), in the Wine prefix
*~/.wine*, and draws with OpenGL. The demo starts at once, in full
screen at 640x480, without configuration window.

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
    Example: `APP_RES=1024x768 fears-by-nah-kolor-win32`

**APP_NOKEEPRATIO**
:   When set to any value, do not use gamescope: the demo switches the
    screen to 640x480.

# FILES
*/usr/share/win32/apps/fears-by-nah-kolor-win32/*
:   The demo files: FEARS.exe, DEFAULT.DMO, Fears.mp3, Pw.tga, the datas
    directory and FMOD.DLL, the FMOD 3.33 sound library.

*/etc/fears-by-nah-kolor-win32.conf*
:   Name, description and executable of the demo, read by the launcher.

# BUGS
Without gamescope, the screen switches to 640x480, and if the demo is
killed, the screen can stay in that mode: restore it with **xrandr**(1).

# SEE ALSO
**wine**(1), **gamescope**(1), https://www.pouet.net/prod.php?which=3340

# AUTHORS
Fears was made by Nah-Kolor: code by Performer, graphics by Spark (some
objects by Performer), music by Siatek of Distort Waves.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
