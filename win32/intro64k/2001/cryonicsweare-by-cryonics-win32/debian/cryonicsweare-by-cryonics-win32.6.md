% cryonicsweare-by-cryonics-win32(6) Cryonics we are User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Cryonics
% 2026-12-08

# NAME
cryonicsweare-by-cryonics-win32 - launcher for the Cryonics we are intro by Cryonics

# SYNOPSIS
**cryonicsweare-by-cryonics-win32** [**\--help** | **\--version**]

# DESCRIPTION
**cryonicsweare-by-cryonics-win32** starts *Cryonics we are*, a 64k
Windows intro by Cryonics, ranked 1st in the combined 64k intro compo at
Dreamhack 2001.

The Windows executable, which uses OpenGL, is run with **wine**(1), in
the Wine prefix *~/.wine*.

The intro first asks, in a small dialog box, whether it should run in
full screen: answer **Yes** for full screen, or **No** for a 640x480
window. The buttons use the language of the desktop.

When **gamescope**(1) is installed, the intro runs inside gamescope, which
shows it in full screen with its 4:3 aspect ratio kept (black borders),
without changing the screen mode, whatever the answer.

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
:   When set to any value, do not use gamescope: in full screen, the intro
    switches the screen to 640x480 itself.

# FILES
*/usr/share/win32/apps/cryonicsweare-by-cryonics-win32/*
:   The intro executable, we_are_cryonics.exe.

*/etc/cryonicsweare-by-cryonics-win32.conf*
:   Name, description and executable of the intro, read by the launcher.

# BUGS
Without gamescope, when full screen is chosen, the screen switches to
640x480, which is stretched to the width of a wide screen.

# SEE ALSO
**wine**(1), **gamescope**(1), https://www.pouet.net/prod.php?which=4591

# AUTHORS
Cryonics we are was made by Cryonics: code and music by Steffo,
graphics by Java.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
