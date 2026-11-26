% fiathomo-by-traction(6) Version 1.0 | Fiat Homo User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Traction
% 2026-11-25

# NAME
fiathomo-by-traction - 64k intro by Traction, ranked 4th at Assembly 2005

# SYNOPSIS
**fiathomo-by-traction** [**\-\-no-smooth**]

# DESCRIPTION
Fiat Homo is a 64k intro released by Traction in July 2005, ranked 4th in
the combined 64k competition at Assembly 2005. It was made without any
tool, "just by coding".

Credits:

: Preacher (code, concept, design), Vulture (additional code),
  kofeiini (bitmaps), griip (music)

The Linux port was made by Waffle/ExHouse from the source code released
by Preacher. The Debian package uses SDL2 instead of SDL 1.2, and
libopenmpt instead of FMOD Ex to play the music.

The intro starts in a resizable 1024x768 window, with V-Sync enabled. The
picture keeps its 4:3 aspect ratio when the window is resized.

# OPTIONS
**\-\-no-smooth**
:   Disable the smoothing (antialiasing) of points and lines.

# KEYS
**F**
:   Switch between window and fullscreen mode (full desktop resolution).

**Escape**, **Q**
:   Quit the intro.

# FILES
*/usr/share/fiathomo-by-traction/music.xm*
:   Music module played by the intro.

# BUGS
No known bugs.

# SEE ALSO
https://www.pouet.net/prod.php?which=18342

# AUTHORS
Fiat Homo was written by Traction: Preacher, Vulture, kofeiini and griip.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
