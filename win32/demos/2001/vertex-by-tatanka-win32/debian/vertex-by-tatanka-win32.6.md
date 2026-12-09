% vertex-by-tatanka-win32(6) Vertex User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Tatanka
% 2026-12-09

# NAME
vertex-by-tatanka-win32 - launcher for the Vertex demo by Tatanka

# SYNOPSIS
**vertex-by-tatanka-win32** [**\--help** | **\--version**]

# DESCRIPTION
**vertex-by-tatanka-win32** starts *Vertex*, a Windows demo by Tatanka,
winner of the PC demo compo at Addict Anniversary 2001 in Warsaw. This
is the final version (v2).

The Windows executable is run with **wine**(1), in the Wine prefix
*~/.wine*, and draws with the Direct3D 7 of Wine. A configuration window
opens first: keep the music and the video device, choose the
resolution 640x480x32 (the authors advise against 16 bits per pixel),
tick VSYNC for a smoother animation, then click "Run demo".

When **gamescope**(1) is installed, the demo runs inside gamescope with a
640x480 screen, which gamescope shows in full screen with its 4:3 aspect
ratio kept (black borders), without changing the screen mode. Choose
640x480 there: a smaller resolution would stay in a corner of the
screen.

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
    Example: `APP_RES=1024x768 vertex-by-tatanka-win32`

**APP_NOKEEPRATIO**
:   When set to any value, do not use gamescope: the demo switches the
    screen to the resolution chosen in the configuration window.

# FILES
*/usr/share/win32/apps/vertex-by-tatanka-win32/*
:   The demo files: vertex.exe, hysteria.MP3 (the music), the 3D objects
    (*.3d) and the link BASS.DLL to the BASS 0.7 library of the
    bassdll07-win32 package.

*/etc/vertex-by-tatanka-win32.conf*
:   Name, description and executable of the demo, read by the launcher.

# BUGS
Without gamescope, the screen switches to the chosen resolution, and if
the demo is killed, the screen can stay in that mode: restore it with
**xrandr**(1).

# SEE ALSO
**wine**(1), **gamescope**(1), https://www.pouet.net/prod.php?which=1867

# AUTHORS
Vertex was made by Tatanka: Pyshtoff, HeY, .misha., Graff, Koshu and
Angel.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
