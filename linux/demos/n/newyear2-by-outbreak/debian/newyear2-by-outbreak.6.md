% newyear2-by-outbreak(6) Newyear2 User Manual
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Outbreak
% 2026-12-09

# NAME
**newyear2-by-outbreak** - the command to run Newyear2, a demo by Outbreak

# SYNOPSIS
**newyear2-by-outbreak** [**\-\-help**]

# DESCRIPTION
Newyear2 (Happy New Year 2005) is a demo released by the Swedish group
Outbreak in December 2004: fireworks over a 3D city at night.

The command starts the original Linux executable (i386, OpenGL,
SDL 1.2 through sdl12-compat, FMOD 3 for the music). The demo runs in
fullscreen, without changing the screen resolution, and stops by itself
after about two minutes. Press Escape to quit before the end.

# OPTIONS
**\-\-help**
:   Display a short help and exit.

# FILES
*/usr/lib/i386-linux-gnu/newyear2-by-outbreak/newyear2-elf*
:   The original executable.

*/usr/share/newyear2-by-outbreak/*
:   3D city (*bigcity.o3d*), pictures, font, script (*script.xml*) and
    music (*music.mp3*) of the demo.

# BUGS
The demo writes a debug log in its own directory. As this directory is
read-only, *debug.log* is a link to */dev/null*.

# SEE ALSO
https://www.pouet.net/prod.php?which=15123

# AUTHORS
Newyear2 was made by Outbreak.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
