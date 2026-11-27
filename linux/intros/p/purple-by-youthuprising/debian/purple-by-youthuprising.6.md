% purple-by-youthuprising(6) Version 1.0 | Purple User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Youth Uprising
% 2026-11-27

# NAME

purple-by-youthuprising - Purple, a 64k intro by Youth Uprising

# SYNOPSIS

**purple-by-youthuprising** [**-f** | **-w**]

**purple-by-youthuprising** **-h**

# DESCRIPTION

**Purple** is an intro released by Youth Uprising at Icons 2007 (Finland),
in February 2007. It ranked 2nd in the combined 64k intro compo.

The intro lasts about two minutes, with the music "asterisk" by Thygrion,
then quits by itself. It is displayed in its original 4:3 ratio, with black
borders when the window or the screen has another ratio.

# OPTIONS

**-f**, **\--fullscreen**
:   Run in fullscreen, at the resolution of the desktop.

**-w**, **\--window**
:   Run in a resizable 1024x768 window. This is the default.

**-h**, **\--help**
:   Display a short help and exit.

# KEYS

**Esc**, **q**
:   Quit the intro. Closing the window also quits.

**f**
:   Toggle between fullscreen and window.

# FILES

*/usr/share/purple-by-youthuprising/asterisk.xm*
:   The music of the intro, played with libopenmpt.

*/usr/share/fonts/X11/Type1/c0648bt_.pfb*
:   The Bitstream Charter font (package xfonts-scalable, recommended), used
    for the texts, like in the original intro.

*/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf*
:   The font used when Bitstream Charter is not installed.

# BUGS

No known bugs.

# SEE ALSO

https://www.pouet.net/prod.php?which=29742

# AUTHORS

Thygrion (code, music) and Waffle (code) from Youth Uprising.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.

# COPYRIGHT

Purple is (C) 2007 Youth Uprising, released under the Creative Commons
Attribution-NonCommercial-ShareAlike 3.0 Unported license.
