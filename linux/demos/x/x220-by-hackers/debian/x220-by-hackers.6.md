% x220-by-hackers(6) Version 1.0 | X220 User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Hackers
% 2026-12-03

# NAME
**x220-by-hackers** - X220, demo by Hackers

# SYNOPSIS
**x220-by-hackers** [*options*]

# DESCRIPTION
**X220** is a 100% software-rendered demo by Hackers, made for the Lenovo
X220 laptop and compatibles. It was released in May 2017 and ranked 2nd in
the freestyle competition of Skrolli Party 2017.

Without any option, the demo starts in fullscreen mode, at the desktop
resolution. The rendering uses several threads and AVX instructions: the
processor must support AVX.

# OPTIONS
Options are passed unchanged to the demo, and can be combined.

**\-\-windowed**
:   Start in a square window of 800x800 ("Desktop Adventures" mode, with a
    1:1 aspect ratio).

**\-\-maximized**
:   Start in a maximized window.

**\-\-fullscreen**
:   Start in fullscreen mode (default).

**\-\-display** *N*
:   Open the demo on the display number *N* (0 is the first screen).

**\-\-lores**, **\-\-medres**, **\-\-hires**
:   Use a low, medium or high rendering resolution. Try **\-\-lores** or
    **\-\-medres** if the demo is too slow on your computer.

**\-\-nosound**
:   Run without music.

**\-\-help**
:   Display the help of the launcher and exit.

# ENVIRONMENT
**SDL_AUDIODRIVER**
:   If the music plays on the wrong device, try **SDL_AUDIODRIVER=alsa**.

# FILES
*/usr/lib/x86_64-linux-gnu/x220-by-hackers/*
:   Executable and effect modules of the demo.

*/usr/share/x220-by-hackers/data/*
:   Data files of the demo (models, pictures and music).

# BUGS
The executable is only available for amd64, as Hackers did not release its
source code.

# SEE ALSO
Pouët page: <https://www.pouet.net/prod.php?which=70012>

# AUTHORS
Code and idea by Ash Checksum, game world and design help by Hi-Stack, music
by Van Damme.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
