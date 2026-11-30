% cuboidholiday-by-mikkosoftproductionsquadtrip(6) Version 1.0 | Cuboid Holiday User Manual
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Mikkosoft Productions & Quadtrip
% 2026-11-30

# NAME
**cuboidholiday-by-mikkosoftproductionsquadtrip** - Cuboid Holiday, a demo by Mikkosoft Productions & Quadtrip

# SYNOPSIS
**cuboidholiday-by-mikkosoftproductionsquadtrip** [*options*]

# DESCRIPTION
**Cuboid Holiday** is a demo by Mikkosoft Productions & Quadtrip, released in
June 2019. It was ranked 4th in the combined demo competition of Graffathon
2019.

Without option, it starts in a window and goes full screen after a short
delay. Press Enter during this delay to remain in the window. Press Escape to
quit.

# OPTIONS
**-f**, **\--fullscreen**[=*SIZE*]
:   Start in fullscreen mode. Cannot be used with **\--windowed**.

**-w**, **\--windowed**[=*SIZE*]
:   Start in windowed mode, without delay.

**\--no-music**
:   Disable music playback.

**\--fps**=*NUM*
:   Run at *NUM* frames per second.

**\--no-vsync**
:   Disable vertical sync.

**\--help**
:   Display the help of the launcher and exit.

# BUGS
The executable is the one provided upstream, for amd64. It uses Xlib and GLX,
so it needs XWayland on a Wayland desktop.

# SEE ALSO
Pouët page: <https://www.pouet.net/prod.php?which=81478>

# AUTHORS
Code by tdb and visy, music by pumpuli, voxel models by visy and lilo.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
