% blue-by-fourbytealiens-win32(6) B.L.U.E. User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Four Byte Aliens
% 2026-12-09

# NAME
blue-by-fourbytealiens-win32 - launcher for the B.L.U.E. demo by Four Byte Aliens

# SYNOPSIS
**blue-by-fourbytealiens-win32** [**\--help** | **\--version**]

# DESCRIPTION
**blue-by-fourbytealiens-win32** starts *B.L.U.E.*, a Windows demo by
Four Byte Aliens, ranked 1st at Krangparty act 10 in 2004.

The Windows executable is run with **wine**(1), in the Wine prefix
*~/.wine*, and draws with OpenGL. The demo first opens its configuration
window, "4ba std config":

**Mode**
:   The screen mode, from 320x200 to 1280x1024, in 16 or 32 bits.
    The default is 800x600, 32 bit.

**Windowed**
:   Run the demo in a window instead of full screen.

**Quality**
:   High, Normal (the default), Poor or Terrible.

**Go**
:   Start the demo.

When **gamescope**(1) is installed, the demo runs inside gamescope with a
1280x1024 screen, the largest mode of the configuration window. Gamescope
shows the chosen mode in full screen with its aspect ratio kept (black
borders), without changing the screen mode.

Without option, the demo is started.

# OPTIONS
**\--help**
:   Display the help and exit.

**\--version**
:   Display the name of the launcher and the copyright of the demo, then exit.

# ENVIRONMENT
**APP_RES**=*width*x*height*
:   Start the demo in a Wine virtual desktop of this size, without
    gamescope. Choose a mode that is not larger than the virtual desktop.
    Example: `APP_RES=800x600 blue-by-fourbytealiens-win32`

**APP_NOKEEPRATIO**
:   When set to any value, do not use gamescope: the demo switches the
    screen to the chosen mode itself.

# FILES
*/usr/share/win32/apps/blue-by-fourbytealiens-win32/*
:   The demo files: 0x4ba04D.exe and its data file 0x4ba04D.4ba.

*/etc/blue-by-fourbytealiens-win32.conf*
:   Name, description and executable of the demo, read by the launcher.

# BUGS
Without gamescope, the screen switches to the chosen mode, and if the
demo is killed, the screen can stay in that mode: restore it with
**xrandr**(1).

# SEE ALSO
**wine**(1), **gamescope**(1), https://www.pouet.net/prod.php?which=12310

# AUTHORS
B.L.U.E. was made by Four Byte Aliens: freebe, kenho and perpan.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
