% jizz-by-theblacklotus(6) Version 1.0 | Games
% Packaged for Debian/Ubuntu by Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,The Black Lotus
% 2026-11-26

# NAME
**jizz-by-theblacklotus** - launch the Jizz 64 KB intro by The Black Lotus

# SYNOPSIS
**jizz-by-theblacklotus** [**--help**]

# DESCRIPTION
**Jizz** is a 64 KB intro created by *The Black Lotus* for the Wired'97
demoparty in 1997, where it won the PC 64k intro competition.

The demo requires a 486DX processor and a 320×200 display in 15 or 16 bits
per pixel. For optimal performance, an iP166 processor or faster is
recommended, along with a GUS sound card with 1 MB of RAM and VBE 2.0
support with linear framebuffer (LFB) access.

This Debian/Ubuntu package runs the demo using the **ixalance**(1) emulator.

# OPTIONS
**--help**
:   Display usage information and exit.

# EXIT STATUS
**0**
:   Success.

**1**
:   Invalid argument or usage error.

# FILES
*/usr/share/jizz-by-theblacklotus/JIZZ.IXA*
:   The demo archive used by the ixalance emulator.

*/usr/share/doc/jizz-by-theblacklotus/JIZZ.DOC*
:   The original info file of the intro (credits, greetings, license).

# SEE ALSO
**ixalance**(1), <https://www.pouet.net/prod.php?which=2>

# BUGS
No known bugs. Please report bugs to the Debian package maintainer.

# AUTHOR
Jizz was made by The Black Lotus: Jace (code, design, graphics, JPEG
cruncher), Probe (music, MP4 cruncher), Nix (vector engine, blobs), Ballein
(VESA code) and Sjaak/TRP ("jizz" logo).

Packaged for Debian/Ubuntu by Nicolas HOUDELOT \<nicolas@demosdebs.org\>

This manual page was updated by Claude Opus 5.5 \<noreply@anthropic.com\>
for the Debian package, and reviewed by Nicolas HOUDELOT
\<nicolas@demosdebs.org\>.

# COPYRIGHT
Copyright 1997 The Black Lotus. Free to copy and spread for non-commercial
use only, in complete and unmodified form; see JIZZ.DOC.
