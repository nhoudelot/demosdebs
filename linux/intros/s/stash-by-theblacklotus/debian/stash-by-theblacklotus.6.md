% stash-by-theblacklotus(6) Version 1.0 | Stash User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,The Black Lotus
% 2026-11-28

# NAME
**stash-by-theblacklotus** - run the Stash 64k intro by The Black Lotus

# SYNOPSIS
**stash-by-theblacklotus** [**-\-fullscreen** | **-\-help**]

# DESCRIPTION
**Stash** is a 64\ KB intro released by **The Black Lotus** at The Party
1997, where it won the PC 64k competition. It features 3.5\ MB of
full-colour graphics and 4\ MB of music sampled at 16-bit/44\ kHz, all
packed into a 64\ KB executable.

This package plays the iXalance version of the intro (*STASH.IXA*) with
**ixalance**(1), which renders with SDL2 and plays the music with
libopenmpt. The intro starts in a resizable window; the aspect ratio is
kept, with black borders when needed.

# OPTIONS
**-\-fullscreen**
:   Start in fullscreen mode.

**-\-help**
:   Display usage information and exit.

# KEYS
**F**
:   Switch between fullscreen and window.

**Esc**
:   Quit.

# FILES
*/usr/share/stash-by-theblacklotus/STASH.IXA*
:   The intro, in the iXalance archive format.

# SEE ALSO
**ixalance**(1)

<https://www.pouet.net/prod.php?which=3>

# BUGS
No known bugs.

# AUTHORS
**Stash** was created by The Black Lotus: Jace and Balance (code), Nix
(code, protected mode and VESA), Probe (music), Danny (graphics) and
Sjaak/Trepaan (logos).

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.

# COPYRIGHT
Copyright 1997 The Black Lotus. The intro may be copied in its original,
complete form, for non-commercial use only. See
*/usr/share/doc/stash-by-theblacklotus/copyright*.
