% glass-by-psikorp-win32(6) glass User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,psikorp
% 2026-12-08

# NAME
glass-by-psikorp-win32 - launcher for the glass intro by Psikorp

# SYNOPSIS
**glass-by-psikorp-win32** [**\--help** | **\--version**]

# DESCRIPTION
**glass-by-psikorp-win32** starts *glass*, a 64k Windows intro by
Psikorp, ranked 1st in the combined 64k intro compo at The Gathering 2000.

The Windows executable uses OpenGL. It is run with **wine**(1), in the
Wine prefix *~/.wine*, and its OpenGL calls go to the OpenGL driver of the
system: dxvk and d7vk, which only translate Direct3D, are not used.

Without option, the intro is started.

# OPTIONS
**\--help**
:   Display the help and exit.

**\--version**
:   Display the name of the launcher and the copyright of the intro, then exit.

# ENVIRONMENT
**APP_RES**=*width*x*height*
:   Start the intro in a Wine virtual desktop of this size.
    Example: `APP_RES=800x600 glass-by-psikorp-win32`

# FILES
*/usr/share/win32/apps/glass-by-psikorp-win32/*
:   The intro executable, glAss.exe.

*/etc/glass-by-psikorp-win32.conf*
:   Name, description and executable of the intro, read by the launcher.

# BUGS
No known bugs.

# SEE ALSO
**wine**(1), https://www.pouet.net/prod.php?which=94

# AUTHORS
glass was made by Psikorp, in Sweden.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
