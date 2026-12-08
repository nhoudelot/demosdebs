% dropletvsocean-by-sands-win32(6) droplet vs. ocean User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,SandS
% 2026-12-08

# NAME
dropletvsocean-by-sands-win32 - launcher for the droplet vs. ocean intro by SandS

# SYNOPSIS
**dropletvsocean-by-sands-win32** [**\--help** | **\--version**]

# DESCRIPTION
**dropletvsocean-by-sands-win32** starts *droplet vs. ocean*, a 64k
Windows intro by SandS (Digimind and Manwe), ranked 15th in the combined
64k intro compo at Assembly 2001.

The Windows executable is run with **wine**(1), in the Wine prefix
*~/.wine*. The d7vk library replaces the DirectDraw of Wine (DirectDraw
over Vulkan). The intro runs in full screen, in 640x480.

Without option, the intro is started.

# OPTIONS
**\--help**
:   Display the help and exit.

**\--version**
:   Display the name of the launcher and the copyright of the intro, then exit.

# ENVIRONMENT
**APP_RES**
:   When set to a size such as *800x600*, run the intro inside a Wine
    virtual desktop of that size.

**APP_DXVK_DEBUG**
:   When set to any value, display the d7vk HUD (DXVK_HUD=full).

# FILES
*/usr/share/win32/apps/dropletvsocean-by-sands-win32/*
:   The intro executable, droplet.exe, and the link to the ddraw.dll of d7vk.

*/etc/dropletvsocean-by-sands-win32.conf*
:   Name, description and executable of the intro, read by the launcher.

# BUGS
The 640x480 screen mode is stretched to the width of a wide screen.

# SEE ALSO
**wine**(1), https://www.pouet.net/prod.php?which=3367

# AUTHORS
droplet vs. ocean was made by SandS: code by Digimind, music by Manwe.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
