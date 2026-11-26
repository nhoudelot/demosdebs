% junamatkailuintro-by-faemiyah(6) Version 1.0+git20170414 | Games
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Faemiyah
% 2026-11-26

# NAME

junamatkailuintro-by-faemiyah - 64k intro by Faemiyah (Revision 2015)

# SYNOPSIS

**junamatkailuintro-by-faemiyah** [**-w**] [**-r** *WIDTHxHEIGHT*] [**-d**] [**-R**]

**junamatkailuintro-by-faemiyah** **-h**

# DESCRIPTION

**Junamatkailuintro** is a 64k intro by Faemiyah (code: TheFlash and Trilkk,
music and synthesizer: collateralburger), written for the Raspberry Pi and
released at the Revision 2015 demoparty, where it took 11th place in the wild
compo. It shows a train trip through a "Casio toytown" landscape and lasts
about two minutes.

By default the intro runs fullscreen at the desktop resolution. The image is
rendered at 1280x720 and scaled to the window with black bars, so the 16:9
aspect ratio is always kept. The window can be resized freely.

# OPTIONS

**-w**, **\-\-window**
:   Start in a window instead of fullscreen.

**-r**, **\-\-resolution** *WIDTHxHEIGHT*
:   Rendering resolution, for example **1920x1080**. The form *HEIGHTp*
    (for example **1080p**) selects a 16:9 resolution of that height. In
    window mode, this is also the initial size of the window. The default is
    **1280x720**.

**-d**, **\-\-developer**
:   Developer mode: show the mouse cursor and allow free camera movement and
    moving through time (see **KEYS**).

**-R**, **\-\-record**
:   Do not play the intro normally. Instead, write every frame (50 per
    second) as **tdf\_NNNN.png** and the whole soundtrack as **tdf.raw**
    (raw signed 16-bit little-endian stereo PCM at 44100 Hz) in the current
    directory. Press Escape to stop.

**-h**, **\-\-help**
:   Print a short help text and exit.

# KEYS

**Escape**, **q**
:   Quit. In developer mode, **q** moves the camera down instead.

**f**
:   Toggle between fullscreen and window.

Closing the window also quits the intro.

In developer mode (**-d**) only:

**w**, **s**, **a**, **d**
:   Move the camera forward, backward, left and right.

**e**, **q**
:   Move the camera up and down.

**Shift**
:   Move faster while held.

**Left Alt**, **Right Alt** (**AltGr**)
:   Move backward or forward in time while held.

**Space**
:   Print the current camera position on the standard output.

**Left mouse button**
:   Hold and drag to look around.

# FILES

*tdf.raw*, *tdf_NNNN.png*
:   Written in the current directory by **\-\-record** only.

# BUGS

The help text printed by **-h** says that **\-\-record** saves the audio as
a .wav file; it is actually written as raw PCM in *tdf.raw*.

# SEE ALSO

<https://www.pouet.net/prod.php?which=65374>,
<https://github.com/faemiyah/faemiyah-demoscene_2015-04_64k-intro_junamatkailuintro>

# AUTHORS

Junamatkailuintro was made by Faemiyah: TheFlash and Trilkk (code) and
collateralburger (music and synthesizer).

The SDL2 port, the fullscreen toggle and the resizable window were added for
the Debian package by Nicolas HOUDELOT <nicolas@demosdebs.org>.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.

# COPYRIGHT

Copyright (c) 2015, Faemiyah. Distributed under the 3-clause BSD license.
