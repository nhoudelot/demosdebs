% squish-by-and-win32(6) Squish User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,AND
% 2026-12-08

# NAME
squish-by-and-win32 - launcher for the Squish intro by AND

# SYNOPSIS
**squish-by-and-win32** [**\--help** | **\--version**]

# DESCRIPTION
**squish-by-and-win32** starts *Squish* (party version), a 64k Windows
intro by AND (Dmitry Andreev), ranked 1st in the combined 64k intro compo
at Assembly 2002.

The Windows executable is run with **wine**(1), in the Wine prefix
*~/.wine*. The dxvk library replaces the Direct3D 8 of Wine (Direct3D 8
over Vulkan).

At start, the intro asks "640x480 Fullscreen ?": *Yes* switches the
screen to 640x480, *No* runs the intro in a 640x480 window.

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
**APP_RES**=*width*x*height*
:   Start the intro in a Wine virtual desktop of this size, without
    gamescope. Example: `APP_RES=640x480 squish-by-and-win32`

**APP_NOKEEPRATIO**
:   When set to any value, do not use gamescope: in full screen, the intro
    switches the screen to 640x480 itself.

**APP_DXVK_DEBUG**
:   When set to any value, display the dxvk HUD (DXVK_HUD=full).

# FILES
*/usr/share/win32/apps/squish-by-and-win32/*
:   The intro executable, squish.exe, and the links to the d3d8.dll and
    d3d9.dll of dxvk.

*/etc/squish-by-and-win32.conf*
:   Name, description and executable of the intro, read by the launcher.

*/usr/share/doc/squish-by-and-win32/readme.txt*
:   The readme of the author, with the system requirements.

# BUGS
Without gamescope, the 640x480 screen mode is stretched to the width of a
wide screen, and if the intro is killed, the screen can stay in 640x480:
restore it with **xrandr**(1).

# SEE ALSO
**wine**(1), **gamescope**(1), https://www.pouet.net/prod.php?which=7135

# AUTHORS
Squish was made by AND (Dmitry Andreev): code, graphics and music. The
first monster of the intro is based on an original version by Aleksey
Vlasov.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
