% glrez-by-rez(6) glRez User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Rez
% 2026-11-26

# NAME
**glrez-by-rez** - the command to run glRez, a 20k intro by Rez

# SYNOPSIS
**glrez-by-rez** [*OPTION*]

# DESCRIPTION
glRez is a small 20k OpenGL intro by Rez, released in March 2005 at
Breakpoint, where it ranked 7th in the PC 64k competition.

Code, graphics and music (*kenzalol.xm*) by Rez.

This version is built from the original Windows sources, ported to SDL2,
with libxmp for the music. The intro loops until it is closed.

The 4:3 ratio of the original is kept in fullscreen mode and when the
window is resized, with black borders around the picture.

# KEYS
**Escape**, **q**
:   Quit. Closing the window also quits.

**f**
:   Switch between fullscreen mode and window.

# OPTIONS
**-f**, **\-\-fullscreen**
:   Run in fullscreen mode, at the desktop resolution. This is the default.

**-w**, **\-\-window**
:   Run in an 800x600 window, which can be resized.

**-h**, **\-\-help**
:   Display a short help and exit.

# FILES
*/usr/share/glrez-by-rez/*
:   Textures (*.bmp*) and music (*kenzalol.xm*) of the intro.

# BUGS
No known bugs.

# SEE ALSO
https://www.pouet.net/prod.php?which=16327

https://github.com/chiptune/glrez

# AUTHORS
glRez was written by Rez.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
