% kebab-by-rebel(6) Version 1.0+2 | Games Manual
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Rebel
% 2026-11-26

# NAME
kebab-by-rebel - Kebab, a text-mode intro by Rebel

# SYNOPSIS
**kebab-by-rebel**

# DESCRIPTION
**Kebab** is a Linux text-mode intro by Rebel (code) with music by
Jallabert, released in July 2006. It ranked 3rd in the combined demo
competition at Birdie 2006 (Sweden).

The whole intro is drawn in the terminal with ANSI colour escape
sequences: plasmas, fire, fireworks, worms, a moonwalking man and a sine
scroller, on two XM modules played with SDL2_mixer. It lasts about two
and a half minutes, then the end screen stays visible while the music
fades out.

Run it in a colour terminal of at least 80 columns and 24 lines: only
the top left 80x24 area is used. Launched from the desktop menu, it
opens in the default terminal emulator.

# OPTIONS
The program has no options.

# KEYS
**Ctrl+C**
:   Quit the intro. The colours and the cursor of the terminal are
    restored.

# FILES
*/usr/share/kebab-by-rebel/*
:   ASCII pictures (*grafik/*) and music modules (*kebab.xm*,
    *knark.xm*).

# BUGS
A terminal smaller than 80x24 scrolls and garbles the picture.

# SEE ALSO
https://www.pouet.net/prod.php?which=52832

# AUTHORS
Kebab was written by Rebel, with music by Jallabert.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
