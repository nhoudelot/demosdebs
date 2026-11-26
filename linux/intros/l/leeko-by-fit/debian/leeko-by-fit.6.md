% leeko-by-fit(6) Leeko User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Fit
% 2026-11-26

# NAME
**leeko-by-fit** - the command to run Leeko, a 64k intro by Fit

# SYNOPSIS
**leeko-by-fit** [**-w**] [**-a**] [*WIDTH* *HEIGHT*]

# DESCRIPTION
Leeko is a 64k intro by Fit, released in August 2003 at Assembly, where it
ranked 3rd in the 64k competition. It was originally made for Linux.

Code and graphics by Marq, music by Roz.

This version is built from the sources, ported to SDL2. The 4:3 ratio of
the original is kept in fullscreen mode and when the window is resized,
with black borders around the picture.

# KEYS
**Escape**, **q**
:   Quit. Closing the window or clicking a mouse button also quits.

**f**
:   Switch between fullscreen mode and window.

# OPTIONS
**-w**
:   Start in a window instead of fullscreen mode. The window can be
    resized.

**-a**
:   Do not ask the NVIDIA driver for antialiasing (*__GL_FSAA_MODE*).

*WIDTH* *HEIGHT*
:   Size of the window, for example **1024 768**. The default is
    **640 480**. In fullscreen mode, the desktop resolution is used.

# ENVIRONMENT
**__GL_FSAA_MODE**
:   Antialiasing mode of the NVIDIA driver. If it is not set, and unless
    **-a** is given, the intro sets it to 4.

# BUGS
No known bugs.

# SEE ALSO
https://www.pouet.net/prod.php?which=10576

http://www.kameli.net/fit/

# AUTHORS
Leeko was written by Marq and Roz of Fit.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
