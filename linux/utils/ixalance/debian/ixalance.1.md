% IXALANCE(1) ixalance 1.0.6 | User Commands
% Packaged for Debian/Ubuntu by Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5
% November 2026

# NAME

ixalance - player for The Black Lotus demos (.ixa files)

# SYNOPSIS

**ixalance** [*options*] *demo.ixa* [*options*]

**ixalance** **-h**

# DESCRIPTION

**ixalance** is the iXalance demo loading system written by The Black
Lotus (TBL) demo group, and ported to Linux and SDL by Jarno Paananen.
It loads TBL demos packed in **.ixa** archives (Stash, Astral Blur,
Jizz…), runs their 32-bit protected mode code and lets them display
graphics and play music.

This Debian version renders through SDL2 and plays music with
libopenmpt instead of the MIDAS Sound System. Each part of the demo
sets its own resolution (320×200, 640×480 or 800×600); the image is
scaled to the window size while keeping its aspect ratio, with black
borders when needed. The window can be resized.

Options can be given before or after the demo file.

# OPTIONS

**-s***W***x***H*
:   Set the initial size of the window to *W*×*H* pixels (for example
    **-s1280x800**). The default is 640×400.

**-d**
:   Write a debug log to *$XDG_STATE_HOME/ixalance/debug.txt*. Its
    location is printed on standard error.

**-t**
:   Print the number of frames per second on standard output.

**-F**
:   Start in fullscreen mode.

**-h**, **-\-help**
:   Print the list of options and exit.

The MIDAS options of the original program (**-m***x* mixing rate,
**-o***x* output mode, **-f***x* filter, **-i** oversampling) are
still accepted but ignored.

# KEYS

**F**
:   Switch between fullscreen and window. Fullscreen uses the desktop
    resolution (**SDL_WINDOW_FULLSCREEN_DESKTOP**).

**Esc**
:   Quit.

# FILES

*$XDG_STATE_HOME/ixalance/debug.txt*
:   Debug log written with **-d**. When **XDG_STATE_HOME** is not set,
    *~/.local/state/ixalance/debug.txt* is used.

# EXIT STATUS

**0**
:   The demo ended, or the user quit with **Esc**, or **-h** was given.

**1**
:   No demo file was given, or it cannot be read.

# BUGS

Only **.ixa** archives made with the TBL demo system can be played;
this is not a general DOS emulator. The demo code is native 32-bit x86
code, so the program only exists for i386.

# SEE ALSO

The iXalance page: <https://www.libsdl.org/projects/ixalance/>

The original iXalance/Linux page: <http://www.s2.org/iXalance/>

# AUTHORS

Jurjen Katsman (The Black Lotus) wrote the original iXalance system.
Jarno Paananen <jpaana@s2.org> ported it to Linux and SDL.

Packaged for Debian/Ubuntu by Nicolas HOUDELOT <nicolas@demosdebs.org>.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.

# COPYRIGHT

iXalance is distributed under the GNU General Public License, version 2
or later.
