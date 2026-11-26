% missingthedeadline-by-name(6) missing the deadline User Manuals
% Nicolas HOUDELOT (nicolas@demosdebs.org),Claude Opus 5.5,name
% 2026-11-26

# NAME
missingthedeadline-by-name - run missing the deadline, an intro by name

# SYNOPSIS
**missingthedeadline-by-name** [**\-\-help**]

# DESCRIPTION
missing the deadline is an intro released by name in August 2018.
It ended 19th in the fast demo (one effect) compo at Assembly 2018.

The intro runs in fullscreen and switches the primary screen to 1920x1080
while it runs. The music is an OpenMPT module played with libopenmpt.

# OPTIONS
**\-\-help**
:   Display a short help text and exit.

# KEYS
**Escape**
:   Quit, and restore the resolution of the screen.

# FILES
*/usr/share/missingthedeadline-by-name/song.mptm*
:   Music of the intro.

# INFOS
https://www.pouet.net/prod.php?which=77431

# BUGS
The intro is a prebuilt executable without source code: its behaviour
cannot be changed.

If the intro is killed instead of being closed with Escape, the screen
stays at 1920x1080. Restore it with **xrandr**(1) or with the display
settings of the desktop.

The module asks for a VST plugin ("4Front Piano") that libopenmpt cannot
load, and prints a warning: this instrument is silent.

# SEE ALSO
**xrandr**(1)

# AUTHORS
This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
