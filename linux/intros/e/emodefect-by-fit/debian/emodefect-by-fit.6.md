% emodefect-by-fit(6) Version 1.0 | Emo Defect User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Fit
% 2026-11-25

# NAME

emodefect-by-fit - 64k intro by Fit

# SYNOPSIS

**emodefect-by-fit** [**-w**]

# DESCRIPTION

**Emo Defect** is a 64k intro by Fit (The Fiture Crew), released at
Assembly 2006 in August 2006, where it ranked 5th in the combined 64k
competition.

The scene is rendered at the original resolution of 640x480, then scaled
to the window or to the screen, keeping the 4:3 aspect ratio. The intro
starts in full screen, at the resolution of the desktop, and quits by
itself at the end of the music.

This package builds the intro from its released sources, ported from
SDL 1.2 to SDL2. The vertical synchronisation is enabled.

# OPTIONS

**-w**
:   Run the intro in a resizable window instead of full screen. Any
    argument has the same effect.

# KEYS

**F**
:   Toggle full screen.

**Escape**, **Q**
:   Quit.

# FILES

*/usr/share/emodefect-by-fit/*
:   The music module (misty_luv2.mod) and the 3D objects (*.dump).

# BUGS

No known bugs.

# SEE ALSO

https://www.pouet.net/prod.php?which=25794

http://www.kameli.net/fit/

# AUTHORS

Marq (Fit): code, graphics.

Roz (Fit): music.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
