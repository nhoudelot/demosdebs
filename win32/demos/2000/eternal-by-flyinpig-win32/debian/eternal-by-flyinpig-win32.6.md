% eternal-by-flyinpig-win32(6) Eternal User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Flyin'Pig
% 2026-12-08

# NAME
eternal-by-flyinpig-win32 - launcher for the Eternal demo by Flyin'Pig

# SYNOPSIS
**eternal-by-flyinpig-win32** [**\--help** | **\--version**]

# DESCRIPTION
**eternal-by-flyinpig-win32** starts *Eternal*, "a very short Flyin'Pig
production", a Windows demo ranked 3rd in the PC demo compo at Abort
2000.

The Windows executable is run with **wine**(1), in the Wine prefix
*~/.wine*, and draws with the DirectDraw and Direct3D 7 of Wine. The
demo has no configuration window: it starts directly in full screen in
1024x768, the mode saved in its S3D.CFG file.

When **gamescope**(1) is installed, the demo runs inside gamescope with a
1024x768 screen, which gamescope shows in full screen with its 4:3 aspect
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
    screen, without gamescope. The desktop must be at least 1024x768.
    Example: `APP_RES=1024x768 eternal-by-flyinpig-win32`

**APP_NOKEEPRATIO**
:   When set to any value, do not use gamescope: the demo switches the
    screen to 1024x768 itself.

# FILES
*/usr/share/win32/apps/eternal-by-flyinpig-win32/*
:   The demo files: Eternal.exe, FMOD.DLL (FMOD 3.21), the scenes
    (\*.SCE), the music (\*.XM), FACE.PPM, S3D.CFG (the display settings)
    and s3dconfig.exe (the tool that writes S3D.CFG, not used by the
    launcher).

*/etc/eternal-by-flyinpig-win32.conf*
:   Name, description and executable of the demo, read by the launcher.

# BUGS
The demo crashes when the screen is smaller than the 1024x768 mode of
S3D.CFG (for example a 640x480 screen in gamescope).

Without gamescope, the screen switches to 1024x768, and if the demo is
killed, the screen can stay in that mode: restore it with **xrandr**(1).

# SEE ALSO
**wine**(1), **gamescope**(1), https://www.pouet.net/prod.php?which=6467

# AUTHORS
Eternal was made by Flyin'Pig.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
