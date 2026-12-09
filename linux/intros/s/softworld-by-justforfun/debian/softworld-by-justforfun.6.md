% softworld-by-justforfun(6) Softworld User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Just For Fun
% 2026-12-08

# NAME
**softworld-by-justforfun** - the command to run Softworld, a 64k intro by Just For Fun

# SYNOPSIS
**softworld-by-justforfun** [*OPTION*]

# DESCRIPTION
Softworld is a 64k OpenGL intro by Just For Fun, released in March 2002
at Synthesis Party (Corbeil-Essonnes, France), where it ranked 2nd in the
PC 64k intro competition.

This version is built from the original Windows sources, ported to SDL2,
with libxmp for the music. The intro quits at the end of the music.

The 4:3 ratio of the original 640x480 screen is kept in fullscreen mode
and when the window is resized, with black borders around the picture.

# KEYS
**Escape**, **q**
:   Quit. Closing the window also quits.

**f**
:   Switch between fullscreen mode and window.

# OPTIONS
**-f**, **\-\-fullscreen**
:   Run in fullscreen mode, at the desktop resolution. This is the default.

**-w**, **\-\-window**
:   Run in a 640x480 window, which can be resized.

**-h**, **\-\-help**
:   Display a short help and exit.

# BUGS
No known bugs.

# SEE ALSO
https://www.pouet.net/prod.php?which=5339

# AUTHORS
Softworld was made by Just For Fun: code by Judge Miguel, King Valjean and
White Stallion, graphics by Bat (3D) and Exocet (2D), star object by Shi,
music by Benji.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
