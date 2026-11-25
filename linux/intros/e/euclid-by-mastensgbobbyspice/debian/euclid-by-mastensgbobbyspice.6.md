% euclid-by-mastensgbobbyspice(6) Version 1.0+1 | euclid User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,mastensg+Bobby Spice
% 2026-11-25

# NAME

euclid-by-mastensgbobbyspice - demo by mastensg and Bobby Spice

# SYNOPSIS

**euclid-by-mastensgbobbyspice** *WIDTH* *HEIGHT*

# DESCRIPTION

**euclid** is a Linux demo by mastensg and Bobby Spice, released at The
Gathering 2013 in March 2013, where it ranked 5th in the combined demo
competition. Fractals (Mandelbrot set, Koch curves) and fire effects are
computed by the CPU and shown with OpenGL.

The demo is rendered at the resolution given on the command line, then
scaled to the window or to the screen, keeping the aspect ratio. It
starts in a resizable window. The menu entry runs it at 800x600.

This package builds the demo from its sources, ported from GLUT and ALSA
to SDL2 and SDL2_mixer. The vertical synchronisation is enabled.

# OPTIONS

*WIDTH* *HEIGHT*
:   The rendering resolution of the demo, in pixels. Both arguments are
    required.

# KEYS

**F**
:   Toggle full screen.

**Escape**
:   Quit.

# FILES

*/usr/share/euclid-by-mastensgbobbyspice/euclid.ogg*
:   The music of the demo.

# BUGS

No known bugs.

# SEE ALSO

https://www.pouet.net/prod.php?which=61281

# AUTHORS

mastensg and Bobby Spice.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
