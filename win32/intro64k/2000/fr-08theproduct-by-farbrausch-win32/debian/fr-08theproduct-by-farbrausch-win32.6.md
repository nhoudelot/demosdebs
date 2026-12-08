% fr-08theproduct-by-farbrausch-win32(6) fr-08: .the .product User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,farbrausch
% 2026-12-08

# NAME
fr-08theproduct-by-farbrausch-win32 - launcher for the fr-08: .the .product intro by Farbrausch

# SYNOPSIS
**fr-08theproduct-by-farbrausch-win32** [**\--help** | **\--version**]

# DESCRIPTION
**fr-08theproduct-by-farbrausch-win32** starts *fr-08: .the .product*
(final version 1.01), a 64k Windows intro by Farbrausch, ranked 1st in
the PC 64k intro compo at The Party 2000.

The Windows executable is run with **wine**(1), in the Wine prefix
*~/.wine*. The dxvk library replaces the Direct3D 8 of Wine (Direct3D 8
over Vulkan). The intro switches the screen to 800x600.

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
    `APP_RES=800x600 fr-08theproduct-by-farbrausch-win32`

**APP_NOKEEPRATIO**
:   When set to any value, do not use gamescope: the intro switches the
    screen to 800x600 itself.

**APP_DXVK_DEBUG**
:   When set to any value, display the dxvk HUD (DXVK_HUD=full).

# FILES
*/usr/share/win32/apps/fr-08theproduct-by-farbrausch-win32/*
:   The intro executable, fr08v101.exe, and the links to the d3d8.dll and
    d3d9.dll of dxvk.

*/etc/fr-08theproduct-by-farbrausch-win32.conf*
:   Name, description and executable of the intro, read by the launcher.

# BUGS
Without gamescope, the 800x600 screen mode is stretched to the width of a
wide screen, and if the intro is killed, the screen can stay in 800x600:
restore it with **xrandr**(1).

# SEE ALSO
**wine**(1), **gamescope**(1), https://www.pouet.net/prod.php?which=1221

# AUTHORS
fr-08: .the .product was made by Farbrausch: main code by Chaos, concept,
design and graphics by Fiver2, music, synthesizer and additional code by
KB, tool code by Doj, additional code by Yoda, compression by ryg.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
