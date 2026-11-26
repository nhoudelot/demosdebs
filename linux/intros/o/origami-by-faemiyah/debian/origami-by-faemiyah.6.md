% origami-by-faemiyah(6) Origami User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Faemiyah
% 2026-11-27

# NAME
**origami-by-faemiyah** - run Origami, a 32k intro by Faemiyah

# SYNOPSIS
**origami-by-faemiyah** [**-f**] [**-d**] [**-r** *WIDTH*x*HEIGHT*] [**-fr** *WIDTH*x*HEIGHT*]

# DESCRIPTION
**Origami** is a 32k intro for Linux released by Faemiyah in July 2005. It
ranked 3rd in the combined 64k intro competition at Assembly 2005.

Code by Trilkk, additional code by Warma, music by Juippi.

Started without any option, the intro opens a GTK dialog to choose the
resolution, the fractal resolution, the fullscreen mode and the debug keys.
With at least one option, the dialog is skipped and the intro starts in a
window unless **-f** is given.

# OPTIONS
**-f**, **\--fullscreen**
:   Start in fullscreen mode (default: window).

**-d**, **\--debugkeys**
:   Enable the debug keys (see **KEYS**).

**-r**, **\--resolution** *WIDTH*x*HEIGHT*
:   Rendering resolution, from 160x120 to 3840x2160 (default: 800x600).

**-fr**, **\--fresolution** *WIDTH*x*HEIGHT*
:   Resolution of the computed fractals, from 160x120 to 1600x1200 (default:
    512x384). It is reduced to fit the rendering resolution and an internal
    buffer of 1024x768 pixels.

# KEYS
**Escape**, **q**
:   Quit. Closing the window quits too.

**f**
:   Toggle between fullscreen and window. The window can be resized: the
    picture keeps its ratio, with black borders.

**Left**, **Right**
:   With the debug keys only: rewind or skip forward.

**Space**
:   With the debug keys only: print the current time on the standard output.

# SEE ALSO
https://www.pouet.net/prod.php?which=18347

# BUGS
No known bugs.

# AUTHORS
Origami was written by Trilkk, Warma and Juippi (Faemiyah).

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.

# COPYRIGHT
Copyright (c) 2005, Faemiyah. Distributed under the BSD-3-Clause license.
