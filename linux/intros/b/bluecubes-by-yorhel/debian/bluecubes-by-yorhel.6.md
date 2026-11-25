% bluecubes-by-yorhel(6) Blue Cubes | Games Manual
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,YorHel
% 2026-11-25

# NAME

bluecubes-by-yorhel - Blue Cubes, a 64k intro by YorHel

# SYNOPSIS

**bluecubes-by-yorhel** [**-r** *1*|*2*|*3*] [**-w**]

# DESCRIPTION

**Blue Cubes** is a 64k intro by YorHel (Yoran Heling), released in August
2006 at Evoke, where it ranked 4th in the combined 64k competition.

The intro starts fullscreen at the desktop resolution. The picture keeps its
4:3 ratio, with black borders if needed, and the window can be resized.
The intro quits by itself at the end, after about 55 seconds.

# OPTIONS

**-r** *1*
:   Open an 800x600 window.

**-r** *2*
:   Open a 1024x768 window.

**-r** *3*
:   Open a 1280x960 window (the default size in window mode).

**-w**
:   Start in a window instead of fullscreen.

The size given with **-r** is used in window mode. In fullscreen mode, the
intro always uses the desktop resolution.

# KEYS

**F**
:   Toggle fullscreen.

**Esc**, **Q**
:   Quit.

# BUGS

The intro has no known bugs. Its timing follows the system clock, so the
display and the music stay synchronised whatever the refresh rate.

# SEE ALSO

https://www.pouet.net/prod.php?which=25866

# AUTHORS

Blue Cubes was written by Yoran Heling (YorHel) and is distributed under the
terms of the GNU General Public License, version 2 or later.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
