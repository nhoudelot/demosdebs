% neandertaler(6) Version 1.0 | Nean der taler User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Macaw,Prat,Marq
% 2026-11-26

# NAME
**neandertaler** - run Nean der taler, 64k intro ranked 2nd at The Party 2000

# SYNOPSIS
**neandertaler** [**-f**|**\--fullscreen**] [**-w**|**\--window**] [**-h**|**\--help**]

# DESCRIPTION
**Nean der taler** is a 64k intro released at The Party 2000 in
December 2000, where it ranked 2nd in the 64k intro competition.

Macaw/Non Alien Nature 5: code. Prat/Bypass: music. Marq/Fit: Unix port.

The Debian package uses an SDL2 port of the Unix version: the intro runs
in a resizable window by default and always keeps its original 4:3
ratio, with black bars when needed.

# OPTIONS
**-f**, **\--fullscreen**
:   Start in fullscreen.

**-w**, **\--window**
:   Start in a window (default).

**-h**, **\--help**
:   Display a short help message and exit.

# KEYS
**f**, **Space**
:   Toggle between fullscreen and window.

**Escape**, **q**
:   Quit the intro. Closing the window quits too.

# FILES
*/usr/share/neandertaler/data/*
:   Pictures and music (far_away.xm) of the intro.

# BUGS
The intro does not stop by itself when the music ends.

# SEE ALSO
https://www.pouet.net/prod.php?which=1225

# AUTHORS
Macaw, Prat and Marq wrote the intro and its Unix port.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
