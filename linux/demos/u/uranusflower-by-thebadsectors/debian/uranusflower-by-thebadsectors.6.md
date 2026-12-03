% uranusflower-by-thebadsectors(6) Version 1.6 | Uranus Flowers User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,The Bad Sectors
% 2026-12-03

# NAME

uranusflower-by-thebadsectors - Uranus Flowers, demo by The Bad Sectors

# SYNOPSIS

**uranusflower-by-thebadsectors** [**\--help**]

# DESCRIPTION

**Uranus Flowers** is a demo by The Bad Sectors, released at Tokyo Demo
Fest 2014 in March 2014, where it ended 4th in the demo competition. It
was first written for the Raspberry Pi 1.

This package contains the final version 1.6 of the demo, released in July
2020. When it starts, a configuration window lets you choose the
resolution, the rendering profile (GLSL shaders or texture combiners) and
the antialiasing before the demo begins. Both profiles look the same.

The demo uses SDL2 and OpenGL. The launcher selects the X11 video driver
of SDL2, because the demo calls GLX directly: under Wayland, it runs
through XWayland.

On a Raspberry Pi 2, 3 or 4 (armhf), the demo needs the OpenGL "Fake KMS"
or "Full KMS" driver and at least 128 MiB of GPU memory (256 MiB for full
HD). Upstream advises to disable the compositor and to leave the
antialiasing disabled on this hardware.

# OPTIONS

**\--help**
:   Display help for the command and exit.

# FILES

*/usr/lib/uranusflower-by-thebadsectors/tbs-uranus*
:   The executable of the demo, unpacked from its UPX upstream version.

*/usr/share/uranusflower-by-thebadsectors/tbs-uranus.dpk*
:   The data archive of the demo.

*/usr/share/uranusflower-by-thebadsectors/uranus_flowers.ogg*
:   The music of the demo.

*/usr/share/doc/uranusflower-by-thebadsectors/file_id.diz*
:   The upstream notes of the demo.

# BUGS

No known bugs.

# SEE ALSO

https://www.pouet.net/prod.php?which=62831

# AUTHORS

Blueghost (The Bad Sectors): code, music, graphics.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
