% fr030candytron-by-farbrausch-win32(6) fr-030: candytron User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,farbrausch
% 2026-12-08

# NAME
fr030candytron-by-farbrausch-win32 - launcher for the fr-030: candytron intro by Farbrausch

# SYNOPSIS
**fr030candytron-by-farbrausch-win32** [**\--help** | **\--version**]

# DESCRIPTION
**fr030candytron-by-farbrausch-win32** starts *fr-030: candytron* (final
version 1.01), a 64k Windows intro by Farbrausch, ranked 2nd in the PC
64k intro compo at Breakpoint 2003.

The Windows executable is run with **wine**(1), in the Wine prefix
*~/.wine*. The dxvk library replaces the Direct3D 9 of Wine (Direct3D 9
over Vulkan). The intro has no configuration dialog: it shows a black
screen for a few seconds while it computes its data, then switches the
screen to 800x600.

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
:   Start the intro in a Wine virtual desktop of this size, instead of full
    screen and without gamescope. Example:
    `APP_RES=800x600 fr030candytron-by-farbrausch-win32`

**APP_NOKEEPRATIO**
:   When set to any value, do not use gamescope: the intro switches the
    screen to 800x600 itself.

**APP_DXVK_DEBUG**
:   When set to any value, display the dxvk HUD (DXVK_HUD=full).

# FILES
*/usr/share/win32/apps/fr030candytron-by-farbrausch-win32/*
:   The intro executable, fr030-candytron-final-101.exe, and the link to
    the d3d9.dll of dxvk.

*/etc/fr030candytron-by-farbrausch-win32.conf*
:   Name, description and executable of the intro, read by the launcher.

# BUGS
Without gamescope, the 800x600 screen mode is stretched to the width of a
wide screen, and if the intro is killed, the screen can stay in 800x600:
restore it with **xrandr**(1).

# SEE ALSO
**wine**(1), **gamescope**(1), https://www.pouet.net/prod.php?which=9424

# AUTHORS
fr-030: candytron was made by Farbrausch: code (base system, 3D engine,
texture generator, main tool code) by Chaos, code (mesh engine, post
processing effects, executable packer) by ryg, textures, models,
animations and timing by Gizmo, music, sound code and voice synthesizer
by KB.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
