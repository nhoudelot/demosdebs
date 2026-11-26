% itsfullofstars-by-traction(6) Version 1.0 | It's Full of Stars User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Traction
% 2026-11-26

# NAME

itsfullofstars-by-traction - It's Full of Stars, 64k intro by Traction

# SYNOPSIS

**itsfullofstars-by-traction** [*OPTION*]

# DESCRIPTION

It's Full of Stars is a 64k intro by Traction, released in March 2006 at
ifparty, where it ranked 2nd in the combined 64k competition.

Preacher: code, visuals.
griip: music.

The intro starts in fullscreen at the desktop resolution. Its picture keeps
the original 4:3 ratio, with black bars on wider or taller screens and
windows. The display is synchronised with the vertical refresh of the
screen (V-Sync). The intro ends by itself after about five minutes.

# OPTIONS

**-f**, **\-\-fullscreen**
:   Run in fullscreen. This is the default.

**-w**, **\-\-window**
:   Run in a resizable window of 800x600 pixels.

**-h**, **\-\-help**
:   Display a short help and exit.

# KEYS

**Escape**, **q**
:   Quit. Closing the window also quits.

**f**
:   Toggle between fullscreen and window.

# FILES

*/usr/share/itsfullofstars-by-traction/music.xm*
:   The music of the intro, played with libopenmpt. Without this file, or
    without an audio device, the intro runs without music.

# BUGS

No known bugs.

# SEE ALSO

https://www.pouet.net/prod.php?which=24373

# AUTHORS

It's Full of Stars was written by Preacher (code, visuals) and griip
(music) of Traction.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
