% abouttime-by-approximate(6) About Time User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Approximate
% 2026-11-25

# NAME
abouttime-by-approximate - run About Time, a 64k intro by Approximate

# SYNOPSIS
**abouttime-by-approximate** [**\-\-help**]

# DESCRIPTION
About Time is a Linux 64k intro released by Approximate in September 2008.
It ended 2nd in the combined demo competition at Sundown 2008.

Credits: Cryptic (code, graphics), velo (additional graphics), MeteoriK
(synthesizer).

# OPTIONS
**\-\-help**
:   Display a short help and exit.

# FILES
*/usr/lib/i386-linux-gnu/abouttime-by-approximate/approximate_about_time.elf*
:   The precompiled executable of the intro, unpacked from its UPX
    party version.

*/usr/lib/i386-linux-gnu/abouttime-by-approximate/libinitshim.so*
:   A small library preloaded by the launcher. It provides the _init
    function that the executable needs and that glibc no longer exports.

# BUGS
No known bugs.

# SEE ALSO
https://www.pouet.net/prod.php?which=51667

# AUTHORS
About Time was made by Approximate: Cryptic (code, graphics), velo
(additional graphics) and MeteoriK (synthesizer).

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
