% onceuponatimeintheeast-by-fit(6) Once upon a Time in the East User Manual
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Fit
% 2026-12-02

# NAME
**onceuponatimeintheeast-by-fit** - the command to run Once upon a Time in the East, a demo by Fit

# SYNOPSIS
**onceuponatimeintheeast-by-fit** [**-w**]

# DESCRIPTION
Once upon a Time in the East is a demo released by Fit in September 2012
at Buenzli, where it ranked 5th in the combined demo competition.

Code and graphics by Marq, graphics by manu, music by roz and yzi
(additional code by yzi).

The demo renders at 640x480. This build uses SDL2 instead of SDL 1.2:
the picture keeps its original 4:3 ratio in fullscreen and when the
window is resized, with black borders around it. V-Sync is enabled.

# KEYS
**Esc**, **q**
:   Quit. Closing the window also quits.

**f**
:   Toggle between fullscreen and window.

**Space**
:   Fast forward while the key is held down.

# OPTIONS
**-w**
:   Run the demo in a resizable window instead of fullscreen. By
    default, the demo runs fullscreen at the desktop resolution.

# FILES
*/usr/share/onceuponatimeintheeast-by-fit/data/*
:   Pictures, 3D model (*gun.bare*) and music module
    (*luckystalin_4.mod*) of the demo.

# BUGS
No known bugs.

# SEE ALSO
https://www.pouet.net/prod.php?which=59910

http://ftp.kameli.net/pub/fit/once_upon/

# AUTHORS
Once upon a Time in the East was made by Fit.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
