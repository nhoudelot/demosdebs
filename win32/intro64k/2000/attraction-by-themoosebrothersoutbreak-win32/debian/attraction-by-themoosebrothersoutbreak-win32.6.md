% attraction-by-themoosebrothersoutbreak-win32(6) Attraction User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,The Moose Brothers and Outbreak
% 2026-12-08

# NAME
attraction-by-themoosebrothersoutbreak-win32 - launcher for the Attraction intro by The Moose Brothers and Outbreak

# SYNOPSIS
**attraction-by-themoosebrothersoutbreak-win32** [**\--help** | **\--version**]

# DESCRIPTION
**attraction-by-themoosebrothersoutbreak-win32** starts *Attraction*, a
64k Windows intro by The Moose Brothers and Outbreak, ranked 6th in the
combined 64k intro compo at Assembly 2000.

The Windows executable is run with **wine**(1), in the Wine prefix
*~/.wine*, inside an 800x600 Wine virtual desktop. The d7vk library
replaces the DirectDraw and Direct3D 7 of Wine (Direct3D 7 over Vulkan).

The intro first opens a setup window: keep the render device
*D7VK HAL*, choose a video mode (800x600 fits the virtual desktop), then
click **Start**.

Without option, the intro is started.

# OPTIONS
**\--help**
:   Display the help and exit.

**\--version**
:   Display the name of the launcher and the copyright of the intro, then exit.

# ENVIRONMENT
**APP_DXVK_DEBUG**
:   When set to any value, display the d7vk HUD (DXVK_HUD=full).

# FILES
*/usr/share/win32/apps/attraction-by-themoosebrothersoutbreak-win32/*
:   The intro executable, attract.exe, and the link to the ddraw.dll of d7vk.

*/etc/attraction-by-themoosebrothersoutbreak-win32.conf*
:   Name, description, executable and size of the virtual desktop
    (APP_RES=800x600) of the intro, read by the launcher.

# BUGS
The original notes say that the intro "is not made to be stable".

# SEE ALSO
**wine**(1), https://www.pouet.net/prod.php?which=4332

# AUTHORS
Attraction was made by The Moose Brothers and Outbreak: code by Gosub,
Breakin and Bizze, graphics by Thec, music by Oxygener (Aardbei).

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
