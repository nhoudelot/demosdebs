% ephemera-by-approximate(6) Version 1.0 | ephemera User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Approximate
% 2026-11-25

# NAME

ephemera-by-approximate - 64k intro by Approximate

# SYNOPSIS

**ephemera-by-approximate** [**\--help**]

# DESCRIPTION

**ephemera** is a Linux 64k intro by Approximate, released at Sundown
2009 in September 2009, where it ranked 1st in the combined 64k/4k
competition.

At startup, a small window lets you choose the resolution and the
display mode before the intro begins. The intro uses SDL 1.2, provided
by sdl12-compat, and OpenGL. The launcher enables the vertical
synchronisation.

This package contains the precompiled i386 executable of the intro. As
explained in the upstream README.txt, the party version was built with
g++, stripped with sstrip from ELFkickers and packed with UPX to about
76.5 kB. The package installs the unpacked executable (about 210 kB),
whose dependencies can be read by the system tools.

# OPTIONS

**\--help**
:   Display help for the command and exit.

# FILES

*/usr/lib/i386-linux-gnu/ephemera-by-approximate/ephemerafinal32bit*
:   The executable of the intro.

*/usr/share/doc/ephemera-by-approximate/README.txt*
:   The upstream notes of the intro.

# BUGS

No known bugs.

# SEE ALSO

https://www.pouet.net/prod.php?which=53833

# AUTHORS

Cryptic (Approximate): code, design.

velo (Approximate): graphics.

MeteoriK (Approximate): music, synthesizer.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
