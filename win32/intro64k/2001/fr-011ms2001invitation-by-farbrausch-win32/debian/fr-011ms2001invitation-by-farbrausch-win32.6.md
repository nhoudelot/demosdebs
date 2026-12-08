% fr-011ms2001invitation-by-farbrausch-win32(6) fr-011: ms2001 invitation User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Farbrausch
% 2026-12-08

# NAME
fr-011ms2001invitation-by-farbrausch-win32 - launcher for the fr-011: ms2001 invitation intro by Farbrausch

# SYNOPSIS
**fr-011ms2001invitation-by-farbrausch-win32** [**\--help** | **\--version**]

# DESCRIPTION
**fr-011ms2001invitation-by-farbrausch-win32** starts *fr-011: ms2001
invitation*, the unofficial invitation intro for Mekka Symposium 2001 by
Farbrausch, ranked 1st in the PC 64k intro compo at Ambience 2001. It was
made during the party with the fr-08 demo system.

The Windows executable is run with **wine**(1), in the Wine prefix
*~/.wine*. The dxvk library replaces the Direct3D 8 and Direct3D 9 of
Wine (Direct3D over Vulkan). The intro runs in full screen, in 640x480.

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

**APP_DXVK_DEBUG**
:   When set to any value, display the dxvk HUD (DXVK_HUD=full).

# FILES
*/usr/share/win32/apps/fr-011ms2001invitation-by-farbrausch-win32/*
:   The intro executable, fr011.exe, and the links to the d3d8.dll and
    d3d9.dll of dxvk.

*/etc/fr-011ms2001invitation-by-farbrausch-win32.conf*
:   Name, description and executable of the intro, read by the launcher.

# BUGS
Without gamescope, the 640x480 screen mode is stretched to the width of a
wide screen.

# SEE ALSO
**wine**(1), **gamescope**(1), https://www.pouet.net/prod.php?which=1473

# AUTHORS
fr-011: ms2001 invitation was made by Farbrausch: code by Chaos, sound by
KB, with help from Gizmo.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
