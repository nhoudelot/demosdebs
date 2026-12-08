% ekoteko-by-taat-win32(6) Ekoteko User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,tAAt
% 2026-12-08

# NAME
ekoteko-by-taat-win32 - launcher for the EKOTEKO intro by tAAt

# SYNOPSIS
**ekoteko-by-taat-win32** [**\--help** | **\--version**]

# DESCRIPTION
**ekoteko-by-taat-win32** starts *EKOTEKO*, a 64k Windows intro by tAAt,
ranked 6th in the combined 64k intro compo at Assembly 2001.

The windowed version of the intro, ekoteko-windowed.exe, is run with
**wine**(1), in the Wine prefix *~/.wine*, in a 320x200 window. The d7vk
library replaces the DirectDraw of Wine (DirectDraw over Vulkan).

The full screen version, ekoteko.exe, is installed too. It switches the
screen to 640x480 and shows the 320x200 picture in its centre. To start
it:

    cd /usr/share/win32/apps/ekoteko-by-taat-win32
    WINEDLLOVERRIDES=ddraw=n,b wine ekoteko.exe

Without option, the windowed intro is started.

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
*/usr/share/win32/apps/ekoteko-by-taat-win32/*
:   The two executables of the intro, ekoteko-windowed.exe and
    ekoteko.exe, and the link to the ddraw.dll of d7vk.

*/etc/ekoteko-by-taat-win32.conf*
:   Name, description and executable of the intro, read by the launcher.

# SEE ALSO
**wine**(1), https://www.pouet.net/prod.php?which=3379

# AUTHORS
EKOTEKO was made by tAAt: tArzAn, vEiVi, VAviSTUS, puOLIjOhdediodi,
sydänlääke, paparazzi, RallivAIhDE and keLmUharppU.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
