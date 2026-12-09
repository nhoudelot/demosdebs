% lobotomia2000-by-moppiproductions-win32(6) Lobotomia 2000 User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Moppi Productions
% 2026-12-08

# NAME
lobotomia2000-by-moppiproductions-win32 - launcher for the Lobotomia 2000 invitation by Moppi Productions

# SYNOPSIS
**lobotomia2000-by-moppiproductions-win32** [**\--help** | **\--version**]

# DESCRIPTION
**lobotomia2000-by-moppiproductions-win32** starts *Lobotomia 2000*, the
invitation to the Lobotomia 2000 party, a Windows demo by Moppi
Productions released in August 2000. It is played by Demopaja, the demo
system of Moppi.

The Windows executable is run with **wine**(1), in the Wine prefix
*~/.wine*, and draws with OpenGL. The invitation has no configuration
window: it starts directly in full screen, after a few seconds of
loading.

When **gamescope**(1) is installed, the invitation runs inside gamescope
with a 640x480 screen, which gamescope shows in full screen with its 4:3
aspect ratio kept (black borders), without changing the screen mode.

Without option, the invitation is started.

# OPTIONS
**\--help**
:   Display the help and exit.

**\--version**
:   Display the name of the launcher and the copyright of the invitation,
    then exit.

# ENVIRONMENT
**APP_RES**=*width*x*height*
:   Start the invitation in a Wine virtual desktop of this size, instead
    of full screen, without gamescope.
    Example: `APP_RES=800x600 lobotomia2000-by-moppiproductions-win32`

**APP_NOKEEPRATIO**
:   When set to any value, do not use gamescope: the invitation changes
    the screen mode itself.

# FILES
*/usr/share/win32/apps/lobotomia2000-by-moppiproductions-win32/*
:   The files of the invitation: intro.exe, intro.dmo, l_fin.mp3, the
    Demopaja plugins (unpacked from UPX when the package is built), the
    link bass.dll to the BASS 0.8a library of the bassdll08a-win32 package
    and the link ijl11.dll to the Intel JPEG Library 1.1.2 of the
    ijldll112-win32 package.

*/etc/lobotomia2000-by-moppiproductions-win32.conf*
:   Name, description and executable of the invitation, read by the
    launcher.

# BUGS
Without gamescope, the invitation changes the screen mode, and if it is
killed, the screen can stay in that mode: restore it with **xrandr**(1).

# SEE ALSO
**wine**(1), **gamescope**(1), https://www.pouet.net/prod.php?which=728

# AUTHORS
Lobotomia 2000 was made by Moppi Productions: code and graphics by Memon,
music by Sumo Lounge.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
