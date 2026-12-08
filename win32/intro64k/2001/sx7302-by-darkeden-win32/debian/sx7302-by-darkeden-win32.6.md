% sx7302-by-darkeden-win32(6) Sx7302 User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Keph
% 2026-12-08

# NAME
sx7302-by-darkeden-win32 - launcher for the sx7302 intro by Keph of Dark Eden

# SYNOPSIS
**sx7302-by-darkeden-win32** [**\--help** | **\--version**]

# DESCRIPTION
**sx7302-by-darkeden-win32** starts *sx7302*, a 32k Windows intro by Keph
of Dark Eden and Exile, ranked 3rd in the PC 64k intro compo at Addict
Anniversary 2001.

The Windows executable, which uses OpenGL, is run with **wine**(1), in
the Wine prefix *~/.wine*. The intro runs in full screen, in 640x480.

When **gamescope**(1) is installed, the intro runs inside gamescope, which
shows it in full screen with its 4:3 aspect ratio kept (black borders),
without changing the screen mode.

Without option, the intro is started.

# OPTIONS
**\--help**
:   Display the help and exit.

**\--version**
:   Display the name of the launcher and the copyright of the intro, then exit.

# ENVIRONMENT
**APP_RES**
:   When set to a size such as *800x600*, run the intro inside a Wine
    virtual desktop of that size, without gamescope.

**APP_NOKEEPRATIO**
:   When set to any value, do not use gamescope: the intro switches the
    screen to 640x480 itself.

# FILES
*/usr/share/win32/apps/sx7302-by-darkeden-win32/*
:   The intro executable, sx7302.exe.

*/etc/sx7302-by-darkeden-win32.conf*
:   Name, description and executable of the intro, read by the launcher.

# BUGS
Without gamescope, the 640x480 screen mode is stretched to the width of a
wide screen.

# SEE ALSO
**wine**(1), **gamescope**(1), https://www.pouet.net/prod.php?which=71473

# AUTHORS
sx7302 was made by Keph (Dark Eden, Exile), with MiniFMOD for the music.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
