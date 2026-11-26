% fortnight-by-mfx(6) Version 1.0 | Fortnight User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,mfx
% 2026-11-25

# NAME
fortnight-by-mfx - 64k intro by mfx, ranked 6th at The Party 2001

# SYNOPSIS
**fortnight-by-mfx** [**-w** | *effects*]

# DESCRIPTION
Fortnight is a Linux 64k intro released by mfx in December 2001, a
"crap in two weeks" intro that ranked 6th in the combined 64k competition
at The Party 2001. The source code was released with the intro.

The intro starts in fullscreen mode (640x480) and plays the whole
production once, then exits.

Credits:

: 216 (code), uncle-x (graphics, design), nosfe (graphics, video),
  dixan (music)

# OPTIONS
**-w**
:   Run the intro in a window instead of fullscreen. The intro also starts
    in a window when the name of the command ends with a **w**.

*effects*
:   Debugging option kept from the original source: a number whose bits
    select the effects to display instead of the normal sequence (1, 2, 4...).
    It cannot be combined with **-w**.

# KEYS
**Escape**, **q**
:   Quit the intro.

# ENVIRONMENT
**SDL12COMPAT_SYNC_TO_VBLANK**
:   The intro sets this variable to **1** (V-Sync enabled) when it is not
    already defined. Set it to **0** to disable V-Sync.

# FILES
*/usr/share/fortnight-by-mfx/dxn-sl2.xm*
:   Music module played by the intro (package fortnight-by-mfx-data).

# NOTES
Original notes from mfx (*/usr/share/doc/fortnight-by-mfx/infofile*):

    mfx goes open-source(*):
    'fortnight'
    a 'crap in two weeks' intro

    greets:
    phn, kooma, haujobb, exceed, calodox, retro a.c, damage, farb-rausch,
    byterapers, doomsday, dekadence and all the rest...

The Debian package replaces libmikmod with SDL_mixer, runs on SDL 1.2
through sdl12-compat, and is built for every architecture.

# BUGS
No known bugs.

# SEE ALSO
https://www.pouet.net/prod.php?which=4788

# AUTHORS
Fortnight was written by mfx: 216, uncle-x, nosfe and dixan.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
