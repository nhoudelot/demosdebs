% anrufausschweden-by-unik(6) anruf aus schweden User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,unik
% 2026-11-25

# NAME
anrufausschweden-by-unik - run anruf aus schweden, a 64k intro by unik

# SYNOPSIS
**anrufausschweden-by-unik** [**\-\-help**]

# DESCRIPTION
anruf aus schweden is a 64k intro released by unik in September 2004. It
ended 1st in the pc 64k competition at Evoke 2004.

Credits: warp (code), tomic (3D graphics), dhg (music).

The intro runs in a window. It plays its music on the OSS device
*/dev/dsp*: on a system running PulseAudio or PipeWire, install **osspd**
to hear it.

The original nfo asks for at least a Pentium III 800, a sound card and a
graphics card supporting pixel shaders 2.0 (Radeon 9500 or GeForce FX 5200),
and recommends enabling antialiasing in the graphics driver.

# OPTIONS
**\-\-help**
:   Display a short help and exit.

# FILES
*/usr/lib/i386-linux-gnu/anrufausschweden-by-unik/ikea*
:   The precompiled executable of the intro.

*/dev/dsp*
:   The OSS sound device used for the music.

# BUGS
Without */dev/dsp*, the intro runs silently. With osspd, the sound may
stutter on some systems.

# SEE ALSO
**osspd**(8), https://www.pouet.net/prod.php?which=13621

# AUTHORS
anruf aus schweden was made by unik: warp (code), tomic (3D graphics) and
dhg (music).

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
