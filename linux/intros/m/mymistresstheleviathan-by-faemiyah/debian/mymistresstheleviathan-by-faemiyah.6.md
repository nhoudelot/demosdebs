% mymistresstheleviathan-by-faemiyah(6) My Mistress the Leviathan User Manuals
% Nicolas HOUDELOT (nicolas@demosdebs.org),Claude Opus 5.5,Faemiyah
% 2026-11-26

# NAME
mymistresstheleviathan-by-faemiyah - run My Mistress the Leviathan, a 80k intro by Faemiyah

# SYNOPSIS
**mymistresstheleviathan-by-faemiyah** [*options*]

# DESCRIPTION
My Mistress the Leviathan is a 80k intro released by Faemiyah in August
2016. It ended 2nd in the real wild compo at Assembly 2016. It was made
for the Odroid C1+ (Linux).

Warma: animation, additional code, direction, graphics, models.
Trilkk: code. Juippi: music, synth.

The intro starts in fullscreen at the resolution of the desktop, without
changing the video mode. It is rendered at its own resolution (1280x720 by
default) and scaled to the screen or to the window, which can be resized,
with black bars that keep its aspect ratio.

# OPTIONS
**-w**, **\-\-window**
:   Start in a window instead of fullscreen.

**-r**, **\-\-resolution** *WIDTHxHEIGHT* | *HEIGHTp*
:   Rendering resolution, for example **1920x1080** or **1080p**
    (16:9 width).

**-d**, **\-\-developer**
:   Developer mode: no music, free camera, scene selection.

**-R**, **\-\-record**
:   Do not play the intro normally: save the audio as a .wav file and the
    frames as .png files in the current directory.

**-v**, **\-\-verbose**
:   Display extra debug information.

**-h**, **\-\-help**
:   Print the help text and exit.

# KEYS
**f**
:   Toggle between fullscreen and window.

**Escape**, **q**
:   Quit. Closing the window also quits. In developer mode, **q** moves
    the camera down instead.

In developer mode, **1** to **8** select a scene and **0** goes back to the
normal sequence, **w**, **a**, **s**, **d**, **e**, **q** move the camera,
the left mouse button turns it, **F1** and **F2** change the shadow
rendering.

# INFOS
https://www.pouet.net/prod.php?which=67930

https://github.com/faemiyah/faemiyah-demoscene_2016-08_80k-intro_my_mistress_the_leviathan

# BUGS
No known bugs.

# AUTHORS
This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
