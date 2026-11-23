% openmascot(1) Version 1.1 | User Commands
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,LoganTann
% 2026-11-23

# NAME

**openmascot** - shimeji-like mascot for the X11 desktop

# SYNOPSIS

**openmascot**

# DESCRIPTION

**OpenMascot** is a rewrite in C++ of the idea of *Shimeji*: a small
character lives on the desktop, above the other windows. It falls down to
the bottom of the work area (the screen without the panels), and can be
picked up and thrown with the mouse.

The program is unfinished: only one mascot and one sprite exist, and the
walking, climbing and reproduction behaviours described in the upstream
documentation are not implemented.

The mascot is a borderless 128x128 window, shaped with the X11 SHAPE
extension and kept above the other windows with the EWMH hints of the
window manager. It needs an X11 session (or XWayland).

# OPTIONS

**openmascot** has no command-line option. Any argument is ignored.

# CONTROLS

**Left mouse button**
:   Pick the mascot up and drag it. When the button is released, the
    mascot is thrown in the direction of the movement, then falls down.

**Escape**
:   Quit, when the mascot window has the keyboard focus.

# FILES

*/usr/share/openmascot/img/shime1.png*
:   Sprite of the mascot.

# BUGS

There is no menu, and the mascot window rarely gets the keyboard focus:
stop the program with the window manager or with **pkill openmascot**
when Escape has no effect.

The upstream repository (<https://github.com/LoganTann/OpenMascot>) has
been removed: bugs cannot be reported there anymore.

# AUTHORS

OpenMascot was written by Logan Tann.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.

# COPYRIGHT

Copyright (c) 2019, 2020 Logan Tann. OpenMascot is distributed under the
MIT license, see */usr/share/doc/openmascot/copyright*.
