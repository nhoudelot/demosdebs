% micery-by-fitandbandwagon(6) Micery User Manuals
% Nicolas HOUDELOT (nicolas@demosdebs.org),Claude Opus 5.5,Fit and Bandwagon
% 2026-11-26

# NAME
micery-by-fitandbandwagon - run Micery, a demo by Fit and Bandwagon

# SYNOPSIS
**micery-by-fitandbandwagon** [**-w**] [*width* *height*]

# DESCRIPTION
Micery is a demo released by Fit and Bandwagon in January 2004.
It ended 2nd in the dynamic demo compo at The Alternative Party 2004.

NF/Bandwagon : 3D code, steering algorithms, music
Marq/Fit     : wavefront loader, soft synth, models

The demo starts in fullscreen, at the resolution of the desktop. The 4:3
picture is never stretched: black bars fill the rest of the screen or of the
window, which can be resized.

# OPTIONS
**-w**
:   Start in a window instead of fullscreen. It must be the first argument.

*width* *height*
:   Size of the window, 800x600 by default (for example **-w 1024 768**).
    In fullscreen, the demo uses the size of the desktop.

# KEYS
**f**
:   Toggle between fullscreen and window.

**Escape**, **q**
:   Quit: the mice leave the screen first; press again to quit at once.
    Closing the window also quits.

# FILES
*/usr/share/micery-by-fitandbandwagon/data/*
:   Models, font and mouse paths of the demo.

# INFOS
https://www.pouet.net/prod.php?which=11369

Created on Linux & Mac OS X using free tools such as GCC, gmake, FTE,
RCS and Wings 3D. SDL takes care of the platform-specific details such as
screen and sound handling. The Debian package uses SDL2.

# BUGS
No known bugs.

# AUTHORS
This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
