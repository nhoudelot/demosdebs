% zipline-by-thebadsectors(6) Zipline User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,The Bad Sectors
% 2026-11-28

# NAME
**zipline-by-thebadsectors** - the command to run Zipline, a demo by The Bad Sectors

# SYNOPSIS
**zipline-by-thebadsectors** [**\--forcepbo**]

**zipline-by-thebadsectors** **\--help**

# DESCRIPTION
**Zipline** is a short OpenGL demo by Blueghost of The Bad Sectors, made with
the Enthusiast Engine v1.6. It was released in June 2020 and ranked 2nd at the
Just For Fun 30 Seconds Demo Compo organized by scene.hu.

The demo starts with a configuration window:

**Resolution**
:   from 640x480 to 3840x2160, or the current resolution of the desktop.

**Aspect ratio**
:   automatic, 4:3, 16:9 or 16:10.

**Fullscreen**, **Antialiasing**, **Music**, **VBO support**
:   switches that can be turned on or off.

**GLSL shaders**
:   the default renderer, it needs OpenGL 2.0.

**Texture combiners**
:   a fallback renderer for very old GPUs (OpenGL 1.3, for example a GeForce
    256). One post-processing effect is missing in this mode.

Click **START DEMO** to run the demo. The average frame rate is printed on the
standard output when the demo ends.

# OPTIONS
**\--forcepbo**
:   Use pixel buffer objects even when the OpenGL version is lower than 2.1.
    By default the engine disables them in that case, because they may be slow.

**\--help**
:   Display help for the command.

# REQUIREMENTS
64 MB of free memory and an OpenGL 2.0 compatible graphics card (OpenGL 1.3 with
texture combiners).

# FILES
*/usr/lib/\<multiarch\>/zipline-by-thebadsectors/*
:   the executable of the demo, run from this directory by the launcher.

*/usr/share/zipline-by-thebadsectors/tbs-zipline.dpk*, */usr/share/zipline-by-thebadsectors/zipline.ogg*
:   the data archive and the music.

# BUGS
No known bugs. The upstream executable is prebuilt and does not request
vertical synchronization itself.

# SEE ALSO
Pouët page: <https://www.pouet.net/prod.php?which=85913>

Demozoo entry: <https://demozoo.org/productions/279433/>

The Bad Sectors homepage: <https://tbs.untergrund.net/demos.html>

# AUTHORS
Code, graphics and music by Blueghost of The Bad Sectors.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
