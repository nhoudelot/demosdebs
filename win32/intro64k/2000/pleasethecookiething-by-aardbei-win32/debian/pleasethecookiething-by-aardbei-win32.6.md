% pleasethecookiething-by-aardbei-win32(6) please the cookie thing User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,aardbei
% 2026-12-08

# NAME
pleasethecookiething-by-aardbei-win32 - launcher for the please the cookie thing intro by Aardbei

# SYNOPSIS
**pleasethecookiething-by-aardbei-win32** [**\--help** | **\--version**]

# DESCRIPTION
**pleasethecookiething-by-aardbei-win32** starts *please the cookie
thing*, a 64k Windows intro by Aardbei, ranked 1st in the PC 64k intro
compo at Ambience 2000.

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
    Example: `APP_RES=800x600 pleasethecookiething-by-aardbei-win32`

# FILES
*/usr/share/win32/apps/pleasethecookiething-by-aardbei-win32/*
:   The intro executable, PTCT.exe.

*/etc/pleasethecookiething-by-aardbei-win32.conf*
:   Name, description and executable of the intro, read by the launcher.

# BUGS
No known bugs.

# SEE ALSO
**wine**(1), https://www.pouet.net/prod.php?which=232

# AUTHORS
please the cookie thing was made by Aardbei: textures by oyise, 3D
modelling by inopia, system and effect code by snq, effect code by ile
and rob, music by crystal score, music player by balance.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
