% summerhack-by-thelab(6) Version 1.0+git20221216 | Summer Hack User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,The Lab
% 2026-12-02

# NAME
**summerhack-by-thelab** - Summer Hack, demo by The Lab

# SYNOPSIS
**summerhack-by-thelab** [**-m**] [**-r** [**-f** *fps*] [**-p** *path*]] [**-h**]

# DESCRIPTION
**Summer Hack** is an OpenGL demo by The Lab, released on 2005-09-15 and
made with the 3dengfx engine, with music by Tourmpadakis.

The Debian package is built from the sources and ported to SDL2. The demo
renders in 1440x1080 and starts in fullscreen; in a window, which can be
resized, the 4:3 aspect ratio is kept with black borders.

# OPTIONS
**-m**
:   Toggle the music (on by default).

**-r**
:   Render the demo as a sequence of Targa images instead of playing it.

**-f** *fps*
:   Frame rate of the rendering of **-r** (25 by default).

**-p** *path*
:   Directory of the images of **-r** (*frames* by default, relative to
    the current directory).

**-h**
:   Display the help of the command.

# KEYBOARD AND MOUSE CONTROLS
**f**
:   Toggle between fullscreen and window mode.

**Esc**, **q**
:   Quit. Closing the window also quits the demo.

**a**, **z**
:   Zoom the camera in and out (also with the mouse wheel).

Right mouse button
:   Drag to rotate and move the camera.

**\`** (backquote)
:   Save a screenshot (Targa) in the current directory.

# FILES
*/usr/share/summerhack-by-thelab/3dengfx.conf*
:   Resolution and fullscreen setting of the demo.

*/usr/share/summerhack-by-thelab/data/*
:   Images, 3D models, curves, particle systems and music of the demo.

*$XDG_STATE_HOME/summerhack-by-thelab/3dengfx.log*
:   Log of the 3dengfx engine (by default
    *~/.local/state/summerhack-by-thelab/3dengfx.log*).

# BUGS
No known bugs.

# SEE ALSO
Pouët page: <https://www.pouet.net/prod.php?which=18823>

3dengfx: <https://github.com/jtsiomb/3dengfx>

# AUTHORS
Demo code by Nuclear, 3D engine by Nuclear and Samurai, sound system by
Savvy, music by Tourmpadakis.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.

# COPYRIGHT
Released under the GNU General Public License.
