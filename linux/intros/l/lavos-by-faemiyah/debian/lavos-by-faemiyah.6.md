% lavos-by-faemiyah(6) Lavos User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Faemiyah
% 2026-11-26

# NAME
**lavos-by-faemiyah** - the command to run Lavos, a 16k intro by Faemiyah

# SYNOPSIS
**lavos-by-faemiyah** [*OPTION*]...

# DESCRIPTION
Lavos is a 16k intro by Faemiyah, released in March 2014 at Tokyo Demo
Fest, where it ranked 1st in the wild competition. It was made for
FreeBSD-ia32; the Linux and Windows ports do not fit into 16k.

Matti Henttonen (collateralburger): synth and music.\
Vantte Kilappa (Warma): 'Lavos' shape code.\
Tatu Kilappa (Trilkk): all other code.

This version is built from the sources, with SDL2. The picture is
rendered at the chosen resolution (1280x720 by default), then displayed
with its ratio kept, in fullscreen mode and when the window is resized,
with black borders around it.

# KEYS
**Escape**, **q**
:   Quit. Closing the window also quits. In developer mode, **q** moves
    the camera down instead.

**f**
:   Switch between fullscreen mode and window.

# OPTIONS
**-d**, **\-\-developer**
:   Developer mode: no music, free camera. **w**, **a**, **s**, **d**,
    **e** and **q** move the camera, the mouse with the left button held
    turns it, **Shift** moves faster, **1** to **5** select the effect and
    **Alt** moves in time.

**-R**, **\-\-record**
:   Do not play the intro normally: save the audio as raw data and every
    frame as a PNG file, in the current directory.

**-r**, **\-\-resolution** *WIDTH*x*HEIGHT*
:   Render the intro at this resolution, for example **1920x1080**.
    The default is **1280x720**.

**-w**, **\-\-window**
:   Start in a window instead of fullscreen mode. The window can be
    resized.

**-h**, **\-\-help**
:   Display a short help and exit.

# FILES
*lavos.raw*, *lavos_NNNN.png*
:   Audio and frames written in the current directory with **\-\-record**.

# BUGS
No known bugs.

# SEE ALSO
https://www.pouet.net/prod.php?which=62833

https://github.com/faemiyah/faemiyah-demoscene_2014-03_16k-intro_lavos

# AUTHORS
Lavos was written by collateralburger, Warma and Trilkk of Faemiyah.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.

# COPYRIGHT
Copyright (c) 2014, Faemiyah. Distributed under the BSD-3-Clause license.
