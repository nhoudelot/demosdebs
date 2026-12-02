% nordlicht2015invitation-by-wddkbc(6) Version 1.0+git20150405 | Nordlicht 2015 invitation User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,WDDKBC
% 2026-12-02

# NAME
nordlicht2015invitation-by-wddkbc - run the Imvitation demo, invitation to Nordlicht 2015

# SYNOPSIS
**nordlicht2015invitation-by-wddkbc**

# DESCRIPTION
**Imvitation** is the invitation to the Nordlicht 2015 demoparty, released by
Wursthupe, Digital Demolition Krew and Brain Control (WDDKBC) in April 2015.
It ranked 13th in the PC demo competition at Revision 2015.

The demo opens in a resizable 1280x720 window. The 16:9 aspect ratio is kept
when the window is resized or in fullscreen: black bars fill the remaining
space. The demo quits by itself when the music ends.

This Debian version uses SDL2, SDL2_mixer and libepoxy instead of GLFW, GLEW
and BASS, so it runs natively under X11 and Wayland.

# OPTIONS
The program has no command line options.

# KEYS
**Escape**, **q**
:   Quit the demo. Closing the window also quits.

**f**
:   Toggle between fullscreen (desktop resolution) and window.

**Space**
:   Pause or resume the demo.

**Left**, **Right**
:   Go back or forward one second.

**Up**, **Down**
:   Go back or forward ten seconds.

**1** ... **9**, **0**
:   Jump to the beginning of scene 1 to 9, or 10.

# FILES
*/usr/share/nordlicht2015invitation-by-wddkbc/data/*
:   Music, textures, models and shaders of the demo.

# CREDITS
dojoe (code), T$ (code, graphics), OhLi (graphics, modeling), dstar (logo),
Widdy (modeling), Skyrunner (music).

# SEE ALSO
https://www.pouet.net/prod.php?which=65385

https://github.com/dop3j0e/imvitation

# BUGS
No known bugs.

# AUTHORS
This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
