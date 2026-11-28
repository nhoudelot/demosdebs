% vapors-by-sndels(6) Vapors User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,sndels
% 2026-11-28

# NAME
vapors-by-sndels - run Vapors, a demo by sndels

# SYNOPSIS
**vapors-by-sndels** [**\-\-help**]

# DESCRIPTION
Vapors is a Linux demo released by sndels in June 2017. It ended 2nd in the
combined demo competition at Graffathon 2017.

Credits: sndels (code, graphics), Creo (music: "Dimension").

The demo runs in fullscreen on the primary monitor, with V-Sync. It needs
OpenGL 4.1 (core profile). Press **Escape** to quit.

# OPTIONS
**\-\-help**
:   Display a short help and exit.

# FILES
*/usr/lib/x86_64-linux-gnu/vapors-by-sndels/sndels_vapor*
:   The precompiled executable of the demo, started from this directory by
    the launcher.

*/usr/lib/x86_64-linux-gnu/vapors-by-sndels/sync_\*.track*
:   The GNU Rocket tracks which synchronise the demo with the music.

*/usr/share/vapors-by-sndels/res/*
:   The GLSL shaders and the music of the demo. The music is shipped in FLAC
    format and converted to WAV at installation time.

# BUGS
The GLFW copy linked in the executable only supports X11: under Wayland,
the demo runs through XWayland.

# SEE ALSO
https://www.pouet.net/prod.php?which=81239

# AUTHORS
Vapors was made by sndels (Santeri Salmijärvi), with music by Creo.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
