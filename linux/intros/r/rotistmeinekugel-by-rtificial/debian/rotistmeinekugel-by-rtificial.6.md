% rotistmeinekugel-by-rtificial(6) Version 1.0 | rot! ist meine kugel User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Rtificial
% 2026-11-28

# NAME
**rotistmeinekugel-by-rtificial** - run the rot! ist meine kugel intro by Rtificial

# SYNOPSIS
**rotistmeinekugel-by-rtificial** [**\--help**]

# DESCRIPTION
**rot! ist meine kugel** (rmk) is a PC 64k intro released by Rtificial at
Revision 2014, in April 2014, where it ranked 5th in the PC 64k intro
competition. It is the first demo of the group, made for Linux.

This package contains the final Linux version (1920x1080), which includes
some fixes over the party version. It uses SDL 1.2, provided by
sdl12-compat on top of SDL2, OpenGL and GLEW. The intro runs in a window:
the original fullscreen mode has been removed from the executable, as it
is annoying with several screens.

# OPTIONS
**\--help**
:   Display a short help and exit.

# FILES
*/usr/lib/i386-linux-gnu/rotistmeinekugel-by-rtificial/rtificial-rmk-linux_1920_1080*
:   The intro itself (32-bit executable).

*/usr/lib/i386-linux-gnu/rotistmeinekugel-by-rtificial/libGLEW.so.1.6*
:   Link to the GLEW library of the system.

# BUGS
This is a 32-bit (i386) executable: it needs the i386 architecture and the
32-bit OpenGL driver of your graphics card. The launcher forces the X11
video driver of SDL (XWayland under Wayland).

With the recent NVIDIA proprietary drivers, the "bloom1" shader of the
intro does not compile any more (*error C7623: implicit narrowing of type
from "vec2" to "float"*), and the intro stays on its screen of ten grey
squares. This cannot be fixed without the source code.

# SEE ALSO
https://www.pouet.net/prod.php?which=62936

# AUTHORS
rot! ist meine kugel was made by Rtificial: code by \_vincent, ro0mquy and
Ps0ke, music by Dr. B.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
