% sts04instantzen-by-synesthetics-win32(6) STS-04: Instant Zen User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Synesthetics
% 2026-12-09

# NAME
sts04instantzen-by-synesthetics-win32 - launcher for the STS-04: Instant Zen demo by Synesthetics

# SYNOPSIS
**sts04instantzen-by-synesthetics-win32** [**\--help** | **\--version**]

# DESCRIPTION
**sts04instantzen-by-synesthetics-win32** starts *STS-04: Instant Zen*,
a Windows demo by Synesthetics, ranked 2nd in the combined demo
competition at Assembly 2005.

The Windows executable is run with **wine**(1), in the Wine prefix
*~/.wine*, and draws with OpenGL. The demo first opens its configuration
window, "Synesthetics":

**Mode list**
:   The screen modes given by Wine, with their color depth and refresh
    rate. The default is 640 x 480, 32 bpp, 60 Hz.

**4:3**, **16:10**, **16:9**
:   The aspect ratio of the image on the screen. Choose the aspect ratio
    of the screen when the graphics driver stretches the chosen mode to
    the full screen, or the aspect ratio of the mode otherwise.

**Fullscreen**
:   Run the demo in full screen (checked by default) or in a window.

**Loop**
:   Play the demo in a loop.

**Anti-alias**
:   Use full screen anti-aliasing (checked by default).

**Run**
:   Start the demo.

**Exit**
:   Quit without starting the demo.

Without option, the demo is started.

# OPTIONS
**\--help**
:   Display the help and exit.

**\--version**
:   Display the name of the launcher and the copyright of the demo, then exit.

# ENVIRONMENT
**APP_RES**=*width*x*height*
:   Start the demo in a Wine virtual desktop of this size. Choose a mode
    that is not larger than the virtual desktop.
    Example: `APP_RES=1280x720 sts04instantzen-by-synesthetics-win32`

# FILES
*/usr/share/win32/apps/sts04instantzen-by-synesthetics-win32/*
:   The demo files: sts-04.exe, libjpeg.6.dll and datafile.dat. fmod.dll
    is a link to the FMOD 3.75 DLL of the fmoddll375-win32 package.

*/etc/sts04instantzen-by-synesthetics-win32.conf*
:   Name, description and executable of the demo, read by the launcher.

# BUGS
The screen switches to the chosen mode, and if the demo is killed, the
screen can stay in that mode: restore it with **xrandr**(1).

# SEE ALSO
**wine**(1), https://www.pouet.net/prod.php?which=18359

# AUTHORS
STS-04: Instant Zen was made by Synesthetics: music by Man With No Alias,
programming and visuals by Medicine Man. It is licensed under the
Creative Commons Attribution-NonCommercial-NoDerivs 2.0 license.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
