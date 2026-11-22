% viewflif(1) Version 0.4 | User Commands
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Jon Sneyers
% 2026-11-22

## NAME

**viewflif** - simple viewer for FLIF images and animations

## SYNOPSIS

**viewflif** *image.flif*

## DESCRIPTION

**viewflif** displays a FLIF (Free Lossless Image Format) image or
animation in an SDL2 window. The image is decoded progressively in a
separate thread, so a low-quality preview appears first and is refined as
decoding goes on. The window is then resized to the image size, or
maximized if the image covers more than 80% of the screen in both
dimensions. Animations are played in
a loop.

**viewflif** is mostly a demonstration of the progressive decoding API of
*libflif0*, not a convenient image viewer: it takes exactly one file name,
and has no zoom or navigation.

## OPTIONS

**viewflif** has no options. Without exactly one argument, it prints a
usage message and exits.

## KEYS

**q**
:   Quit. Closing the window also quits.

## SEE ALSO

**flif**(1)

<https://flif.info/>

## AUTHORS

**viewflif** was written by Jon Sneyers.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.

## COPYRIGHT

Copyright (C) 2015 Jon Sneyers.

**viewflif** is released under the Creative Commons CC0 1.0 Universal
license (public domain dedication).
