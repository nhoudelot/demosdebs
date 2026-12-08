% frektaali-by-taat-win32(6) FREKTAALI User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,tAAt
% 2026-12-08

# NAME
frektaali-by-taat-win32 - launcher for the FREKTAALI intro by tAAt

# SYNOPSIS
**frektaali-by-taat-win32** [**\--help** | **\--version**]

# DESCRIPTION
**frektaali-by-taat-win32** starts *FREKTAALI*, a 64k Windows intro by
tAAt, ranked 5th in the combined 64k intro compo at Assembly 2000.

The windowed version of the intro (FREKTA_W.EXE, in a 320x200 window) is
run with **wine**(1), in the Wine prefix *~/.wine*. The d7vk library
replaces the DirectDraw of Wine (DirectDraw over Vulkan).

Without option, the intro is started.

# OPTIONS
**\--help**
:   Display the help and exit.

**\--version**
:   Display the name of the launcher and the copyright of the intro, then exit.

# ENVIRONMENT
**APP_RES**=*width*x*height*
:   Start the intro in a Wine virtual desktop of this size.
    Example: `APP_RES=800x600 frektaali-by-taat-win32`

**APP_DXVK_DEBUG**
:   When set to any value, display the d7vk HUD (DXVK_HUD=full).

# FILES
*/usr/share/win32/apps/frektaali-by-taat-win32/*
:   The intro executable, frekta_w.exe, and the link to the ddraw.dll of d7vk.

*/etc/frektaali-by-taat-win32.conf*
:   Name, description and executable of the intro, read by the launcher.

# BUGS
The full screen version (FREKTA.EXE, 320x200) crashes with Wine, with or
without d7vk: it is not installed.

# SEE ALSO
**wine**(1), https://www.pouet.net/prod.php?which=550

# AUTHORS
FREKTAALI was made by tAAt.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
