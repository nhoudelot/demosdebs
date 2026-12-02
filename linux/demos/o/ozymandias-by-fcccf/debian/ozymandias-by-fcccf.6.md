% ozymandias-by-fcccf(6) Ozymandias User Manual
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,FCCCF
% 2026-12-02

# NAME
**ozymandias-by-fcccf** - the command to run Ozymandias, a demo by FCCCF

# SYNOPSIS
**ozymandias-by-fcccf** [**\-\-help**]

# DESCRIPTION
Ozymandias is a demo released by FCCCF (Funny Curly Cat Code Factory) in
August 2019 at Assembly, where it ranked 11th in the PC demo
competition. It was inspired by the poem Ozymandias by Percy Shelley,
the video game Journey and the song The Old Ways by Loreena McKennitt.

Code, design and graphics by muffintrap, music by Bass cadet.

The command starts the original .NET executable with Mono (C#, OpenTK,
OpenGL 3.0). By default, the demo runs fullscreen in 1920x1080.

# OPTIONS
**\-\-help**
:   Display a short help and exit.

# FILES
*/usr/lib/x86_64-linux-gnu/ozymandias-by-fcccf/*
:   The executable (*fcccf_ozymandias_linux.exe*) and its .NET libraries
    (MuffinSpace, OpenTK, NAudio, NVorbis).

*/usr/share/ozymandias-by-fcccf/data/settings.cfg*
:   Settings read at startup: resolution, fullscreen, window title,
    audio and synchronisation.

*/usr/share/ozymandias-by-fcccf/data/*
:   Models, textures, shaders, GNU Rocket synchronisation tracks
    (*.track*) and music of the demo.

# BUGS
No known bugs.

# SEE ALSO
**mono**(1)

https://www.pouet.net/prod.php?which=82453

# AUTHORS
Ozymandias was made by FCCCF.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
