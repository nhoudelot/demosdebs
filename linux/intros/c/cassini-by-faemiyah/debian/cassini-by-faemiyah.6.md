% cassini-by-faemiyah(6) Version 1.0+git20190703 | Games Manual
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Faemiyah
% 2026-11-25

# NAME

cassini-by-faemiyah - Cassini, 40k intro by Faemiyah (Assembly 2018)

# SYNOPSIS

**cassini-by-faemiyah** [**-w**] [**-r** *resolution*] [**-d**] [**-R**]

**cassini-by-faemiyah** **-h**

# DESCRIPTION

**Cassini** is a 40k intro by Faemiyah, a tribute to the Cassini-Huygens
mission to Saturn. It was released at Assembly 2018 and ranked 3rd in the
40k intro competition.

This is the regular (non size-optimised) version of the intro, built from
the sources. It needs OpenGL 4.3. The intro starts in fullscreen by default.

Keys during playback:

**F**
:   Toggle fullscreen.

**Escape**
:   Quit.

# OPTIONS

**-w**, **\-\-window**
:   Start in a window instead of fullscreen. The window can be resized: the
    picture keeps its aspect ratio.

**-r**, **\-\-resolution** *resolution*
:   Rendering resolution, given as *WIDTH***x***HEIGHT* (for example
    **1920x1080**) or as *HEIGHT***p** (for example **1080p**, 16:9 width).
    The default is 720p.

**-d**, **\-\-developer**
:   Developer mode: show the mouse cursor and enable the interactive
    controls used to write the intro (camera, time, shader reload).

**-R**, **\-\-record**
:   Do not play the intro: render every frame and save it as
    *intro_NNNN.png* in the current directory.

**-h**, **\-\-help**
:   Print the list of options and exit.

# FILES

*/usr/share/cassini-by-faemiyah/*
:   GLSL shaders and precalculated music (*cassini.flac*).

*/usr/share/fonts/truetype/dejavu/DejaVuSerif-Italic.ttf*
:   Font used for the texts (package fonts-dejavu-extra).

# BUGS

The intro needs an OpenGL 4.3 driver.

# SEE ALSO

https://www.pouet.net/prod.php?which=77364

# AUTHORS

Juippi (synth, music, direction), Warma (fluid simulation, Cassini SDF,
additional direction) and Trilkk (everything else), of Faemiyah.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.

# COPYRIGHT

Copyright (c) 2018, Faemiyah. Released under the BSD 3-clause licence.
