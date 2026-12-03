% vintageii-by-outbreak(6) Version 1.0 | Vintage II User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Outbreak
% 2026-12-03

# NAME
vintageii-by-outbreak - Vintage II, demo by Outbreak ranked 1st at Compusphere 2008

# SYNOPSIS
**vintageii-by-outbreak** [**\-\-help**]

# DESCRIPTION
**Vintage II** is an OpenGL demo by the Swedish group Outbreak, released in
June 2008. It ranked 1st in the combined demo/intro competition at
Compusphere 2008.

The demo runs in a 1280x720 window. The Debian package starts it in windowed
mode instead of the original full screen mode, which is annoying on setups
with several screens.

This package contains the precompiled 32-bit executable of the original
release: it needs the i386 architecture to be enabled on 64-bit systems.

# OPTIONS
**\-\-help**
:   Display a short help message and exit.

# FILES
*/usr/lib/i386-linux-gnu/vintageii-by-outbreak/vintageII.elf*
:   The demo executable.

*/usr/share/vintageii-by-outbreak/setup.xml*
:   Demo settings: window size, full screen mode, music.

*/usr/share/vintageii-by-outbreak/vintageII.dat*, */usr/share/vintageii-by-outbreak/vintageII.ogg*
:   Demo data and music.

# BUGS
The resolution can be changed in *setup.xml*, but the picture is then
stretched, as the upstream readme.txt explains.

# SEE ALSO
https://www.pouet.net/prod.php?which=50831

https://demozoo.org/productions/85884/

# AUTHORS
Vintage II was made by Outbreak.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
