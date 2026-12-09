% persistent-by-wipeandukonx-win32(6) Persistent User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Wipe and Ukonx
% 2026-12-08

# NAME
persistent-by-wipeandukonx-win32 - launcher for the Persistent demo by Wipe and Ukonx

# SYNOPSIS
**persistent-by-wipeandukonx-win32** [**\--help** | **\--version**]

# DESCRIPTION
**persistent-by-wipeandukonx-win32** starts *Persistent* (final version),
a Windows demo by Wipe and Ukonx, ranked 1st in the PC demo compo at aRTS
2000.

The Windows executable is run with **wine**(1), in the Wine prefix
*~/.wine*, and draws with the DirectDraw of Wine. The demo has no
configuration window: it starts directly in full screen in 640x480, with
a wide picture inside the 4:3 screen. The demo reads its resolution in
overground.ini: the Debian package changes it from 512 (512x384, which
stays black with Wine) to 640.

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
    Example: `APP_RES=800x600 persistent-by-wipeandukonx-win32`

**APP_NOKEEPRATIO**
:   When set to any value, do not use gamescope: the demo switches the
    screen to 640x480 itself.

# FILES
*/usr/share/win32/apps/persistent-by-wipeandukonx-win32/*
:   The demo files: persistent.exe, overground.ini (the settings),
    data.wdt, deem.lwo, Noone3.mo3 and the link bass.dll to the BASS 0.8a
    library of the bassdll08a-win32 package.

*/etc/persistent-by-wipeandukonx-win32.conf*
:   Name, description and executable of the demo, read by the launcher.

# BUGS
Without gamescope, the screen switches to 640x480, and if the demo is
killed, the screen can stay in that mode: restore it with **xrandr**(1).

# SEE ALSO
**wine**(1), **gamescope**(1), https://www.pouet.net/prod.php?which=476

# AUTHORS
Persistent was made by Wipe and Ukonx: Belette/Dax, Deemphasis, Kor/Tsr,
Unison/Gol and Yiibee/Kisscool.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
