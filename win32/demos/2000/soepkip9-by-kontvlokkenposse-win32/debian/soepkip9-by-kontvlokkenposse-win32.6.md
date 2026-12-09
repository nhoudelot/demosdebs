% soepkip9-by-kontvlokkenposse-win32(6) soepkip 9 User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Kontvlokken Posse
% 2026-12-08

# NAME
soepkip9-by-kontvlokkenposse-win32 - launcher for the soepkip 9 demo by Kontvlokken Posse

# SYNOPSIS
**soepkip9-by-kontvlokkenposse-win32** [**\--help** | **\--version**]

# DESCRIPTION
**soepkip9-by-kontvlokkenposse-win32** starts *soepkip 9*, a Windows demo
by Kontvlokken Posse, ranked 1st in the fast demo compo at Takeover 2000.

The Windows executable is run with **wine**(1), in the Wine prefix
*~/.wine*. The d7vk library replaces the DirectDraw of Wine (DirectDraw
over Vulkan). The demo has no configuration window: it starts directly
in full screen.

When **gamescope**(1) is installed, the demo runs inside gamescope with a
640x480 screen, which gamescope shows in full screen with its 4:3 aspect
ratio kept (black borders), without changing the screen mode.

Without option, the demo is started.

# OPTIONS
**\--help**
:   Display the help and exit.

**\--version**
:   Display the name of the launcher and the copyright of the demo, then exit.

# ENVIRONMENT
**APP_RES**=*width*x*height*
:   Start the demo in a Wine virtual desktop of this size, instead of full
    screen, without gamescope.
    Example: `APP_RES=800x600 soepkip9-by-kontvlokkenposse-win32`

**APP_NOKEEPRATIO**
:   When set to any value, do not use gamescope: the demo changes the
    screen mode itself.

**APP_DXVK_DEBUG**
:   When set to any value, display the d7vk HUD (DXVK_HUD=full).

# FILES
*/usr/share/win32/apps/soepkip9-by-kontvlokkenposse-win32/*
:   The demo files: DISCO.EXE, KONTVLOK.PAK, the pictures (\*.IMV),
    DATA.MP3, the link BASS.DLL to the BASS 0.7 library of the
    bassdll07-win32 package and the link to the ddraw.dll of d7vk.

*/etc/soepkip9-by-kontvlokkenposse-win32.conf*
:   Name, description and executable of the demo, read by the launcher.

# BUGS
Without gamescope, the demo changes the screen mode, and if it is
killed, the screen can stay in that mode: restore it with **xrandr**(1).

# SEE ALSO
**wine**(1), **gamescope**(1), https://www.pouet.net/prod.php?which=26403

# AUTHORS
soepkip 9 was made by Kontvlokken Posse.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
