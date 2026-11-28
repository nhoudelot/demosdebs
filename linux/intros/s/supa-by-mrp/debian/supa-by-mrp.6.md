% supa-by-mrp(6) Version 1.2 | Supa User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,mrp
% 2026-11-28

# NAME
**supa-by-mrp** - run the Supa 64k intro by mrp

# SYNOPSIS
**supa-by-mrp** [**-\-help**]

# DESCRIPTION
**Supa** is a 64k intro for Linux released by mrp at The Alternative
Party 2009 (October 2009), where it ended 3rd in the Supercomputer
competition.

The original i386 executable is run in a window through sdl12-compat.
The intro unpacks its music and textures at start-up, so the launcher
runs it from a private temporary directory, removed when the intro ends.

# OPTIONS
**-\-help**
:   Display usage information and exit.

# FILES
*/usr/lib/i386-linux-gnu/supa-by-mrp/supa*
:   The original executable.

# SEE ALSO
<https://www.pouet.net/prod.php?which=54039>

# BUGS
The executable only exists for i386: on amd64, the i386 architecture
must be enabled (**dpkg -\-add-architecture i386**).

# AUTHORS
**Supa** was written by mrp (code and music).

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
